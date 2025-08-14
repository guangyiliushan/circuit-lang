# CircuitLang — Developer Guide

This guide is for developers who plan to contribute code, implement devices/exporters, or extend the rule system. It includes: architecture overview, module interfaces, extension points, testing and CI suggestions, and next steps.

## Table of Contents
- Project Structure (Suggested)
- Key Classes and Interfaces (Draft)
- Unit System and Numeric Handling
- Validation and Error Handling
- Extension: Add a New Component (Example)
- Extension: Add a New Exporter (Example)
- Testing Strategy
- Toolchain and CI
- Contribution Process and Coding Conventions
- Roadmap (Developer View)
- Next-step Suggestions

---

## Project Structure (Suggested)
```text
circuit-lang/
├─ circuit_lang/
│  ├─ __init__.py
│  ├─ core.py            # Main classes: Entity, Instance, Port, Param, Net, PCB
│  ├─ types.py           # Electrical types and units (Voltage, Current, Impedance, Units)
│  ├─ stackup.py         # Stackup, Layer, Material
│  ├─ rules.py           # Rule system: NetClass, DiffPair, ReturnPath, ViaRule
│  ├─ validators.py      # Electrical and protocol compatibility checks
│  ├─ exporters/
│  │  ├─ __init__.py
│  │  ├─ base.py         # ExporterInterface
│  │  ├─ netlist.py      # KiCad netlist exporter
│  │  ├─ kicad.py        # KiCad PCB fragments (rules/stackup)
│  │  └─ bom.py
│  ├─ stdlib/
│  │  ├─ passive.py      # Resistor/Capacitor definitions
│  │  ├─ mcus.py         # STM32 templates
│  │  └─ connectors.py   # USB-C, RPi40
│  └─ utils.py
├─ examples/
├─ tests/
├─ docs/
└─ pyproject.toml
```

## Key Classes and Interfaces (Draft)

### Entity — Reusable Component Template
Represents component templates such as resistors, MCUs, and connectors.
```python
class Entity:
    name: str
    params: dict[str, "Param"]
    ports: dict[str, "Port"]
    package_options: list["Footprint"]
    impl: "Implementation | None"  # behavioral / structural / software
```

### Port — Port with Electrical Type
```python
class Port:
    name: str
    etype: "ElectricalType"  # power/ground/digital/analog/diffpair/protocol
    pinned_to: "PinMap | None"  # footprint pin mapping
```

### PCB — Top-level Board Object
```python
class PCB:
    name: str
    stackup: "Stackup"
    instances: list["Instance"]
    nets: dict[str, "Net"]
    rules: "Rules"
    def add(self, entity: "Entity", alias: str | None = None, params: dict | None = None): ...
    def net(self, name: str, *endpoints): ...
    def export(self, target: str, path: str): ...
```

### ExporterInterface — Exporter Interface
```python
from abc import ABC, abstractmethod
from pathlib import Path

class ExporterInterface(ABC):
    name: str
    @abstractmethod
    def export(self, pcb: "PCB", dst: Path) -> None: ...
```

## Unit System and Numeric Handling
- Use SI units consistently, encapsulated as Value objects (e.g., 4.7e3*ohm or Value(4.7e3, "Ω")).
- Recommend using pint or a lightweight in-house unit module, supporting tolerance, formatting, and unit conversion.

## Validation and Error Handling
- Layered validation process:
  1) Semantic validation (existence/type)
  2) Electrical validation (voltage/current/impedance)
  3) PCB rules (clearance/diffpair/length matching, etc.)
- Strictness modes: strict (stop on error) / warn (record and continue) / relaxed (output report only). Can be specified by PCB or CLI parameters.

## Extension: Add a New Component (Example)
Add usb_c.py in stdlib/:
```python
from circuitlang.core import Entity, Port, Power, Ground, DiffPair

USB_C = Entity("usb_c_receptacle")
USB_C.add_port("vbus", Power(voltage=5.0, current=3.0))
USB_C.add_port("gnd", Ground())
USB_C.add_port("cc1", Port(etype="analog"))
USB_C.add_port("dp", DiffPair(name="usb2", z0=45, zdiff=90))
# ...
```
And write tests for it: tests/test_usb_c.py.

## Extension: Add a New Exporter (Example)
Create exporters/my_exporter.py, inherit ExporterInterface and implement export(pcb, dst).
Register it in exporters/__init__.py, or let PCB dynamically load plugins.
```python
class KiCadNetlistExporter(ExporterInterface):
    name = "kicad-netlist"
    def export(self, pcb, dst):
        # gather parts, nets, pins, footprints
        xml = generate_kicad_netlist(pcb)
        with open(dst, "w", encoding="utf-8") as f:
            f.write(xml)
```

## Testing Strategy
- Unit tests (pytest)
  - core: basic behaviors of Entity/Port/Net
  - validators: voltage mismatch, differential pair errors, etc.
  - exporters: compare generated netlist with golden files
- Integration tests: examples/env_board.py full export and verify importable into KiCad (manual or semi-automatic)
- Performance tests: randomly generate large PCB (~1000 components / ~3000 nets) and record export time

## Toolchain and CI (Suggested)
- Python 3.10+
- style: black, isort
- typing: mypy (optional)
- lint: ruff or flake8
- tests: pytest
- CI: GitHub Actions pipeline: lint → mypy → pytest → build wheel

## Contribution Process and Coding Conventions
- Fork → Branch (feature/xxx or fix/xxx) → PR → Review → Merge
- Write clear unit tests for new functionality
- PR description should include: problem / solution / impact / QA steps
- Commit messages recommended to follow Conventional Commits
- Build suggestion: pyproject.toml + Poetry or pip

## Roadmap (Developer View)
- v0.1 — DSL core + Netlist/BOM/KiCad export + basic stdlib
- v0.2 — stackup presets + impedance model + more stdlib (USB-C, RPi40)
- v0.3 — SPICE export support + mixed-signal impl binding
- v1.0 — exporter plugin ecosystem + Verilog generation for FPGA

## Next-step Suggestions
- Generate minimal skeleton for circuitlang Python package (core.py, stackup.py, exporters/netlist.py + tests)
- Complete three components in stdlib: STM32, USB-C, RPi40, along with tests
- Provide a working example of KiCad netlist exporter (importable in KiCad)