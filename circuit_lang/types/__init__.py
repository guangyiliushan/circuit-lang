"""
Types package for CircuitLang - electrical units, conversions, and specifications.
"""

# Core type system
from .base import Unit, UnitType, ElectricalType
from .constants import Units
from .conversions import UNIT_CONVERSIONS

# Electrical units
from .electrical import (
    Voltage, Current, Resistance, Capacitance, Inductance, 
    Frequency, Power, Impedance
)

# Physical and digital units
from .physical import Length
from .digital import DataSize, DataRate, BitWidth
from .temperature import Temperature
from .time import Time

# System specifications
from .specs import ClockSpec, MemorySpec, ProcessorSpec

# Convenience functions
from .factories import (
    # Electrical
    volts, millivolts, amps, milliamps, ohms, kohms,
    farads, microfarads, nanofarads, picofarads,
    henries, millihenries, microhenries,
    hertz, kilohertz, megahertz, gigahertz,
    watts, milliwatts,
    # Physical
    millimeters, micrometers, mils, inches,
    # Digital
    bytes_, kilobytes, megabytes, gigabytes,
    bits_per_second, megabits_per_second, gigabits_per_second,
    bits, bytes_width,
    # Time
    milliseconds, microseconds, nanoseconds,
    # Temperature
    celsius, fahrenheit, kelvin,
)

__all__ = [
    # Core
    "Unit", "UnitType", "ElectricalType", "Units", "UNIT_CONVERSIONS",
    
    # Electrical units
    "Voltage", "Current", "Resistance", "Capacitance", "Inductance", 
    "Frequency", "Power", "Impedance",
    
    # Physical and digital units
    "Length", "DataSize", "DataRate", "BitWidth",
    "Temperature", "Time",
    
    # System specifications
    "ClockSpec", "MemorySpec", "ProcessorSpec",
    
    # Convenience functions - Electrical
    "volts", "millivolts", "amps", "milliamps", "ohms", "kohms",
    "farads", "microfarads", "nanofarads", "picofarads",
    "henries", "millihenries", "microhenries",
    "hertz", "kilohertz", "megahertz", "gigahertz",
    "watts", "milliwatts",
    
    # Convenience functions - Physical
    "millimeters", "micrometers", "mils", "inches",
    
    # Convenience functions - Digital
    "bytes_", "kilobytes", "megabytes", "gigabytes",
    "bits_per_second", "megabits_per_second", "gigabits_per_second",
    "bits", "bytes_width",

    # Convenience functions - Time
    "milliseconds", "microseconds", "nanoseconds",

    # Convenience functions - Temperature
    "celsius", "fahrenheit", "kelvin",
]