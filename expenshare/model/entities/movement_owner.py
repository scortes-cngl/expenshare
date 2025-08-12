from dataclasses import dataclass, field
import json
from typing import List


@dataclass
class MovementOwner:
    id: str
    name: str
    movements: List["Movement"] = field(default_factory=list)

    def json(self, indent=4):
        return json.dumps(
            dict(
                id=self.id,
                name=self.name,
            ),
            indent=indent
        )
