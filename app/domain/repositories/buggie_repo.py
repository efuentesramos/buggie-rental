
from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.entities.buggie import Buggie


class BuggieRepository(ABC):

    @abstractmethod
    def get_all(self) -> List[Buggie]:
        pass

    @abstractmethod
    def get_by_id(self, buggie_id: int) -> Optional[Buggie]:
        pass

    @abstractmethod
    def create(self, buggie: Buggie) -> Buggie:
        pass

    @abstractmethod
    def update(self, buggie: Buggie) -> Buggie:
        """
        Actualiza una buggie existente. Se espera que el Buggie tenga `id`.
        """
        pass

    @abstractmethod
    def delete(self, buggie_id: int) -> None:
        """
        Elimina o marca como inactiva una buggie
        (dependiendo de implementación).
        """
        pass
