import os
from elasticsearch import Elasticsearch

ES_HOST = os.getenv("ES_HOST", "http://localhost:9200")
INDEX_NAME = os.getenv("INDEX_NAME", "crypto_sentiment")

def get_es() -> Elasticsearch:
    return Elasticsearch(ES_HOST)

def ensure_index(es: Elasticsearch):
    if not es.indices.exists(index=INDEX_NAME):
        from pathlib import Path
        import json
        mapping = json.loads(Path("config/es_index.json").read_text())
        es.indices.create(index=INDEX_NAME, **mapping)

def index_doc(es: Elasticsearch, doc: dict):
    es.index(index=INDEX_NAME, document=doc)
