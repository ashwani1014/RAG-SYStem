# RAG-SYStem

A Retrieval-Augmented Generation (RAG) backend service built with FastAPI.

## Tech Stack

- **Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **Configuration & Validation:** Pydantic, Pydantic Settings, python-dotenv

## Project Structure

```text
Rag-System/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints.py    # v1 API route handlers
│   │       └── router.py       # v1 API router
│   ├── core/
│   │   ├── config.py           # Application settings
│   │   └── logging.py          # Logging configuration
│   └── main.py                 # FastAPI application entrypoint
├── tests/                      # Test suite
├── .env                        # Environment variables (not tracked)
├── .gitignore                  # Git ignore rules
├── requirements.txt            # Python dependencies
└── README.MD                   # Project documentation
```

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ashwani1014/RAG-SYStem.git
   cd RAG-SYStem
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/macOS
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
uvicorn app.main:app --reload
```

## API Endpoints

- `GET /` — Root welcome endpoint
- `GET /api/v1/health` — Returns service health status
- `GET /api/v1/info` — Returns basic service metadata
- `GET /api/v1/ready` — Returns service readiness status
- `POST /api/v1/query` — Submit a RAG query and receive an answer with sources
- `POST /api/v1/ingest` — Ingest and chunk a document into the RAG index
- `GET /api/v1/documents` — List all indexed documents
- `GET /api/v1/documents/{document_id}` — Retrieve a single indexed document by ID
- `DELETE /api/v1/documents/{document_id}` — Remove a document and its chunks from the index
- `DELETE /api/v1/documents` — Clear all indexed documents and chunks
- `GET /api/v1/stats` — Returns indexed document and chunk counts

## Running Tests

```bash
pytest
```

## Environment Variables

- `APP_NAME` — Application name (default: `RAG-SYStem`)
- `ENVIRONMENT` — Runtime environment (default: `development`)
- `LOG_LEVEL` — Logging level (default: `INFO`)
- `CHUNK_SIZE` — Document chunk size in characters (default: `500`)
- `CHUNK_OVERLAP` — Overlap between consecutive chunks (default: `50`)
- `MIN_SCORE_THRESHOLD` — Minimum relevance score for retrieved chunks (default: `0.0`)
- `ALLOWED_ORIGINS` — CORS allowed origins list (default: `["*"]`)
