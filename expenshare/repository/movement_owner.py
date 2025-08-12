from abc import (
    ABC,
    abstractmethod,
)
from typing import List
from uuid import UUID

from expenshare.model.entities import MovementOwner


class MovementOwnerRepository(ABC):
    @abstractmethod
    def get(self, id: UUID) -> MovementOwner:
        pass

    @abstractmethod
    def add(self, movement: MovementOwner) -> None:
        pass

    @abstractmethod
    def list(self) -> List[MovementOwner]:
        pass

