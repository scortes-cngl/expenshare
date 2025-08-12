from sqlalchemy import (
    DateTime,
    Float,
)
from sqlalchemy import Column, ForeignKey, String, Table
from sqlalchemy.orm import relationship

from expenshare.model.entities import Movement, MovementOwner
from expenshare.repository.impl.alchemy.model import mapper_registry


movement_table = Table(
    "movements",
    mapper_registry.metadata,
    Column("id", String, primary_key=True),
    Column("date", DateTime),
    Column("description", String),
    Column("amount", Float),
    Column("category", String),
    Column("owner_id", String, ForeignKey("movement_owners.id")),
)


mapper_registry.map_imperatively(
    Movement,
    movement_table,
    properties={
        "owner": relationship(MovementOwner, backref="movements"),
    },
)
