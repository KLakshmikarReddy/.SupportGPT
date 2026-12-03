# SupportGPT — Multi-Agent AI Customer Support Platform

> Repository starter scaffold. Replace the demo logic with your verified implementation before presenting this as a completed project.

## Overview
SupportGPT is designed as a customer-support application with modules for intent classification, sentiment analysis, knowledge-base question answering, ticket creation, and escalation.

## Planned stack
- Python, FastAPI
- React (frontend scaffold can be added separately)
- ChromaDB for vector search
- SQLAlchemy for persistence
- LLM provider integration (configure your own API key)

## Current repository status
This starter includes a FastAPI health endpoint and a clearly marked service layer for implementing the project modules. It does **not** yet contain a production-ready multi-agent workflow or a configured LLM integration.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Suggested next milestones
1. Implement and test intent and sentiment classification.
2. Add document ingestion and retrieval with ChromaDB.
3. Add ticket storage and escalation rules.
4. Connect an LLM through environment variables.
5. Add React UI, authentication, logging, and tests.

## Configuration
Copy `.env.example` to `.env` and fill in values locally. Never commit API keys or secrets.

## Resume accuracy
Only describe modules as completed after implementing and testing them. Add screenshots, a demo URL, and measured results when available.
