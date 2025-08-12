from expenshare.repository.report import ReportRepository
from expenshare.repository.impl.alchemy.model.report import Report


class AlchemyReportRepository(ReportRepository):
    def __init__(self, session):
        self.session = session

    def add(self, report: Report) -> None:
        self.session.add(report)
