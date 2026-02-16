from fastapi import APIRouter, Body

from src.application.favorite.service import FavoriteServ
from src.application.favorite.repository import FavoriteRepo

router = APIRouter()


@router.get('')
async def get_all_favorites(repository: FavoriteRepo):
    return await repository.get_all()

@router.post('')
async def toggle(service: FavoriteServ, listing_id: int = Body(ge=1)):
    return await service.toggle(listing_id)
