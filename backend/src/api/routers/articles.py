from fastapi import APIRouter, Query
from typing import List, Optional, Any
from ..models.schemas import SearchQuery, SearchResponse
from ...storage.elasticsearch_handler import get_es, INDEX_NAME

router = APIRouter(prefix="/articles", tags=["articles"])

@router.post("/query", response_model=SearchResponse)
def query_articles(q: SearchQuery):
    es = get_es()
    must = []
    if q.text:
        must.append({"multi_match": {"query": q.text, "fields": ["title^2", "text", "clean_text"]}})
    if q.lang:
        must.append({"term": {"lang": q.lang}})
    body = {
        "query": {"bool": {"must": must or {"match_all": {}}}},
        "sort": [{"timestamp": {"order": "desc"}}],
        "size": q.size or 50
    }
    res = es.search(index=INDEX_NAME, body=body)
    hits = [h["_source"] for h in res["hits"]["hits"]]
    return {"items": hits, "total": res["hits"]["total"]["value"]}
