from typing import List, Optional
from app.domain.entities.buggie import Buggie
from app.domain.value_objects.description_bugguie import DescriptionBuggie
from app.domain.value_objects.buggie_code import BuggieCode
from app.domain.repositories.buggie_repo import BuggieRepository


class BuggieService:
    def __init__(self, repository: BuggieRepository):
        self.repository = repository

    def create_buggie(self, code: str, description: str) -> Buggie:
        buggie_code = BuggieCode(code)

        # Validar que el código no exista (unicidad)
        all_buggies = self.repository.get_all()
        if any(b.code == buggie_code for b in all_buggies):
            raise ValueError("Ya existe un buggie con ese código.")

        buggie = Buggie(
            id=None,
            code=buggie_code,
            description=DescriptionBuggie(description),
            is_available=True,
            active=True
        )
        return self.repository.create(buggie)

    def get_all_buggies(self) -> List[Buggie]:
        return self.repository.get_all()

    def get_buggie_by_id(self, buggie_id: int) -> Optional[Buggie]:
        return self.repository.get_by_id(buggie_id)

    def update_buggie(self, buggie_id: int, code: str, description: str,
                      is_available: bool, active: bool) -> Optional[Buggie]:
        if buggie_id is None:
            raise ValueError("Se requiere el ID para actualizar una buggie.")

        existing = self.repository.get_by_id(buggie_id)
        if not existing:
            return None

        updated = Buggie(
            id=buggie_id,
            code=BuggieCode(code),
            description=DescriptionBuggie(description),
            is_available=is_available,
            active=active
        )
        return self.repository.update(updated)

    def delete_buggie(self, buggie_id: int) -> bool:
        
        if buggie_id is None:
            raise ValueError("Se requiere el ID para actualizar una buggie.")

        existing = self.repository.get_by_id(buggie_id)
        if not existing:
            return False

        # Soft-delete: marcar como inactiva
        existing.active = False
        self.repository.update(existing)
        return True
