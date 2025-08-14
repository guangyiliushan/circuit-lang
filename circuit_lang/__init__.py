"""
CircuitLang - An embeddable DSL for describing circuits, components, and PCB

A domain-specific language for hardware and PCB design, implemented as a Python library.
"""

from .core import Entity, Instance, Port, Param, Net, PCB
from .types import ElectricalType, Voltage, Current, Impedance, Units
from .stackup import Stackup, Layer, Material
from .rules import NetClass, DiffPair, ReturnPath, ViaRule

__version__ = "0.1.0"
__author__ = "CircuitLang Contributors"

__all__ = [
    "Entity",
    "Instance", 
    "Port",
    "Param",
    "Net",
    "PCB",
    "ElectricalType",
    "Voltage",
    "Current", 
    "Impedance",
    "Units",
    "Stackup",
    "Layer",
    "Material",
    "NetClass",
    "DiffPair",
    "ReturnPath", 
    "ViaRule",
]