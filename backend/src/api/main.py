import os
from fastapi import FastAPI
from ..storage.elasticsearch_handler import get_es, ensure_index
from .routers import articles, stats, ingest

app = FastAPI(title="Crypto Sentiment Monitor API", version="0.1.0")

@app.on_event("startup")
def on_startup():
    es = get_es()
    ensure_index(es)

@app.get("/health")
def health():
    return {"ok": True}

app.include_router(articles.router)
app.include_router(stats.router)
app.include_router(ingest.router)
