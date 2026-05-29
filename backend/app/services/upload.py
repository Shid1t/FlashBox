
import os
import uuid
import aiofiles
from typing import Optional
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.attachment import Attachment
from app.core.config import get_settings

settings = get_settings()


class UploadService:
    def __init__(self, db: Session):
        self.db = db

    async def upload_file(self, card_id: int, file: UploadFile) -> Attachment:
        file_ext = os.path.splitext(file.filename)[1] if file.filename else ""
        unique_filename = f"{uuid.uuid4()}{file_ext}"
        
        upload_dir = settings.UPLOAD_DIR
        os.makedirs(upload_dir, exist_ok=True)
        
        file_path = os.path.join(upload_dir, unique_filename)
        
        async with aiofiles.open(file_path, 'wb') as f:
            content = await file.read()
            await f.write(content)

        file_size = len(content)
        file_type = file.content_type or "application/octet-stream"

        attachment = Attachment(
            card_id=card_id,
            file_type=file_type,
            file_url=f"/uploads/{unique_filename}",
            original_filename=file.filename,
            file_size=file_size
        )
        
        self.db.add(attachment)
        self.db.commit()
        self.db.refresh(attachment)
        return attachment

    def delete_attachment(self, attachment_id: int) -> bool:
        attachment = self.db.query(Attachment).filter(Attachment.id == attachment_id).first()
        if not attachment:
            return False
        
        file_path = os.path.join(settings.UPLOAD_DIR, os.path.basename(attachment.file_url))
        if os.path.exists(file_path):
            os.remove(file_path)
        
        self.db.delete(attachment)
        self.db.commit()
        return True

    def get_attachments_by_card(self, card_id: int):
        return self.db.query(Attachment).filter(Attachment.card_id == card_id).all()
