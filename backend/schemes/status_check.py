from datetime import datetime, timezone
from uuid import uuid4 as generate_uuid

from pydantic import ConfigDict, Field
from schemes.status_check_creation import StatusCheckCreation


class StatusCheck(StatusCheckCreation):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field

    id: str = Field(default_factory=lambda: str(generate_uuid()))
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
