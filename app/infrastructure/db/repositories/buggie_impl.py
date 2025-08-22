from sqlalchemy.orm import Session
from typing import List, Optional
from app.domain.entities.buggie import Buggie
from app.domain.repositories.buggie_repo import BuggieRepository
from app.domain.value_objects.buggie_code import BuggieCode
from app.domain.value_objects.description_bugguie import DescriptionBuggie
from app.infrastructure.db.models.buggie_db import BuggieDB


class BuggieRepositoryImpl(BuggieRepository):
    def __init__(self, db_session: Session):
        self.db = db_session

    def get_all(self) -> List[Buggie]:
        records = self.db.query(BuggieDB).all()
        return [self._to_entity(r) for r in records]

    def get_by_id(self, buggie_id: int) -> Optional[Buggie]:
        r = self.db.query(BuggieDB).filter(BuggieDB.id == buggie_id).first()
        return self._to_entity(r) if r else None

    def create(self, buggie: Buggie) -> Buggie:
        new = BuggieDB(
            code=str(buggie.code),
            description=str(buggie.description),
            is_available=buggie.is_available,
            active=buggie.active
        )
        self.db.add(new)
        self.db.commit()
        self.db.refresh(new)
        return self._to_entity(new)

    def update(self, buggie: Buggie) -> Buggie:
        record = self.db.query(BuggieDB).filter(
            BuggieDB.id == buggie.id).first()
        if not record:
            raise ValueError("Buggie no encontrada para actualizar.")

        record.code = str(buggie.code)
        record.description = str(buggie.description)
        record.is_available = buggie.is_available
        record.active = buggie.active

        self.db.commit()
        self.db.refresh(record)
        return self._to_entity(record)

    def delete(self, buggie_id: int) -> None:
        record = self.db.query(BuggieDB).filter(
            BuggieDB.id == buggie_id).first()
        if not record:
            raise ValueError("Buggie no encontrada para eliminar.")

        # Soft delete
        record.active = False
        self.db.commit()

    def _to_entity(self, record: BuggieDB) -> Buggie:
        return Buggie(
            id=record.id,
            code=BuggieCode(record.code),
            description=DescriptionBuggie(record.description),
            is_available=record.is_available,
            active=record.active
        )
