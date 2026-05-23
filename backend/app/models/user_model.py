"""User model placeholder."""
from pydantic import BaseModel


class User(BaseModel):
    id: int
    email: str
