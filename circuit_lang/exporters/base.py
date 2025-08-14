from __future__ import annotations
from abc import ABC, abstractmethod
from pathlib import Path


class ExporterInterface(ABC):
    name: str

    @abstractmethod
    def export(self, pcb: "PCB", dst: Path) -> None:  # type: ignore[name-defined]
        ...