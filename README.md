# Data Preprocessing Agent

> AI-powered data cleaning and preprocessing toolkit with a Streamlit UI and FastAPI backend.

## Project Summary

Data Preprocessing Agent is a small, modular project that provides rule-based and AI-assisted data cleaning workflows. It accepts datasets via file upload (CSV / Excel), database queries, or external APIs, applies deterministic cleaning routines and optional LLM-powered transformations, and returns cleaned, structured data.

## Features

- Clean CSV / Excel files via Streamlit UI.
- Clean data fetched from a database (SQL query) or an external API.
- Rule-based cleaning: missing values, type conversion, duplicate removal.
- AI-assisted cleaning using an OpenAI-based agent for advanced data normalization and suggestions.
- Simple FastAPI backend exposing endpoints consumed by the Streamlit UI.

## Tech Stack

- Python 3.10+ (recommended: 3.11)
- FastAPI (backend)
- Streamlit (UI)
- pandas, numpy (data processing)
- SQLAlchemy / psycopg2 (database access)
- OpenAI / LangChain / LangGraph (AI agent integration)

See `requirements.txt` for pinned packages.

## Repository Layout

- `app/` — Streamlit UI (`app.py`) that calls the FastAPI backend.
- `scripts/` — core application logic and utilities:
  - `backend.py` — FastAPI app exposing `/clean-data`, `/clean-db`, `/clean-api`.
  - `ai_agent.py` — AI agent wrapper that uses OpenAI to post-process datasets.
  - `data_cleaning.py` — deterministic cleaning helpers (missing values, duplicates, types).
  - `test_postgres_connection.py` — small script to validate Postgres connectivity.
  - other helpers and orchestration scripts.
- `data/` — sample CSV files.
- `requirements.txt` — Python dependencies.

## Quickstart

1. Create & activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set required environment variables (recommended):

- `OPENAI_API_KEY` — your OpenAI API key (required for `ai_agent.py`).
- Optionally: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` when using the database features.

You can also pass a full SQLAlchemy DB URL (e.g. `postgresql://user:pass@host:port/dbname`) to the `/clean-db` endpoint or via the Streamlit input.

4. Start the FastAPI backend (from project root):

```bash
uvicorn scripts.backend:app --reload --host 127.0.0.1 --port 8000
```

5. Start the Streamlit UI (in a separate terminal):

```bash
streamlit run app/app.py
```

Open the Streamlit UI in your browser (usually `http://localhost:8501`).


## Running the individual scripts

- Test DB connection:

```bash
python scripts/test_postgres_connection.py
```

- Run the backend directly for development:

```bash
python scripts/backend.py
```

