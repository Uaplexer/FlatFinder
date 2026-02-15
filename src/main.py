import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api import router as api_router
from src.core.config import settings
from src.core.log import setup_logging

from src.infrastructure.db.orm import *  # noqa


@asynccontextmanager
async def lifespan(_app):
    sys.stdout.reconfigure(encoding="utf-8")
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(api_router)
