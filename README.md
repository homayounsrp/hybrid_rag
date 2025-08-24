# Hybrid RAG: Vector-Graph Retrieval System

A hybrid retrieval system that combines vector search (Pinecone) with graph database (Neo4j) for enhanced information retrieval and relationship mapping.

## What is this project?

This project implements a hybrid RAG (Retrieval-Augmented Generation) system that:
- Stores document chunks as vector embeddings in Pinecone for semantic search
- Maintains entity relationships and metadata in Neo4j graph database
- Combines both approaches for more accurate and contextually rich information retrieval
- Includes sample data about historical figures (Napoleon, Talleyrand) and events (Battle of Waterloo)

## Installation

### Prerequisites
- Python 3.12+
- Poetry package manager
- Neo4j database
- Pinecone account and API key

### Setup
1. Clone the repository
2. Install dependencies:
```bash
poetry install
```

3. Set up environment variables (create `.env` file):
```bash
NEO4J_URI=your_neo4j_uri
NEO4J_USERNAME=your_username
NEO4J_PASSWORD=your_password
PINECONE_API_KEY=your_pinecone_key
PINECONE_HOST=your_pinecone_host
OPENAI_API_KEY=your_openai_key
```

4. Run the main notebook:
```bash
poetry run jupyter notebook main.ipynb
```

## Project Structure
- `Config/` - Configuration files for Neo4j, Pinecone, and LLM
- `Data/` - Sample JSON data files
- `Ingest/` - Data ingestion scripts for both databases
- `Retrieve/` - Hybrid retrieval implementation
- `main.ipynb` - Main execution notebook

## Dependencies
- LangChain ecosystem for LLM integration
- Neo4j Python driver for graph database
- Pinecone client for vector search
- OpenAI embeddings for text vectorization
