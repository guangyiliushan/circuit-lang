from __future__ import annotations
from dataclasses import dataclass
from .base import Unit, UnitType


@dataclass(frozen=True)
class Voltage(Unit):
    """电压单位类"""
    def __init__(self, value: float, unit: str = "V"):
        super().__init__(value, unit, UnitType.VOLTAGE)


@dataclass(frozen=True)
class Current(Unit):
    """电流单位类"""
    def __init__(self, value: float, unit: str = "A"):
        super().__init__(value, unit, UnitType.CURRENT)


@dataclass(frozen=True)
class Resistance(Unit):
    """电阻单位类"""
    def __init__(self, value: float, unit: str = "Ω"):
        super().__init__(value, unit, UnitType.RESISTANCE)


@dataclass(frozen=True)
class Capacitance(Unit):
    """电容单位类"""
    def __init__(self, value: float, unit: str = "F"):
        super().__init__(value, unit, UnitType.CAPACITANCE)


@dataclass(frozen=True)
class Inductance(Unit):
    """电感单位类"""
    def __init__(self, value: float, unit: str = "H"):
        super().__init__(value, unit, UnitType.INDUCTANCE)


@dataclass(frozen=True)
class Frequency(Unit):
    """频率单位类"""
    def __init__(self, value: float, unit: str = "Hz"):
        super().__init__(value, unit, UnitType.FREQUENCY)


@dataclass(frozen=True)
class Power(Unit):
    """功率单位类"""
    def __init__(self, value: float, unit: str = "W"):
        super().__init__(value, unit, UnitType.POWER)


# 兼容旧接口的类型别名
Impedance = Resistance