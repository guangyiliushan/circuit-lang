from __future__ import annotations
from .electrical import (
    Voltage, Current, Resistance, Capacitance, Inductance, Frequency, Power
)
from .physical import Length
from .digital import DataSize, DataRate, BitWidth
from .time import Time
from .temperature import Temperature

# 便捷构造函数 - 电气相关
def volts(value: float) -> Voltage:
    return Voltage(value, "V")

def millivolts(value: float) -> Voltage:
    return Voltage(value, "mV")

def amps(value: float) -> Current:
    return Current(value, "A")

def milliamps(value: float) -> Current:
    return Current(value, "mA")

def ohms(value: float) -> Resistance:
    return Resistance(value, "Ω")

def kohms(value: float) -> Resistance:
    return Resistance(value, "kΩ")

def farads(value: float) -> Capacitance:
    return Capacitance(value, "F")

def microfarads(value: float) -> Capacitance:
    return Capacitance(value, "uF")

def nanofarads(value: float) -> Capacitance:
    return Capacitance(value, "nF")

def picofarads(value: float) -> Capacitance:
    return Capacitance(value, "pF")

def henries(value: float) -> Inductance:
    return Inductance(value, "H")

def millihenries(value: float) -> Inductance:
    return Inductance(value, "mH")

def microhenries(value: float) -> Inductance:
    return Inductance(value, "uH")

def hertz(value: float) -> Frequency:
    return Frequency(value, "Hz")

def kilohertz(value: float) -> Frequency:
    return Frequency(value, "kHz")

def megahertz(value: float) -> Frequency:
    return Frequency(value, "MHz")

def gigahertz(value: float) -> Frequency:
    return Frequency(value, "GHz")

def watts(value: float) -> Power:
    return Power(value, "W")

def milliwatts(value: float) -> Power:
    return Power(value, "mW")

# 便捷构造函数 - 长度相关
def millimeters(value: float) -> Length:
    return Length(value, "mm")

def micrometers(value: float) -> Length:
    return Length(value, "um")

def mils(value: float) -> Length:
    return Length(value, "mil")

def inches(value: float) -> Length:
    return Length(value, "inch")

# 便捷构造函数 - 数据相关
def bytes_(value: float) -> DataSize:
    return DataSize(value, "byte")

def kilobytes(value: float) -> DataSize:
    return DataSize(value, "KB")

def megabytes(value: float) -> DataSize:
    return DataSize(value, "MB")

def gigabytes(value: float) -> DataSize:
    return DataSize(value, "GB")

def bits_per_second(value: float) -> DataRate:
    return DataRate(value, "bps")

def megabits_per_second(value: float) -> DataRate:
    return DataRate(value, "Mbps")

def gigabits_per_second(value: float) -> DataRate:
    return DataRate(value, "Gbps")

def bits(value: float) -> BitWidth:
    return BitWidth(value, "bit")

def bytes_width(value: float) -> BitWidth:
    return BitWidth(value, "byte")

# 便捷构造函数 - 时间相关
def milliseconds(value: float) -> Time:
    return Time(value, "ms")

def microseconds(value: float) -> Time:
    return Time(value, "us")

def nanoseconds(value: float) -> Time:
    return Time(value, "ns")

# 便捷构造函数 - 温度相关
def celsius(value: float) -> Temperature:
    return Temperature(value, "C")

def fahrenheit(value: float) -> Temperature:
    return Temperature(value, "F")

def kelvin(value: float) -> Temperature:
    return Temperature(value, "K")