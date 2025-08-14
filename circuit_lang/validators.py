from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, List, Optional

from .types import Unit, UnitType, Voltage


class Severity(Enum):
    ERROR = "error"
    WARN = "warn"


@dataclass
class ValidationIssue:
    code: str
    message: str
    severity: Severity
    net: Optional[str] = None


@dataclass
class ValidationReport:
    issues: List[ValidationIssue] = field(default_factory=list)

    def add(self, issue: ValidationIssue) -> None:
        self.issues.append(issue)

    def has_errors(self) -> bool:
        return any(i.severity == Severity.ERROR for i in self.issues)

    def __bool__(self) -> bool:  # True if has any issue
        return bool(self.issues)


def _as_voltage_v(v: Unit | float | None) -> Optional[float]:
    if v is None:
        return None
    if isinstance(v, Voltage):
        return v.to("V").value
    if isinstance(v, Unit) and v.unit_type == UnitType.VOLTAGE:
        return v.to("V").value
    if isinstance(v, (int, float)):
        return float(v)
    return None


def validate_pcb(pcb: Any, mode: str = "warn") -> ValidationReport:
    """
    Perform basic electrical validations:
    - Unconnected nets (0 or 1 endpoint) -> WARN
    - Voltage mismatch on a net (if endpoints carry 'voltage' attribute) -> ERROR
    - Mixed power domains (e.g., 3.3V with 5V) beyond tolerance -> ERROR

    Mode: 'warn' (default) or 'strict' => raise on errors.
    """
    report = ValidationReport()

    # 1) Net connectivity
    for net_name, net in pcb.nets.items():
        if not getattr(net, "endpoints", None) or len(net.endpoints) < 2:
            report.add(
                ValidationIssue(
                    code="NET_UNCONNECTED",
                    message=f"Net '{net_name}' has fewer than 2 endpoints.",
                    severity=Severity.WARN,
                    net=net_name,
                )
            )

    # 2) Voltage compatibility per net
    VOLT_TOL_ABS = 0.2  # 200 mV absolute tolerance
    VOLT_TOL_REL = 0.1  # 10% relative tolerance

    for net_name, net in pcb.nets.items():
        voltages_v: List[float] = []
        for ep in getattr(net, "endpoints", []) or []:
            # Heuristic: endpoint can be a Port-like object with attribute 'voltage'
            v_attr = getattr(ep, "voltage", None)
            v = _as_voltage_v(v_attr)
            if v is not None:
                voltages_v.append(v)
        if len(voltages_v) >= 2:
            vmin, vmax = min(voltages_v), max(voltages_v)
            # Relative tolerance based on larger magnitude
            tol = max(VOLT_TOL_ABS, VOLT_TOL_REL * max(abs(vmin), abs(vmax)))
            if abs(vmax - vmin) > tol:
                report.add(
                    ValidationIssue(
                        code="VOLTAGE_MISMATCH",
                        message=(
                            f"Net '{net_name}' voltage mismatch: min={vmin:.3f}V, max={vmax:.3f}V, "
                            f"tolerance={tol:.3f}V"
                        ),
                        severity=Severity.ERROR,
                        net=net_name,
                    )
                )

    if mode == "strict" and report.has_errors():
        errors = "; ".join(f"[{i.code}] {i.message}" for i in report.issues if i.severity == Severity.ERROR)
        raise ValueError(f"Validation failed: {errors}")

    return report