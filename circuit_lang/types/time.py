from __future__ import annotations
from dataclasses import dataclass
from .base import Unit, UnitType


@dataclass(frozen=True)
class Time(Unit):
    """时间单位类"""

    def __init__(self, value: float, unit: str = "s"):
        super().__init__(value, unit, UnitType.TIME)