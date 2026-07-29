from pydantic import BaseModel


class StatusCheckCreation(BaseModel):
    client_name: str
