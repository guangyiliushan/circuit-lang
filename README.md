# CircuitLang — An embeddable DSL (Python library) for describing circuits, components, and PCB

![中文文档](docs/README.zh-CN.md)


Status: Proof-of-Concept → Iterating (Python-first, export → KiCad/Netlist/BOM/PCB rules)

CircuitLang is a domain-specific language (DSL) for hardware and PCB design, initially implemented as a Python library. It aims to describe systems in a clear, composable, and verifiable way:

- Components (R/C/L, TVS, LDO…)
- Chips/Modules (MCU, FPGA, DSP, SoC)
- Interfaces (Raspberry Pi 40-pin, USB-C, HDMI, I2C, SPI, UART)
- Integrated devices (dev boards, touch modules, displays, keyboards)
- PCB stackup / routing rules / differential pairs / decoupling guidance

Goal: Use a single semantic description from schematic-level design to exportable Netlist/BOM/PCB constraints, while leaving room for future extensions (Verilog/SPICE/AMS).

Read this in Chinese: docs/README.zh-CN.md

## Key Features (v0.1 vision / MVP)

- Python-embedded DSL: Get started quickly and integrate with existing toolchains.
- Strong electrical-domain model: port types with automatic compatibility checks (power/ground/digital/analog/diffpair/protocol).
- Entity abstraction: reusable, parameterized definitions for parts/chips/boards.
- Net and Instance model: naturally express connections and topology.
- Stackup and Rules: line width, differential impedance, length matching, return-layer constraints, etc.
- Exporters: generate Netlist, BOM, KiCad fragments (rules/stackup), DRC/constraint files.
- Standard library (draft): passives, popular MCU templates, USB-C/HDMI/RPi40 modules, common power modules, sensors, etc.

## Quick Start (illustrative)

Below is a minimal example of the intended experience (to be implemented):
```python
from circuit_lang import PCB, stdlib

pcb = PCB("env_board")
# Add MCU, sensor and pull-ups (API subject to change)
# pcb.add(stdlib.STM32F103, alias="mcu")
# pcb.add(stdlib.BME280, alias="sensor")
# pcb.net("I2C_SCL", pcb.mcu.SCL, pcb.sensor.SCL, stdlib.R(4.7e3).to("3V3"))
# pcb.export("kicad-netlist", path="build/env_board.xml")
```

## Design Rationale

Why Python first?
- Clean syntax suitable for DSLs
- Rapid iteration
- Rich ecosystem with EDA/simulation/export libraries for easy integration

The early goal is to validate the DSL semantics and export pipeline (netlist/BOM/KiCad) quickly by delivering an easy-to-use Python library.
Future options include porting to Java/Kotlin (static typing, compile-time checks) or a high-performance C++ backend.

## Outputs (MVP)

- Netlist (readable by KiCad/Altium)
- BOM (CSV)
- PCB constraints/DRC fragments (e.g., KiCad DRU / .kicad_pcb snippets)
- Stackup JSON / IPC-2581 fragments (for manufacturing/impedance control)

## Future Extensions

- SPICE subcircuit export and AMS co-simulation
- Verilog (digital_rtl) generation for FPGA flows
- Deeper auto-routing/layout guidance and constraint merging tools

## Roadmap & Participation

- Roadmap and acceptance criteria: see docs/en/GOALS.md (Chinese version in docs/zh-CN/GOALS,zh-CN.md)
- Developer guide (extension points, tests, CI): see docs/en/GUIDE.md (Chinese version in docs/zh-CN/GUIDE.zh-CN.md)
- Contributions welcome via PR/Issues. Please include background, solution, impact, and QA steps in PRs.

## Contributing

See CONTRIBUTING.md for a concise guide on development setup, coding style, and the PR process.