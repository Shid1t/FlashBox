from typing import Optional, List
from sqlalchemy.orm import Session
from app.models.tag import Tag
from app.schemas.tag import TagCreate


class TagService:
    def __init__(self, db: Session):
        self.db = db

    def create_tag(self, user_id: int, tag_data: TagCreate) -> Tag:
        existing_tag = self.db.query(Tag).filter(
            Tag.user_id == user_id,
            Tag.name == tag_data.name
        ).first()
        
        if existing_tag:
            return existing_tag

        tag = Tag(user_id=user_id, name=tag_data.name)
        self.db.add(tag)
        self.db.commit()
        self.db.refresh(tag)
        return tag

    def get_tags(self, user_id: int) -> List[Tag]:
        return self.db.query(Tag).filter(
            Tag.user_id == user_id
        ).order_by(Tag.name).all()

    def get_tag_by_id(self, user_id: int, tag_id: int) -> Optional[Tag]:
        return self.db.query(Tag).filter(
            Tag.id == tag_id,
            Tag.user_id == user_id
        ).first()

    def delete_tag(self, user_id: int, tag_id: int) -> bool:
        tag = self.get_tag_by_id(user_id, tag_id)
        if not tag:
            return False
        
        self.db.delete(tag)
        self.db.commit()
        return True

    def get_user_stats(self, user_id: int) -> dict:
        total_tags = self.db.query(Tag).filter(
            Tag.user_id == user_id
        ).count()

        return {"total_tags": total_tags}
