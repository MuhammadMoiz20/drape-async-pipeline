from dataclasses import dataclass, field
from typing import Any
import uuid


@dataclass
class Task:
    payload: Any
    id: str = field(default_factory=lambda: uuid.uuid4().hex)
    attempts: int = 0
