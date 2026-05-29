from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.tag import TagCreate, TagResponse
from app.services.tag import TagService
from app.utils.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("", response_model=List[TagResponse])
def get_tags(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tag_service = TagService(db)
    tags = tag_service.get_tags(current_user.id)
    return [TagResponse.model_validate(tag) for tag in tags]


@router.post("", response_model=TagResponse)
def create_tag(
    tag_data: TagCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tag_service = TagService(db)
    tag = tag_service.create_tag(current_user.id, tag_data)
    return TagResponse.model_validate(tag)


@router.delete("/{tag_id}")
def delete_tag(
    tag_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tag_service = TagService(db)
    success = tag_service.delete_tag(current_user.id, tag_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found"
        )
    return {"message": "Tag deleted successfully"}
