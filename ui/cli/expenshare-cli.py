import datetime
import sys
import uuid

import click

from expenshare.model.entities import Movement, MovementOwner, Report
from expenshare.services.movement import MovementService
from expenshare.unit_of_work.factory import UnitOfWorkFactory


@click.group(help="Manage expenses")
def cli():
    pass


@click.command()
def add_report():
    movement_service = MovementService(UnitOfWorkFactory.create("alchemy"))

    report = read_report_from_console()

    print("Add movements to report:")

    must_add_movement = True
    while must_add_movement:
        owner = movement_service.get_owner(uuid.UUID(input("Add owner ID: ")))
        movement = read_movement_from_console()
        movement.owner = owner
        report.add_movement(movement)

        must_add_movement = input("Add another movement?(y/N): ") in ("y", "Y")

    movement_service.add_report(report)

    print(f"Movements:\n{movement_service.serialize_movements()}", end="")


@click.command()
def list_movements():
    movement_service = MovementService(UnitOfWorkFactory.create("alchemy"))
    print(f"Movements:\n{movement_service.serialize_movements()}", end="")


@click.command()
def list_movements_by_owner():
    unit_of_work = UnitOfWorkFactory.create("alchemy")
    movement_service = MovementService(unit_of_work)

    print(f"Movement owners:\n{movement_service.serialize_owners()}", end="")
    serialized_movements = movement_service.serialize_movements_by_owner(
        owner_id=uuid.UUID(input("Enter owner id: ")),
    )
    print(f"Owner's movements: {serialized_movements}")


@click.command()
@click.option("-v", "--verbose", "is_verbose", is_flag=True, help="Verbose mode")
def add_movement(is_verbose):
    movement_service = MovementService(UnitOfWorkFactory.create("alchemy"))

    movement_owner: MovementOwner = read_movement_owner_from_console()
    movement: Movement = read_movement_from_console()

    movement.owner = movement_owner
    movement_service.add_movement(movement)

    if is_verbose:
        print(f"Movements:\n{movement_service.serialize_movements()}", end="")


@click.command()
@click.option("-v", "--verbose", "is_verbose", is_flag=True, help="Verbose mode")
def add_movement_by_owner(is_verbose):
    movement_service = MovementService(UnitOfWorkFactory.create("alchemy"))

    print(f"Movement owners:\n{movement_service.serialize_owners()}", end="")
    owner_id = uuid.UUID(input("Enter owner id: "))
    movement: Movement = read_movement_from_console()

    movement_service.add_movement_by_owner(movement, owner_id=owner_id)

    if is_verbose:
        print(f"Movements:\n{movement_service.serialize_movements()}", end="")


@click.command()
@click.option("-v", "--verbose", "is_verbose", is_flag=True, help="Verbose mode")
def add_movement_owner(is_verbose):

    movement_service = MovementService(UnitOfWorkFactory.create("alchemy"))
    movement_owner: MovementOwner = read_movement_owner_from_console()
    movement_service.add_owner(movement_owner)

    if is_verbose:
        print(f"Movement owner:\n{movement_service.serialize_owners()}", end="")


@click.command()
@click.option("-v", "--verbose", "is_verbose", is_flag=True, help="Verbose mode")
def increase_movement_amount(is_verbose):
    movement_service = MovementService(UnitOfWorkFactory.create("alchemy"))

    print(f"Movements:\n{movement_service.serialize_movements()}", end="")

    movement_id = uuid.UUID(input("Movement id: "))
    increase = float(input("Amount increase: "))
    movement_service.increase_amount(movement_id, increase)

    if is_verbose:
        print(f"Movements:\n{movement_service.serialize_movements()}", end="")


def read_movement_from_console() -> Movement:
    print("Enter movement data:")

    return Movement(
        id=str(uuid.uuid4()),
        date=datetime.datetime.strptime(
            input("Date (dd/mm/yyyy): "), "%d/%m/%Y",
        ),
        description=input("Description: "),
        amount=float(input("Amount: ")),
        category=input("Category: "),
    )


def read_movement_owner_from_console() -> MovementOwner:
    print("Enter movement owner data:")

    return MovementOwner(
        id=str(uuid.uuid4()),
        name=input("Name: "),
    )


def read_report_from_console() -> Report:
    print("Enter report data:")

    return Report(
        id=str(uuid.uuid4()),
        date=datetime.datetime.strptime(
            input("Date (dd/mm/yyyy): "), "%d/%m/%Y",
        ),
    )


if __name__ == "__main__":
    cli.add_command(add_report)
    cli.add_command(add_movement)
    cli.add_command(add_movement_owner)
    cli.add_command(add_movement_by_owner)
    cli.add_command(increase_movement_amount)
    cli.add_command(list_movements)
    cli.add_command(list_movements_by_owner)

    sys.exit(cli())
