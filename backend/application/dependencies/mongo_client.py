from typing import Annotated

from fastapi import Depends
from config import config
from motor.motor_asyncio import AsyncIOMotorClient

# MongoDB connection
def get_mongodb_client() -> AsyncIOMotorClient:
    return AsyncIOMotorClient(config.MONGODB_DATABASE_URL)

MongoClientDepends = Annotated[AsyncIOMotorClient, Depends(get_mongodb_client)]
