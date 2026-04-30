# Claude RAG Retail Policy Assistant

## Overview
This project is a production-style proof of concept for a retail policy assistant using Claude and Retrieval-Augmented Generation.

The assistant helps store operations teams answer questions about inventory, vendor compliance, refunds, and promotions using trusted internal policy documents.

## Tech Stack
- Python
- FastAPI
- Anthropic Claude API
- ChromaDB
- SentenceTransformers
- pytest

## Architecture
User Question → Embedding → Vector Search → Relevant Context → Claude → Structured Answer

## Features
- Claude API integration
- RAG pipeline
- Document chunking
- Vector search with ChromaDB
- Structured policy answers
- Testable Python code
- GitHub-ready structure

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env