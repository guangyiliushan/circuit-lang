from __future__ import annotations
from pathlib import Path
from typing import Any

from ..validators import validate_pcb, Severity


def export_kicad_netlist(pcb: Any, dst: str | Path) -> None:
    # Run validations first (warn mode; raise only if strict is explicitly desired elsewhere)
    report = validate_pcb(pcb, mode="warn")

    path = Path(dst)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Minimal placeholder content with validation messages
    xml = [
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>",
        "<export>",
        f"  <title>{pcb.name}</title>",
    ]

    # Emit validation warnings as comments for visibility in generated file
    for issue in report.issues:
        level = "ERROR" if issue.severity == Severity.ERROR else "WARN"
        msg = issue.message.replace("--", "-")  # avoid breaking XML comments
        xml.append(f"  <!-- {level}: {issue.code} - {msg} -->")

    xml += [
        "  <components>",
        "  </components>",
        "  <nets>",
    ]
    for name, net in pcb.nets.items():
        xml.append(f"    <net name=\"{name}\" count=\"{len(net.endpoints)}\" />")
    xml += [
        "  </nets>",
        "</export>",
    ]
    path.write_text("\n".join(xml), encoding="utf-8")