from typing import Optional

from sqlalchemy.orm import Session

from expenshare.repository.impl.alchemy.alchemy_engine import SessionFactory
from expenshare.repository.impl.alchemy.movement import AlchemyMovementRepository
from expenshare.repository.impl.alchemy.movement_owner import AlchemyMovementOwnerRepository
from expenshare.repository.impl.alchemy.report import AlchemyReportRepository
from expenshare.repository.movement import MovementRepository
from expenshare.repository.movement_owner import MovementOwnerRepository
from expenshare.repository.report import ReportRepository
from expenshare.unit_of_work.unit_of_work import UnitOfWork


class AlchemyUnitOfWork(UnitOfWork):
    def __init__(self):
        self._session: Optional[Session] = None
        self._movements: Optional[AlchemyMovementRepository] = None
        self._movement_owners: Optional[AlchemyMovementOwnerRepository] = None
        self._reports: Optional[AlchemyReportRepository] = None

    def __enter__(self):
        super().__enter__()
        self._session = SessionFactory()
        self._movements = AlchemyMovementRepository(self._session)
        self._movement_owners = AlchemyMovementOwnerRepository(self._session)
        self._reports = AlchemyReportRepository(self._session)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        super().__exit__(exc_type, exc_val, exc_tb), exc_tb
        self._session.close()

    def commit(self):
        self._session.commit()

    def rollback(self):
        self._session.rollback()

    @property
    def movements(self) -> Optional[MovementRepository]:
        return self._movements

    @property
    def movement_owners(self) -> Optional[MovementOwnerRepository]:
        return self._movement_owners

    @property
    def reports(self) -> Optional[ReportRepository]:
        return self._reports
