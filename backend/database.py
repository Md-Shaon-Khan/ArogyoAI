import os
from pathlib import Path
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from config import settings

# Force-load .env from the backend folder to avoid Windows env caching issues
load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

_client: AsyncIOMotorClient | None = None


def get_client() -> AsyncIOMotorClient:
    global _client
    if _client is None:
        # Prefer an explicit environment variable if present; fall back to settings
        mongo_url = os.getenv("MONGODB_URL") or settings.MONGODB_URL
        _client = AsyncIOMotorClient(mongo_url)
    return _client


def get_db():
    return get_client()[settings.DB_NAME]


async def close_db():
    global _client
    if _client:
        _client.close()
        _client = None
