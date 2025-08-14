# CircuitLang — Implementation Goals (v0.1 → v1)

Target Audience: Hardware engineers, open-source hardware developers, makers, and EDA tool contributors.
Primary Output (MVP): Netlist + BOM + PCB constraints/stackup → Export to KiCad/Altium.
Subsequent parallel expansion: Verilog (digital) & SPICE (analog) export, auto-routing hints, and co-simulation.

## Core Design Goals (Short-term)

- Embeddable Python DSL (preferred host)
- Intuitive API: Entity, Port, PCB, Net, Stackup, Rules, Exporter
- Minimal example should describe an MCU + sensor + I2C pull-up and export netlist/BOM in 10-20 lines of code.

### Strong Electrical Domain Type System (Runtime and static combined as much as possible)
- Port types: power, ground, digital(level, voltage), analog(range), diffpair(spec), protocol(name, role).
- Connection checking: Voltage/domain mismatches generate errors or warnings (configurable as strict/warn).

### PCB Stackup & Routing Rules
- Preset 2-layer and 4-layer configurations (user customizable).
- Differential pair/impedance rules, length matching, via specifications, return path constraints.
- Decoupling placement suggestions (semantic annotation to components).

### Exporters
- Netlist (KiCad) — Required fields: component reference, value, footprint, pins mapping, nets.
- BOM — component, ref designators, quantity, footprint, value, supplier part (optional).
- KiCad/Altium rules — Fragments for DRC/constraint (trace width/clearance/diffpair/impedance targets).

### Standard Library (MVP Subset)
- Passive components (R/C/L, package tables)
- MCU templates (STM32x family — minimal: power, gnd, i2c, uart, gpio, package pinmap)
- USB-C (receptacle minimal: VBUS, GND, CC, DP/DM diffpair)
- RPi 40-pin header
- Typical sensors (BME280) and pull-up examples

## Quantifiable Acceptance Criteria (MVP)
- Define an "MCU + I2C sensor + USB power" board in < 30 lines of Python and output KiCad netlist + BOM.
- Type/electrical checking can detect 3 common error categories (voltage mismatch, unpaired differential pairs, unconfigured pull-ups/termination).
- Support 2-layer/4-layer stackup presets and output stackup.json (or equivalent) for manufacturer reference.
- Provide at least 5 standard library entities (resistor, capacitor, STM32, USB-C receptacle, RPi40 header).

## Medium-term Goals (v0.2 → v0.5)
- Add exporter to Altium/IPC-2581 fragments.
- More complete stdlib (simplified USB PD, minimal HDMI, MIPI DSI interface templates).
- SPICE subcircuit export capability (analog impl mapping).
- Basic static type checking (optional mypy plugin or static analyzer integration).

## Long-term Goals (v1+)
- Support entity.impl.digital_rtl → generate Verilog + XDC/QSF (FPGA target).
- AMS co-simulation (mixed SPICE + RTL) third-party simulator interface attachment.
- Auto-routing suggestions/layout guidance (rule merging and hints).
- Java/Kotlin version or porting layer (for stronger compile-time type checking).

## Non-functional Requirements
- Extensibility: Exporter plugin mechanism, users can implement ExporterInterface and register via board.exporter.register().
- Testability: Each exporter and type checker should have unit and integration tests.
- Documentation: Auto-generated API documentation + usage examples.
- Performance: Export time for large boards (hundreds of components, thousands of nets) should be acceptable (initial target: < 5s to generate KiCad netlist).