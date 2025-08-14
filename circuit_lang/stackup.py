from __future__ import annotations
from dataclasses import dataclass, field
from typing import List


@dataclass
class Layer:
    name: str
    material: str | None = None
    thickness_mm: float | None = None


@dataclass
class Stackup:
    name: str
    layers: List[Layer] = field(default_factory=list)


@dataclass
class Material:
    name: str
    er: float | None = None  # relative permittivity