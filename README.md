# Crypto Sentiment Monitor (PoC) — ZH/EN + Elasticsearch + Vue

This is a ready-to-run project template for a crypto public-opinion (舆情) monitoring system.

- **Languages**: Chinese + English
- **Backend**: Python FastAPI, Elasticsearch for indexing/aggregation
- **Frontend**: Vue 3 + Vite (simple dashboard)
- **Goal**: Fetch sources (e.g., RSS), run sentiment, index to ES, visualize on a dashboard

## Quick Start (Dev)

1. **Elasticsearch** (single-node):
   ```bash
   docker compose up -d elasticsearch
   ```

2. **Backend** (FastAPI):
   ```bash
   cd backend
   cp .env.example .env
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
   ```

3. **Frontend** (Vue + Vite):
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

   Visit: http://localhost:5173

## Docker Compose (all-in-one)
You can also run everything with compose (frontend in dev server):
```bash
docker compose up --build
```

## Structure
```
crypto_sentiment_monitor/
  backend/        # FastAPI + ES client + pipelines
  frontend/       # Vue 3 + Vite dashboard
  docs/
  docker-compose.yml
```

## Notes
- Sentiment models are pluggable; default placeholders provided. For PoC, you can swap in
  HF pipelines for ZH/EN quickly. See `backend/src/analyzers/sentiment_analyzer.py`.
- ES index template in `backend/config/es_index.json`.
- This template is intentionally minimal—grow it per your Sprint plan.
