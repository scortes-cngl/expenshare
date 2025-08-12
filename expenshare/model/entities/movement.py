import datetime
from dataclasses import dataclass
import json

from .movement_owner import MovementOwner


@dataclass
class Movement:
    id: str
    date: datetime.datetime
    amount: float
    description: str = None
    category: str = None
    owner: MovementOwner = None

    def json(self, indent=4):
        return json.dumps(
            dict(
                id=self.id,
                date=str(self.date),
                description=self.description,
                amount=self.amount,
                category=self.category,
                owner=f"{self.owner.name} ({self.owner.id})" if self.owner else None,
            ),
            indent=indent
        )
