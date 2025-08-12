from abc import (
    ABC,
    abstractmethod,
)
from typing import Optional

from expenshare.repository.movement import MovementRepository
from expenshare.repository.movement_owner import MovementOwnerRepository
from expenshare.repository.report import ReportRepository


class UnitOfWork(ABC):
    @property
    @abstractmethod
    def movements(self) -> Optional[MovementRepository]:
        pass

    @property
    @abstractmethod
    def movement_owners(self) -> Optional[MovementOwnerRepository]:
        pass

    @property
    @abstractmethod
    def reports(self) -> Optional[ReportRepository]:
        pass

    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def rollback(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.rollback()
