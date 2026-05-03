# Helix SROP — Stateful RAG Orchestration Platform

A production-style backend system for stateful multi-agent orchestration using:

- FastAPI
- Google ADK
- ChromaDB
- SQLite
- Async SQLAlchemy
- Gemini
- Retrieval-Augmented Generation (RAG)

---

# Features

## Multi-Agent Orchestration

The system uses a root orchestrator agent that routes requests to specialized agents:

- KnowledgeAgent
- AccountAgent

Routing is handled using Google ADK AgentTool orchestration.

---

## Stateful Conversations

Conversation state is persisted using SQLite.

Each session maintains:

- conversation history
- turn count
- last active agent

State survives backend restart.

---

## Retrieval-Augmented Generation (RAG)

Documentation is ingested into ChromaDB.

Pipeline:
- markdown ingestion
- chunking
- embedding generation
- semantic retrieval

Retrieved chunks are cited in responses.

---

# Architecture

```text
Client
  ↓
FastAPI
  ↓
SROPPipeline
  ↓
ADK Runner
  ↓
Root Agent
  ↓
KnowledgeAgent / AccountAgent
  ↓
Tools + RAG
  ↓
SQLite + ChromaDB
```

---

# Tech Stack

| Layer | Technology |
|---|---|
| API | FastAPI |
| Orchestration | Google ADK |
| Vector DB | ChromaDB |
| Persistence | SQLite |
| ORM | SQLAlchemy Async |
| LLM | Gemini 2.0 Flash |
| Testing | Pytest |

---

# Project Structure

```text
app/
├── agents/
├── api/
├── core/
├── db/
├── pipeline/
├── rag/
├── services/
```

---

# Setup

## 1. Create Virtual Environment

```bash
python -m venv venv
```

## 2. Activate

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment

Create `.env`

```env
APP_NAME=helix-srop
DATABASE_URL=sqlite+aiosqlite:///./helix.db
GOOGLE_API_KEY=your_api_key
LLM_TIMEOUT_SECONDS=30
```

---

## 5. Run Migrations

```bash
python -m app.db.init_db
```

---

## 6. Ingest Documents

```bash
python -m app.rag.ingest --path docs/
```

---

## 7. Run Server

```bash
uvicorn app.main:app --reload
```

---

# API Endpoints

## Create Session

```http
POST /v1/sessions
```

---

## Chat

```http
POST /v1/chat/{session_id}
```

---

## Get Trace

```http
GET /v1/traces/{trace_id}
```

---

# Testing

Run:

```bash
pytest -q
```

---

# State Persistence Design

Application state is persisted in SQLite:

- sessions
- messages
- traces

Google ADK runtime sessions are recreated dynamically during orchestration execution.

---

# Chunking Strategy

Documents are chunked using:
- fixed-size chunking
- overlap for context continuity

Chunk metadata includes:
- source filename
- chunk index

---

# Observability

Each request generates trace metadata:

- routed agent
- tool calls
- retrieved chunks
- latency

---

# Known Limitations

- ADK runtime sessions use in-memory execution context
- Chunking currently uses fixed-size strategy
- Tool traces depend on ADK event structure

---

# Future Improvements

- Redis-backed orchestration sessions
- Streaming responses
- Hybrid retrieval
- Better agent planning
- Docker deployment

---

# Author

Avishi Tayal