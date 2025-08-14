from __future__ import annotations
from dataclasses import dataclass


class ElectricalType:
    POWER = "power"
    GROUND = "ground"
    DIGITAL = "digital"
    ANALOG = "analog"
    DIFFPAIR = "diffpair"
    PROTOCOL = "protocol"


@dataclass(frozen=True)
class Voltage:
    value: float  # volts


@dataclass(frozen=True)
class Current:
    value: float  # amps


@dataclass(frozen=True)
class Impedance:
    value: float  # ohms


class Units:
    V = "V"
    A = "A"
    OHM = "Ω"