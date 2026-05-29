from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.card import CardCreate, CardUpdate, CardResponse, CardListResponse
from app.services.card import CardService
from app.utils.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("", response_model=CardListResponse)
def get_cards(
    keyword: Optional[str] = None,
    category_id: Optional[int] = None,
    tag_id: Optional[int] = None,
    type: Optional[str] = None,
    is_favorite: Optional[bool] = None,
    is_archived: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    cards, total = card_service.get_cards(
        user_id=current_user.id,
        keyword=keyword,
        category_id=category_id,
        tag_id=tag_id,
        card_type=type,
        is_favorite=is_favorite,
        is_archived=is_archived,
        page=page,
        page_size=page_size
    )
    
    return CardListResponse(
        items=[CardResponse.model_validate(card) for card in cards],
        total=total,
        page=page,
        page_size=page_size,
        pages=(total + page_size - 1) // page_size
    )


@router.post("", response_model=CardResponse)
def create_card(
    card_data: CardCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    card = card_service.create_card(current_user.id, card_data)
    return CardResponse.model_validate(card)


@router.get("/{card_id}", response_model=CardResponse)
def get_card(
    card_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    card = card_service.get_card_by_id(current_user.id, card_id)
    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Card not found"
        )
    return CardResponse.model_validate(card)


@router.put("/{card_id}", response_model=CardResponse)
def update_card(
    card_id: int,
    card_data: CardUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    card = card_service.update_card(current_user.id, card_id, card_data)
    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Card not found"
        )
    return CardResponse.model_validate(card)


@router.delete("/{card_id}")
def delete_card(
    card_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    success = card_service.delete_card(current_user.id, card_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Card not found"
        )
    return {"message": "Card deleted successfully"}


@router.post("/{card_id}/favorite", response_model=CardResponse)
def toggle_favorite(
    card_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    card = card_service.toggle_favorite(current_user.id, card_id)
    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Card not found"
        )
    return CardResponse.model_validate(card)


@router.post("/{card_id}/archive", response_model=CardResponse)
def toggle_archive(
    card_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    card_service = CardService(db)
    card = card_service.toggle_archive(current_user.id, card_id)
    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Card not found"
        )
    return CardResponse.model_validate(card)
