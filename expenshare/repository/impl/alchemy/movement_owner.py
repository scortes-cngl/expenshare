from typing import List
from uuid import UUID

from expenshare.repository.movement_owner import MovementOwnerRepository
from expenshare.repository.impl.alchemy.model.movement import MovementOwner


class AlchemyMovementOwnerRepository(MovementOwnerRepository):
    def __init__(self, session):
        self.session = session

    def get(self, id: UUID) -> MovementOwner:
        return self.session.query(MovementOwner).filter_by(id=str(id)).first()

    def add(self, movement_owner: MovementOwner) -> None:
        self.session.add(movement_owner)

    def list(self) -> List[MovementOwner]:
        return self.session.query(MovementOwner).all()
