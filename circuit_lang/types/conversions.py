from __future__ import annotations
from typing import Dict
from .base import UnitType

# 单位转换表 - 所有值相对于基础单位的转换因子
UNIT_CONVERSIONS: Dict[UnitType, Dict[str, float]] = {
    UnitType.VOLTAGE: {
        "V": 1.0,
        "mV": 1e-3,
        "uV": 1e-6,
        "kV": 1e3,
    },
    UnitType.CURRENT: {
        "A": 1.0,
        "mA": 1e-3,
        "uA": 1e-6,
        "nA": 1e-9,
        "pA": 1e-12,
    },
    UnitType.RESISTANCE: {
        "Ω": 1.0,
        "ohm": 1.0,
        "mΩ": 1e-3,
        "kΩ": 1e3,
        "MΩ": 1e6,
        "GΩ": 1e9,
    },
    UnitType.CAPACITANCE: {
        "F": 1.0,
        "mF": 1e-3,
        "uF": 1e-6,
        "nF": 1e-9,
        "pF": 1e-12,
    },
    UnitType.INDUCTANCE: {
        "H": 1.0,
        "mH": 1e-3,
        "uH": 1e-6,
        "nH": 1e-9,
    },
    UnitType.FREQUENCY: {
        "Hz": 1.0,
        "kHz": 1e3,
        "MHz": 1e6,
        "GHz": 1e9,
        "THz": 1e12,
    },
    UnitType.TIME: {
        "s": 1.0,
        "ms": 1e-3,
        "us": 1e-6,
        "ns": 1e-9,
        "ps": 1e-12,
        "fs": 1e-15,
    },
    UnitType.POWER: {
        "W": 1.0,
        "mW": 1e-3,
        "uW": 1e-6,
        "kW": 1e3,
        "MW": 1e6,
    },
    UnitType.TEMPERATURE: {
        "C": 1.0,  # 摄氏度作为基础单位
        "K": 1.0,  # 开尔文，需要特殊处理偏移量
        "F": 5.0/9.0,  # 华氏度，需要特殊处理偏移量
    },
    UnitType.LENGTH: {
        "m": 1.0,
        "cm": 1e-2,
        "mm": 1e-3,
        "um": 1e-6,
        "nm": 1e-9,
        "mil": 2.54e-5,  # 1 mil = 0.0254 mm
        "inch": 2.54e-2,  # 1 inch = 25.4 mm
        "ft": 0.3048,     # 1 foot = 0.3048 m
    },
    UnitType.DATA_SIZE: {
        "byte": 1.0,
        "B": 1.0,
        "KB": 1024.0,
        "MB": 1024.0**2,
        "GB": 1024.0**3,
        "TB": 1024.0**4,
        "bit": 1.0/8.0,
        "Kbit": 1024.0/8.0,
        "Mbit": (1024.0**2)/8.0,
        "Gbit": (1024.0**3)/8.0,
    },
    UnitType.DATA_RATE: {
        "bps": 1.0,       # bits per second
        "Kbps": 1e3,
        "Mbps": 1e6,
        "Gbps": 1e9,
        "Tbps": 1e12,
        "Bps": 8.0,       # bytes per second
        "KBps": 8.0 * 1e3,
        "MBps": 8.0 * 1e6,
        "GBps": 8.0 * 1e9,
    },
    UnitType.BITWIDTH: {
        "bit": 1.0,
        "byte": 8.0,
        "word": 16.0,     # 16-bit word (typical)
        "dword": 32.0,    # 32-bit double word
        "qword": 64.0,    # 64-bit quad word
    }
}