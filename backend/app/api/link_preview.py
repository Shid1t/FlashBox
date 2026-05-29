from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.link_preview import LinkPreviewRequest, LinkPreviewResponse
from app.services.link_preview import LinkPreviewService
from app.utils.deps import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("", response_model=LinkPreviewResponse)
async def preview_link(
    request: LinkPreviewRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    link_preview_service = LinkPreviewService(db)
    preview_data = await link_preview_service.fetch_link_preview(request.url)
    
    from app.models.link_preview import LinkPreview
    link_preview = LinkPreview(
        card_id=0,
        url=request.url,
        title=preview_data.get("title"),
        description=preview_data.get("description"),
        image_url=preview_data.get("image_url"),
        site_name=preview_data.get("site_name"),
        platform=preview_data.get("platform")
    )
    
    return LinkPreviewResponse.model_validate(link_preview)
