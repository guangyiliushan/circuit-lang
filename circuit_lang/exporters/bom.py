from __future__ import annotations
from pathlib import Path
from typing import Any


def export_bom(pcb: Any, dst: str | Path) -> None:
    path = Path(dst)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Placeholder CSV with headers only
    content = ["ref,value,footprint,qty,supplier_part"]
    path.write_text("\n".join(content), encoding="utf-8")