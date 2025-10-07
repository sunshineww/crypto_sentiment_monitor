from pydantic import BaseModel
from typing import Optional, List, Any

class SearchQuery(BaseModel):
    text: Optional[str] = None
    lang: Optional[str] = None
    size: Optional[int] = 50

class SearchResponse(BaseModel):
    items: List[Any]
    total: int
