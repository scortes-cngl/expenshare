from abc import (
    ABC,
    abstractmethod,
)

from expenshare.model.entities import Report


class ReportRepository(ABC):
    @abstractmethod
    def add(self, report: Report) -> None:
        pass
