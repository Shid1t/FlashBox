from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LinkPreviewRequest(BaseModel):
    url: str


class LinkPreviewResponse(BaseModel):
    id: int
    card_id: int
    url: str
    title: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    site_name: Optional[str] = None
    favicon_url: Optional[str] = None
    platform: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
