# FastAPI AI RAG Backend

A FastAPI backend service implementing a Retrieval-Augmented Generation (RAG) pipeline using LlamaIndex and Groq.

## Features

- FastAPI REST API
- Retrieval-Augmented Generation (RAG)
- LlamaIndex document indexing
- HuggingFace embeddings
- Groq LLM integration
- Modular backend architecture

## Project Structure

fastapi-ai-backend
│
├── app
│ ├── main.py
│ ├── api
│ │ └── routes.py
│ ├── models
│ │ └── schemas.py
│ └── services
│ └── rag_pipeline.py
│
├── data
│ └── sample_docs.txt
│
├── requirements.txt
└── README.md

## API Endpoints

GET /health  
POST /ask

Example request:

{
"question": "What is artificial intelligence?"
}

## Run Locally

pip install -r requirements.txt

uvicorn app.main:app --reload

Open:

http://127.0.0.1:8000/docs

## Architecture

Client
↓
FastAPI API
↓
Routes Layer
↓
RAG Service
↓
Vector Index (LlamaIndex)
↓
Embeddings (HuggingFace)
↓
Groq LLM
