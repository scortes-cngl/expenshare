from sqlalchemy import Column, String, Table

from expenshare.model.entities import MovementOwner
from expenshare.repository.impl.alchemy.model import mapper_registry

movement_owner_table = Table(
    "movement_owners",
    mapper_registry.metadata,
    Column("id", String, primary_key=True),
    Column("name", String),
)

mapper_registry.map_imperatively(MovementOwner, movement_owner_table)
