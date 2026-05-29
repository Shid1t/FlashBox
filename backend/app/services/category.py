from typing import Optional, List
from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate


class CategoryService:
    def __init__(self, db: Session):
        self.db = db

    def create_category(self, user_id: int, category_data: CategoryCreate) -> Category:
        category = Category(
            user_id=user_id,
            name=category_data.name,
            description=category_data.description,
            sort_order=category_data.sort_order
        )
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def get_categories(self, user_id: int) -> List[Category]:
        return self.db.query(Category).filter(
            Category.user_id == user_id
        ).order_by(Category.sort_order, Category.id).all()

    def get_category_by_id(self, user_id: int, category_id: int) -> Optional[Category]:
        return self.db.query(Category).filter(
            Category.id == category_id,
            Category.user_id == user_id
        ).first()

    def update_category(self, user_id: int, category_id: int, category_data: CategoryUpdate) -> Optional[Category]:
        category = self.get_category_by_id(user_id, category_id)
        if not category:
            return None

        update_data = category_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(category, key, value)

        self.db.commit()
        self.db.refresh(category)
        return category

    def delete_category(self, user_id: int, category_id: int) -> bool:
        category = self.get_category_by_id(user_id, category_id)
        if not category:
            return False
        
        self.db.delete(category)
        self.db.commit()
        return True

    def get_user_stats(self, user_id: int) -> dict:
        total_categories = self.db.query(Category).filter(
            Category.user_id == user_id
        ).count()

        return {"total_categories": total_categories}
