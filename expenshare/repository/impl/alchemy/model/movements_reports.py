from sqlalchemy import Table, Column, ForeignKey, String

from expenshare.repository.impl.alchemy.model import mapper_registry


movements_reports_table = Table(
    "movements_reports",
    mapper_registry.metadata,
    Column("movement_id", String, ForeignKey("movements.id")),
    Column("report_id", String, ForeignKey("reports.id")),
)
