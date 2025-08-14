from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Dict


class ElectricalType:
    POWER = "power"
    GROUND = "ground"
    DIGITAL = "digital"
    ANALOG = "analog"
    DIFFPAIR = "diffpair"
    PROTOCOL = "protocol"


class UnitType(Enum):
    """单位类型枚举"""
    VOLTAGE = "voltage"
    CURRENT = "current"
    RESISTANCE = "resistance"
    CAPACITANCE = "capacitance"
    INDUCTANCE = "inductance"
    FREQUENCY = "frequency"
    TIME = "time"
    POWER = "power"
    TEMPERATURE = "temperature"
    LENGTH = "length"
    DATA_SIZE = "data_size"
    DATA_RATE = "data_rate"
    BITWIDTH = "bitwidth"


@dataclass(frozen=True)
class Unit:
    """基础单位类，支持单位转换"""
    value: float
    unit: str
    unit_type: UnitType

    def __post_init__(self):
        if self.value < 0 and self.unit_type in [
            UnitType.RESISTANCE,
            UnitType.CAPACITANCE,
            UnitType.INDUCTANCE,
            UnitType.LENGTH,
            UnitType.DATA_SIZE,
            UnitType.BITWIDTH,
        ]:
            raise ValueError(f"{self.unit_type.value} cannot be negative")

    def to(self, target_unit: str) -> "Unit":
        """转换到目标单位"""
        if self.unit == target_unit:
            return self

        conversion_factor = self._get_conversion_factor(self.unit, target_unit)
        new_value = self.value * conversion_factor
        return Unit(new_value, target_unit, self.unit_type)

    def _get_conversion_factor(self, from_unit: str, to_unit: str) -> float:
        """获取单位转换因子"""
        from .conversions import UNIT_CONVERSIONS
        conversions = UNIT_CONVERSIONS.get(self.unit_type, {})

        if from_unit not in conversions or to_unit not in conversions:
            raise ValueError(f"Unsupported unit conversion: {from_unit} to {to_unit}")

        # 先转换到基础单位，再转换到目标单位
        from_factor = conversions[from_unit]
        to_factor = conversions[to_unit]
        return from_factor / to_factor

    def __str__(self) -> str:
        return f"{self.value} {self.unit}"

    def __add__(self, other: "Unit") -> "Unit":
        if self.unit_type != other.unit_type:
            raise ValueError(f"Cannot add {self.unit_type} and {other.unit_type}")
        other_converted = other.to(self.unit)
        return Unit(self.value + other_converted.value, self.unit, self.unit_type)

    def __mul__(self, scalar: float) -> "Unit":
        return Unit(self.value * scalar, self.unit, self.unit_type)

    def __rmul__(self, scalar: float) -> "Unit":
        return self.__mul__(scalar)