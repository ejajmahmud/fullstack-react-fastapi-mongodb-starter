from datetime import datetime
from typing import List

from application.dependencies.mongo_client import MongoClientDepends
from config import config
from fastapi import APIRouter
from schemes.status_check import StatusCheck
from schemes.status_check_creation import StatusCheckCreation

# Create a router with the /status prefix
status_router = APIRouter(prefix="/status")


@status_router.post("/", response_model=StatusCheck)
async def create_status_check(
    input: StatusCheckCreation,
    mongo_client: MongoClientDepends,
):
    status_dict = input.model_dump()
    status_object = StatusCheck(**status_dict)

    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_object.model_dump()
    doc["timestamp"] = doc["timestamp"].isoformat()

    collection = mongo_client[config.MONGODB_DATABASE_NAME]
    await collection.status_checks.insert_one(doc)
    mongo_client.close()
    return status_object


@status_router.get("/", response_model=List[StatusCheck])
async def get_status_checks(mongo_client: MongoClientDepends):
    # Exclude MongoDB's _id field from the query results
    collection = mongo_client[config.MONGODB_DATABASE_NAME]
    status_checks = await collection.status_checks.find(
        {}, {"_id": 0}
    ).to_list(1000)

    mongo_client.close()

    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check["timestamp"], str):
            check["timestamp"] = datetime.fromisoformat(check["timestamp"])

    return status_checks
