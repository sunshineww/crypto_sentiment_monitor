# Architecture
- Collectors (RSS) -> Clean -> Lang detect -> Sentiment(ZH/EN) -> Elasticsearch
- FastAPI exposes ingest/query/stat endpoints
- Vue dashboard calls the API
