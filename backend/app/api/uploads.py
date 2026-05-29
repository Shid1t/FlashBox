from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.attachment import AttachmentResponse
from app.services.upload import UploadService
from app.services.card import CardService
from app.utils.deps import get_current_user
from app.models.user import User
from app.core.config import get_settings

settings = get_settings()

router = APIRouter()


@router.post("", response_model=AttachmentResponse)
async def upload_file(
    card_id: int,
    file: UploadFile = File(...),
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
    
    if file.size and file.size > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum limit of {settings.MAX_UPLOAD_SIZE} bytes"
        )
    
    upload_service = UploadService(db)
    attachment = await upload_service.upload_file(card_id, file)
    return AttachmentResponse.model_validate(attachment)


@router.delete("/{attachment_id}")
def delete_file(
    attachment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    upload_service = UploadService(db)
    success = upload_service.delete_attachment(attachment_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attachment not found"
        )
    return {"message": "Attachment deleted successfully"}
