
import re
import httpx
from typing import Optional
from sqlalchemy.orm import Session
from app.models.link_preview import LinkPreview
from app.models.card import Card
from app.schemas.link_preview import LinkPreviewRequest


class LinkPreviewService:
    def __init__(self, db: Session):
        self.db = db

    def detect_platform(self, url: str) -> Optional[str]:
        youtube_pattern = r'(youtube\.com|youtu\.be)'
        bilibili_pattern = r'bilibili\.com'
        douyin_pattern = r'(douyin\.com|iesdouyin\.com)'
        twitter_pattern = r'(twitter\.com|x\.com)'
        
        if re.search(youtube_pattern, url):
            return "youtube"
        elif re.search(bilibili_pattern, url):
            return "bilibili"
        elif re.search(douyin_pattern, url):
            return "douyin"
        elif re.search(twitter_pattern, url):
            return "twitter"
        return None

    async def fetch_link_preview(self, url: str) -> dict:
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(url, follow_redirects=True)
                html = response.text
                
                title = self._extract_meta(html, 'og:title') or self._extract_title(html)
                description = self._extract_meta(html, 'og:description') or self._extract_meta(html, 'description')
                image_url = self._extract_meta(html, 'og:image')
                site_name = self._extract_meta(html, 'og:site_name')
                
                platform = self.detect_platform(url)
                
                return {
                    "title": title,
                    "description": description,
                    "image_url": image_url,
                    "site_name": site_name,
                    "platform": platform
                }
        except Exception:
            return {
                "title": None,
                "description": None,
                "image_url": None,
                "site_name": None,
                "platform": self.detect_platform(url)
            }

    def _extract_meta(self, html: str, property_name: str) -> Optional[str]:
        pattern = f'<meta[^>]*property="{property_name}"[^>]*content="([^"]*)"'
        match = re.search(pattern, html)
        if match:
            return match.group(1)
        
        pattern = f'<meta[^>]*name="{property_name}"[^>]*content="([^"]*)"'
        match = re.search(pattern, html)
        if match:
            return match.group(1)
        
        return None

    def _extract_title(self, html: str) -> Optional[str]:
        match = re.search(r'<title>([^<]*)</title>', html)
        return match.group(1) if match else None

    def save_link_preview(self, card_id: int, url: str, preview_data: dict) -> LinkPreview:
        link_preview = LinkPreview(
            card_id=card_id,
            url=url,
            title=preview_data.get("title"),
            description=preview_data.get("description"),
            image_url=preview_data.get("image_url"),
            site_name=preview_data.get("site_name"),
            platform=preview_data.get("platform")
        )
        self.db.add(link_preview)
        self.db.commit()
        self.db.refresh(link_preview)
        return link_preview

    def get_link_preview(self, card_id: int) -> Optional[LinkPreview]:
        return self.db.query(LinkPreview).filter(LinkPreview.card_id == card_id).first()
