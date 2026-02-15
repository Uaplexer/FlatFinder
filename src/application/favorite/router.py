from fastapi import APIRouter

from src.application.favorite.repository import FavoriteRepo

router = APIRouter()


@router.get('')
async def get_all_favorites(repository: FavoriteRepo):
    return await repository.get_all()
