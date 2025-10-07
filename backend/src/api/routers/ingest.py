from fastapi import APIRouter
from ...storage.elasticsearch_handler import get_es, ensure_index
from ...collectors.fetch_rss import fetch_rss
from ...utils.language_detect import detect_lang
from ...utils.text_cleaning import basic_clean
from ...analyzers.sentiment_analyzer import analyze_sentiment

router = APIRouter(prefix="/ingest", tags=["ingest"])

@router.post("/rss")
def ingest_rss():
    es = get_es()
    ensure_index(es)
    articles = fetch_rss(limit_per_feed=20)
    count = 0
    for a in articles:
        lang = detect_lang((a.get("title","") + " " + a.get("summary","")).strip()[:200]) or "en"
        clean = basic_clean(a.get("title","") + " " + a.get("summary",""), lang=lang)
        sent = analyze_sentiment(clean, lang=lang)
        doc = {
            **a,
            "lang": lang,
            "text": a.get("title","") + "\n" + a.get("summary",""),
            "clean_text": clean,
            "sentiment": sent
        }
        es.index(index="crypto_sentiment", document=doc)
        count += 1
    return {"indexed": count}
