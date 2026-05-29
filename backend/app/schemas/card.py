from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime
from app.schemas.category import CategoryResponse
from app.schemas.tag import TagResponse
from app.schemas.attachment import AttachmentResponse
from app.schemas.link_preview import LinkPreviewResponse


class CardCreate(BaseModel):
    type: str = "idea"
    title: Optional[str] = None
    content: Optional[str] = None
    category_id: Optional[int] = None
    tag_ids: Optional[List[int]] = []
    source_url: Optional[str] = None


class CardUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category_id: Optional[int] = None
    tag_ids: Optional[List[int]] = None
    is_favorite: Optional[bool] = None
    is_archived: Optional[bool] = None


class CardResponse(BaseModel):
    id: int
    user_id: int
    type: str
    title: Optional[str] = None
    content: Optional[str] = None
    summary: Optional[str] = None
    category_id: Optional[int] = None
    is_favorite: bool
    is_archived: bool
    source_url: Optional[str] = None
    source_platform: Optional[str] = None
    cover_image_url: Optional[str] = None
    metadata: Optional[Any] = None
    created_at: datetime
    updated_at: datetime
    category: Optional[CategoryResponse] = None
    tags: List[TagResponse] = []
    attachments: List[AttachmentResponse] = []
    link_preview: Optional[LinkPreviewResponse] = None

    class Config:
        from_attributes = True


class CardListResponse(BaseModel):
    items: List[CardResponse]
    total: int
    page: int
    page_size: int
    pages: int
