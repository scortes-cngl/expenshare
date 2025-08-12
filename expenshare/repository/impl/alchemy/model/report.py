from sqlalchemy import (
    DateTime,
    Float,
)
from sqlalchemy import Column, String, Table
from sqlalchemy.orm import relationship

from expenshare.model.entities import Report, Movement
from expenshare.repository.impl.alchemy.model import mapper_registry
from .movements_reports import movements_reports_table


table = Table(
    "reports",
    mapper_registry.metadata,
    Column("id", String, primary_key=True),
    Column("date", DateTime),
    Column("amount", Float),
)


mapper_registry.map_imperatively(
    Report,
    table,
    properties={
        #"movements": relationship(MovementOwner, backref="movements"),
        "movements": relationship(Movement, secondary=movements_reports_table),
    },
)
