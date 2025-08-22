from sqlalchemy import Column, Integer, String, Boolean
from app.infrastructure.db.base import Base


class BuggieDB(Base):
    __tablename__ = "buggies"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, index=True)
    description = Column(String(100))
    is_available = Column(Boolean, default=True)
    active = Column(Boolean, default=True)
