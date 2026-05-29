from fastapi import APIRouter
from app.api.auth import router as auth_router
from app.api.cards import router as cards_router
from app.api.categories import router as categories_router
from app.api.tags import router as tags_router
from app.api.uploads import router as uploads_router
from app.api.link_preview import router as link_preview_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(cards_router, prefix="/cards", tags=["cards"])
api_router.include_router(categories_router, prefix="/categories", tags=["categories"])
api_router.include_router(tags_router, prefix="/tags", tags=["tags"])
api_router.include_router(uploads_router, prefix="/uploads", tags=["uploads"])
api_router.include_router(link_preview_router, prefix="/link-preview", tags=["link-preview"])
