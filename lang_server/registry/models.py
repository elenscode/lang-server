from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True, slots=True)
class ModelDescriptor:
    id: str
    kind: Literal["agent", "workflow"]
    description: str
    owned_by: str = "lang-server"
