from __future__ import annotations
from dataclasses import dataclass
from .base import Unit, UnitType


@dataclass(frozen=True)
class DataSize(Unit):
    """数据量单位类"""
    def __init__(self, value: float, unit: str = "byte"):
        super().__init__(value, unit, UnitType.DATA_SIZE)


@dataclass(frozen=True)
class DataRate(Unit):
    """数据传输速率单位类"""
    def __init__(self, value: float, unit: str = "bps"):
        super().__init__(value, unit, UnitType.DATA_RATE)


@dataclass(frozen=True)
class BitWidth(Unit):
    """位宽单位类"""
    def __init__(self, value: float, unit: str = "bit"):
        super().__init__(value, unit, UnitType.BITWIDTH)