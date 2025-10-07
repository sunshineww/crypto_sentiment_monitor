from fastapi import APIRouter
from ...storage.elasticsearch_handler import get_es, INDEX_NAME

router = APIRouter(prefix="/stats", tags=["stats"])

@router.get("/sentiment")
def sentiment_stats():
    es = get_es()
    body = {
        "size": 0,
        "aggs": {
            "by_sentiment": {"terms": {"field": "sentiment.label"}}
        }
    }
    res = es.search(index=INDEX_NAME, body=body)
    buckets = res["aggregations"]["by_sentiment"]["buckets"]
    return {"buckets": buckets}
