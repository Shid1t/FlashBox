from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.card import Card
from app.models.tag import Tag
from app.schemas.card import CardCreate, CardUpdate


class CardService:
    def __init__(self, db: Session):
        self.db = db

    def create_card(self, user_id: int, card_data: CardCreate) -> Card:
        card = Card(
            user_id=user_id,
            type=card_data.type,
            title=card_data.title,
            content=card_data.content,
            source_url=card_data.source_url,
            category_id=card_data.category_id
        )
        
        if card_data.tag_ids:
            tags = self.db.query(Tag).filter(
                Tag.id.in_(card_data.tag_ids),
                Tag.user_id == user_id
            ).all()
            card.tags = tags
        
        self.db.add(card)
        self.db.commit()
        self.db.refresh(card)
        return card

    def get_cards(
        self,
        user_id: int,
        keyword: Optional[str] = None,
        category_id: Optional[int] = None,
        tag_id: Optional[int] = None,
        card_type: Optional[str] = None,
        is_favorite: Optional[bool] = None,
        is_archived: Optional[bool] = None,
        page: int = 1,
        page_size: int = 20
    ) -> tuple[List[Card], int]:
        query = self.db.query(Card).filter(
            Card.user_id == user_id,
            Card.deleted_at.is_(None)
        )

        if keyword:
            query = query.filter(
                (Card.title.ilike(f"%{keyword}%")) |
                (Card.content.ilike(f"%{keyword}%"))
            )
        
        if category_id:
            query = query.filter(Card.category_id == category_id)
        
        if tag_id:
            query = query.filter(Card.tags.any(Tag.id == tag_id))
        
        if card_type:
            query = query.filter(Card.type == card_type)
        
        if is_favorite is not None:
            query = query.filter(Card.is_favorite == is_favorite)
        
        if is_archived is not None:
            query = query.filter(Card.is_archived == is_archived)

        total = query.count()
        
        cards = query.order_by(Card.created_at.desc()).offset(
            (page - 1) * page_size
        ).limit(page_size).all()

        return cards, total

    def get_card_by_id(self, user_id: int, card_id: int) -> Optional[Card]:
        return self.db.query(Card).filter(
            Card.id == card_id,
            Card.user_id == user_id,
            Card.deleted_at.is_(None)
        ).first()

    def update_card(self, user_id: int, card_id: int, card_data: CardUpdate) -> Optional[Card]:
        card = self.get_card_by_id(user_id, card_id)
        if not card:
            return None

        update_data = card_data.model_dump(exclude_unset=True)
        
        if "tag_ids" in update_data:
            tag_ids = update_data.pop("tag_ids")
            if tag_ids is not None:
                tags = self.db.query(Tag).filter(
                    Tag.id.in_(tag_ids),
                    Tag.user_id == user_id
                ).all()
                card.tags = tags

        for key, value in update_data.items():
            setattr(card, key, value)

        self.db.commit()
        self.db.refresh(card)
        return card

    def delete_card(self, user_id: int, card_id: int) -> bool:
        card = self.get_card_by_id(user_id, card_id)
        if not card:
            return False
        
        from datetime import datetime
        card.deleted_at = datetime.utcnow()
        self.db.commit()
        return True

    def toggle_favorite(self, user_id: int, card_id: int) -> Optional[Card]:
        card = self.get_card_by_id(user_id, card_id)
        if not card:
            return None
        
        card.is_favorite = not card.is_favorite
        self.db.commit()
        self.db.refresh(card)
        return card

    def toggle_archive(self, user_id: int, card_id: int) -> Optional[Card]:
        card = self.get_card_by_id(user_id, card_id)
        if not card:
            return None
        
        card.is_archived = not card.is_archived
        self.db.commit()
        self.db.refresh(card)
        return card

    def get_user_stats(self, user_id: int) -> dict:
        total_cards = self.db.query(Card).filter(
            Card.user_id == user_id,
            Card.deleted_at.is_(None)
        ).count()
        
        favorite_cards = self.db.query(Card).filter(
            Card.user_id == user_id,
            Card.is_favorite == True,
            Card.deleted_at.is_(None)
        ).count()
        
        archived_cards = self.db.query(Card).filter(
            Card.user_id == user_id,
            Card.is_archived == True,
            Card.deleted_at.is_(None)
        ).count()

        return {
            "total_cards": total_cards,
            "favorite_cards": favorite_cards,
            "archived_cards": archived_cards
        }
