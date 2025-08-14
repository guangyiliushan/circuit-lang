from __future__ import annotations
from dataclasses import dataclass


@dataclass
class NetClass:
    name: str
    width_mm: float | None = None
    clearance_mm: float | None = None


@dataclass
class DiffPair:
    name: str
    z0_ohm: float | None = None
    zdiff_ohm: float | None = None


@dataclass
class ReturnPath:
    layer: str | None = None


@dataclass
class ViaRule:
    drill_mm: float | None = None
    diameter_mm: float | None = None