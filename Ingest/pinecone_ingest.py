from langchain.text_splitter import RecursiveCharacterTextSplitter
import json
import os
from Config.llm import client

from Config.pinecone_cfg import get_pinecone
# Pinecone client & index
pc = get_pinecone()
index = pc.Index(host=os.getenv("PINECONE_HOST"))

def process_and_upsert_files(
    file_names: list,
    chunk_size: int = 400,
    chunk_overlap: int = 100
):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        is_separator_regex=False,
    )

    # log to see how many chunks inserted per file
    summary = {}

    for name in file_names:
        file = f"Data/{name}.json"
        if not os.path.exists(file):
            print(f"⚠️ File not found: {file}")
            continue

        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        vectors = []

        for section_name, section_text in data.items():
            # Split section text into smaller chunks
            chunks = text_splitter.split_text(section_text)

            for i, chunk in enumerate(chunks):
                # Create embedding for this chunk
                embedding = client.embeddings.create(
                    model="text-embedding-3-small",
                    input=chunk
                ).data[0].embedding

                # Unique vector ID per chunk
                vector_id = f"{name}_{section_name}_{i}"

                # Append vector with metadata
                vectors.append((
                    vector_id,
                    embedding,
                    {
                        "name": f"{name}_info",
                        "section": section_name,
                        "chunk_index": i,
                        "text": chunk
                    }
                ))

        # Upsert all vectors for this file into Pinecone
        index.upsert(vectors)
        print(f"✅ Inserted {len(vectors)} chunks from {file}")
        summary[name] = len(vectors)

    return summary
