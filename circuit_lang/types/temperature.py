from __future__ import annotations
from dataclasses import dataclass
from .base import Unit, UnitType


@dataclass(frozen=True)
class Temperature(Unit):
    """温度单位类，支持 C/K/F 之间的偏移换算"""

    def __init__(self, value: float, unit: str = "C"):
        super().__init__(value, unit, UnitType.TEMPERATURE)

    def to(self, target_unit: str) -> "Temperature":
        if self.unit == target_unit:
            return self
        # 转换到摄氏度为中间单位
        celsius = self._to_celsius(self.value, self.unit)
        # 再从摄氏度转换到目标单位
        target_value = self._from_celsius(celsius, target_unit)
        return Temperature(target_value, target_unit)

    @staticmethod
    def _to_celsius(value: float, unit: str) -> float:
        u = unit.upper()
        if u == "C":
            return value
        if u == "K":
            return value - 273.15
        if u == "F":
            return (value - 32.0) * 5.0 / 9.0
        raise ValueError(f"Unsupported temperature unit: {unit}")

    @staticmethod
    def _from_celsius(value_c: float, unit: str) -> float:
        u = unit.upper()
        if u == "C":
            return value_c
        if u == "K":
            return value_c + 273.15
        if u == "F":
            return value_c * 9.0 / 5.0 + 32.0
        raise ValueError(f"Unsupported temperature unit: {unit}")