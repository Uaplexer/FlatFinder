from fastapi import APIRouter

from src.core.config import settings

from src.application.listing.router import router as listings_router
from src.application.request.router import router as requests_router
from src.application.favorite.router import router as favorite_router

router = APIRouter(prefix=settings.api_v1.prefix)

router.include_router(listings_router, prefix='/listings', tags=['Listings'])
router.include_router(requests_router, prefix='/requests', tags=['Requests'])
router.include_router(favorite_router, prefix='/favorites', tags=['Favorites'])
