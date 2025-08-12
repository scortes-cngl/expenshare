from uuid import UUID

from expenshare.model.entities import Movement, MovementOwner, Report
from expenshare.unit_of_work.unit_of_work import UnitOfWork


class MovementService:
    def __init__(self, unit_of_work: UnitOfWork):
        self.unit_of_work = unit_of_work

    def get_owner(self, id: UUID):
        with self.unit_of_work as uow:
            return uow.movement_owners.get(id)

    def increase_amount(self, id: UUID, increase: float):
        with self.unit_of_work as uow:
            movement: Movement = uow.movements.get(id)
            movement.amount += increase
            uow.commit()

    def add_report(self, report: Report) -> None:
        with self.unit_of_work as uow:
            uow.reports.add(report)
            uow.commit()

    def add_movement(self, movement: Movement):
        with self.unit_of_work as uow:
            uow.movements.add(movement)
            uow.commit()

    def add_movement_by_owner(self, movement: Movement, owner_id: UUID):
        with self.unit_of_work as uow:
            owner = uow.movement_owners.get(owner_id)
            movement.owner = owner
            uow.movements.add(movement)
            uow.commit()

    def add_owner(self, movement_owner: MovementOwner):
        with self.unit_of_work as uow:
            uow.movement_owners.add(movement_owner)
            uow.commit()

    def list_movements(self):
        with self.unit_of_work as uow:
            return uow.movements.list()

    def list_movements_by_owner(self, owner_id: UUID):
        with self.unit_of_work as uow:
            owner = uow.movement_owners.get(owner_id)
            return uow.movements.list_by_owner(owner)

    def list_owners(self):
        with self.unit_of_work as uow:
            return uow.movement_owners.list()

    def serialize_movements(self) -> str:
        with self.unit_of_work as uow:
            output = ""
            for movement in uow.movements.list():
                output += movement.json(indent=4)
                output += "\n"
            return output

    def serialize_movements_by_owner(self, owner_id: UUID) -> str:
        with self.unit_of_work as uow:
            output = ""
            for movement in uow.movement_owners.get(owner_id).movements:
                output += movement.json(indent=4)
                output += "\n"
            return output

    def serialize_owners(self) -> str:
        with self.unit_of_work as uow:
            output = ""
            for movement in uow.movement_owners.list():
                output += movement.json(indent=4)
                output += "\n"
            return output
