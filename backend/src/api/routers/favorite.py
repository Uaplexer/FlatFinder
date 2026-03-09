from fastapi import APIRouter

from src.infrastructure.db.repositories.favorite import FavoriteRepo

router = APIRouter()


@router.get('')
async def get_all_favorites(repository: FavoriteRepo):
    return await repository.get_all()


