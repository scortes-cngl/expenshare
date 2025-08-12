from abc import (
    ABC,
    abstractmethod,
)
from typing import List
from uuid import UUID

from expenshare.model.entities import Movement, MovementOwner


class MovementRepository(ABC):
    @abstractmethod
    def get(self, id: UUID) -> Movement:
        pass

    @abstractmethod
    def add(self, movement: Movement) -> None:
        pass

    @abstractmethod
    def list(self) -> List[Movement]:
        pass

    @abstractmethod
    def list_by_owner(self, owner: MovementOwner) -> List[Movement]:
        pass
