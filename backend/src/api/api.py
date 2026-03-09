from fastapi import APIRouter

from src.core.config import settings

from src.api.routers.listing import router as listings_router
from src.api.routers.request import router as requests_router
from src.api.routers.favorite import router as favorites_router

router = APIRouter(prefix=settings.api_v1.prefix)

router.include_router(listings_router, prefix='/listings', tags=['Listings'])
router.include_router(requests_router, prefix='/requests', tags=['Requests'])
router.include_router(favorites_router, prefix='/favorites', tags=['Favorites'])
