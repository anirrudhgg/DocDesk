# DocDesk

 [![CI](https://github.com/anirrudhgg/DocDesk/actions/workflows/ci.yml/badge.svg)](https://github.com/anirrudhgg/DocDesk/actions/workflows/ci.yml)

> 🚧 **In active development.** v1.0 is planned for March 2027.

A self-hosted document assistant for small businesses. Staff upload their manuals, policies and contracts, then ask questions in German or English and get answers with numbered citations. If the documents don't contain the answer, DocDesk says so instead of guessing.

Everything runs on the company's own hardware with local models through [Ollama](https://ollama.com), so no document ever leaves the building. One installation can serve several companies, and each one only ever sees its own documents.

## Planned features

- Login with two roles: **admin** (manages documents and users) and **member** (asks questions)
- **Multi-tenant**: several companies on one installation, fully separated
- Upload **PDF, DOCX, TXT and web pages**; processing runs in the background with a live status
- Answers **cite document name and page**, and refuse when the answer isn't in the documents
- Chat history per user
- Model chosen in settings: a local Ollama model or an API model
- Answer quality tested automatically in CI with [RagAudit](https://github.com/anirrudhgg/RagAudit)

## Architecture

```mermaid
flowchart LR
    U[Browser<br/>Streamlit UI] --> API[FastAPI]
    API --> PG[(PostgreSQL<br/>+ pgvector)]
    API --> R[(Redis)]
    R --> W[Background worker<br/>load · chunk · embed]
    W --> PG
    W --> O[Ollama<br/>embeddings + LLM]
    API --> O
```

## Tech stack

| Area | Tools |
| --- | --- |
| API | Python 3.12, FastAPI, Pydantic |
| Database | PostgreSQL 16 with pgvector, SQLAlchemy, Alembic |
| Background jobs | Redis, arq |
| Models | Ollama (Llama 3.1 8B for answers, nomic-embed-text for embeddings) |
| Interface | Streamlit |
| Quality | pytest, Ruff, RagAudit |
| Delivery | Docker Compose, GitHub Actions |

## Roadmap

- [ ] **Week 1:** project setup, Docker Compose (API, Postgres, Redis), first CI run
- [ ] **Week 2:** database tables and migrations, JWT login, admin and member roles
- [ ] **Week 3:** document upload and background processing with status
- [ ] **Week 4:** search filtered by tenant, tenant isolation tests
- [ ] **Week 5:** answers with citations and refusals, chat history, Streamlit UI
- [ ] **Week 6:** evaluation results, RagAudit in CI, demo video, **v1.0**

## Quick start

Coming with the first working version. It will be a single command: `docker compose up`.

## Background

DocDesk grows out of [RAG Pipeline](https://github.com/anirrudhgg/RAG_Pipeline_Langchain), my earlier evaluated RAG project, and turns it into a multi-user application with authentication, background jobs and automated testing.

## License

[MIT](LICENSE) © 2026 Anirudh Gopishankar
