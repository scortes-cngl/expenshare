from typing import List
from uuid import UUID

from expenshare.repository.movement import MovementRepository
from expenshare.repository.impl.alchemy.model.movement import Movement, MovementOwner


class AlchemyMovementRepository(MovementRepository):
    def __init__(self, session):
        self.session = session

    def get(self, id: UUID) -> Movement:
        return self.session.query(Movement).filter_by(id=str(id)).first()

    def add(self, movement: Movement) -> None:
        self.session.add(movement)

    def list(self) -> List[Movement]:
        return self.session.query(Movement).all()

    def list_by_owner(self, owner: MovementOwner) -> List[Movement]:
        return self.session.query(Movement).filter(Movement.owner == owner)

