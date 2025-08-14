from __future__ import annotations
from dataclasses import dataclass
from .base import Unit, UnitType


@dataclass(frozen=True)
class Length(Unit):
    """长度单位类"""
    def __init__(self, value: float, unit: str = "mm"):
        super().__init__(value, unit, UnitType.LENGTH)