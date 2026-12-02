# Django AI Knowledge Assistant

A Django REST Framework starter for uploading private PDF knowledge sources and building retrieval-augmented question answering workflows.

## Stack
- Django 5.1+ and Django REST Framework
- JWT authentication (SimpleJWT)
- PostgreSQL; pgvector dependency included for semantic retrieval
- Docker Compose for local development

## Current API
- `POST /api/auth/token/` — obtain JWT access and refresh tokens
- `POST /api/auth/token/refresh/` — refresh an access token
- `GET/POST /api/documents/` — list the authenticated user's documents or upload a document

## Quick start
1. Copy `.env.example` to `.env` and set a strong `SECRET_KEY`.
2. Run `docker compose up --build`.
3. Create an admin user with `docker compose exec web python manage.py createsuperuser`.

## Roadmap
- PDF text extraction and safe file validation
- Chunking pipeline and background processing
- pgvector embeddings and similarity search
- RAG question-answering endpoint with source citations
- Automated tests, rate limits, and production deployment settings

> This repository is a development starter. PDF ingestion, embeddings, and LLM answering are not implemented yet; do not treat it as production-ready.
