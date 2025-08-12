from dataclasses import dataclass, field
import datetime
from typing import List

from .movement import Movement


@dataclass
class Report:
    id: str
    date: datetime.datetime
    movements: List[Movement] = field(default_factory=list)
    amount: float = 0

    def add_movement(self, movement: Movement) -> None:
        self.movements.append(movement)
        self.amount += movement.amount
