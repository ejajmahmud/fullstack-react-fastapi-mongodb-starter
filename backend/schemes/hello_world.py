from pydantic import BaseModel


class HelloWorld(BaseModel):
    message: str = "Hello, world!"
