import feedparser
from datetime import datetime, timezone

FEEDS = [
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://cointelegraph.com/rss"
]

def fetch_rss(limit_per_feed: int = 20):
    articles = []
    for url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:limit_per_feed]:
            published = entry.get("published_parsed")
            ts = datetime.now(timezone.utc).isoformat() if not published else datetime(*published[:6], tzinfo=timezone.utc).isoformat()
            articles.append({
                "title": entry.get("title", ""),
                "summary": entry.get("summary", ""),
                "url": entry.get("link", ""),
                "timestamp": ts,
                "source": "rss"
            })
    return articles
