
from pydantic import BaseModel
from typing import Optional
from app.domain.entities.buggie import Buggie


class BuggieIn(BaseModel):
    code: str
    description: Optional[str] = None

    @classmethod
    def from_entity(cls, entity: Buggie) -> "BuggieIn":
        return cls(
            code=entity.code,
            description=entity.description,
        )


class BuggieOut(BaseModel):
    id: int
    code: str
    description: Optional[str]
    is_available: bool
    active: bool

    class Config:
        orm_mode = True

    @classmethod
    def from_entity(cls, entity: Buggie) -> "BuggieOut":
        return cls(
            id=entity.id,
            code=entity.code.__str__(),
            description=entity.description.__str__(),
            is_available=entity.is_available,
            active=entity.active,
        )
