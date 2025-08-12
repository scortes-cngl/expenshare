from typing import Optional

from expenshare.unit_of_work.impl.alchemy import AlchemyUnitOfWork


class UnitOfWorkFactory:
    @staticmethod
    def create(type_name: Optional[str] = None):
        type_name = type_name or "alchemy"

        if type_name == "alchemy":
            return AlchemyUnitOfWork()

        raise ValueError(f"Unknown type '{type_name}'")
