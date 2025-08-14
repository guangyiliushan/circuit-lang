# CircuitLang — 开发者指南

本指南面向准备贡献代码、实现器件/导出器或扩展规则系统的开发者。内容包含：架构概览、模块接口、扩展点、测试与 CI 建议与下一步路线。

## 目录
- 项目结构（建议）
- 关键类与接口（草案）
- 单位系统与数值处理
- 校验与错误处理
- 扩展：添加新组件（示例）
- 扩展：添加新导出器（示例）
- 测试策略
- 开发工具链与 CI
- 贡献流程与代码规范
- Roadmap（开发者视角）
- 下一步建议

---

## 项目结构（建议）
```text
circuit-lang/
├─ circuit_lang/
│  ├─ __init__.py
│  ├─ core.py            # 主类：Entity, Instance, Port, Param, Net, PCB
│  ├─ types.py           # 电气类型与单位（Voltage, Current, Impedance, Units）
│  ├─ stackup.py         # Stackup, Layer, Material
│  ├─ rules.py           # Rule system: NetClass, DiffPair, ReturnPath, ViaRule
│  ├─ validators.py      # 电气与协议匹配检查
│  ├─ exporters/
│  │  ├─ __init__.py
│  │  ├─ base.py         # ExporterInterface
│  │  ├─ netlist.py      # KiCad netlist exporter
│  │  ├─ kicad.py        # KiCad PCB 片段（规则/stackup）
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

## 关键类与接口（草案）

### Entity — 可复用组件模板
表示电阻、MCU、连接器等组件模板。
```python
class Entity:
    name: str
    params: dict[str, "Param"]
    ports: dict[str, "Port"]
    package_options: list["Footprint"]
    impl: "Implementation | None"  # behavioral / structural / software
```

### Port — 带电气类型的端口
```python
class Port:
    name: str
    etype: "ElectricalType"  # power/ground/digital/analog/diffpair/protocol
    pinned_to: "PinMap | None"  # footprint pin mapping
```

### PCB — 顶层板对象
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

### ExporterInterface — 导出器接口
```python
from abc import ABC, abstractmethod
from pathlib import Path

class ExporterInterface(ABC):
    name: str
    @abstractmethod
    def export(self, pcb: "PCB", dst: Path) -> None: ...
```

## 单位系统与数值处理
- 统一使用 SI 单位，封装为 Value 对象（如 4.7e3*ohm 或 Value(4.7e3, "Ω")）。
- 推荐使用 pint 或自研轻量单位模块，支持容差、显示与单位转换。

## 校验与错误处理
- 分层校验流程：
  1) 语义验证（存在性/类型）
  2) 电气校验（voltage/current/impedance）
  3) PCB 规则（clearance/diffpair/长度匹配等）
- 严格度模式：strict（遇错停止）/ warn（记录并继续）/ relaxed（仅输出报告）。可由 PCB 或 CLI 参数指定。

## 扩展：添加新组件（示例）
在 stdlib/ 添加 usb_c.py：
```python
from circuitlang.core import Entity, Port, Power, Ground, DiffPair

USB_C = Entity("usb_c_receptacle")
USB_C.add_port("vbus", Power(voltage=5.0, current=3.0))
USB_C.add_port("gnd", Ground())
USB_C.add_port("cc1", Port(etype="analog"))
USB_C.add_port("dp", DiffPair(name="usb2", z0=45, zdiff=90))
# ...
```
并为其编写测试：tests/test_usb_c.py。

## 扩展：添加新导出器（示例）
新建 exporters/my_exporter.py，继承 ExporterInterface 并实现 export(pcb, dst)。
在 exporters/__init__.py 注册，或由 PCB 动态加载插件。
```python
class KiCadNetlistExporter(ExporterInterface):
    name = "kicad-netlist"
    def export(self, pcb, dst):
        # gather parts, nets, pins, footprints
        xml = generate_kicad_netlist(pcb)
        with open(dst, "w", encoding="utf-8") as f:
            f.write(xml)
```

## 测试策略
- 单元测试（pytest）
  - core：Entity/Port/Net 基本行为
  - validators：电压不匹配、差分对错误等
  - exporters：对比生成 netlist 与 golden files
- 集成测试：examples/env_board.py 完整导出并验证可导入 KiCad（手动或半自动）
- 性能测试：随机生成大型 PCB（~1000 元件 / ~3000 nets）并记录导出时间

## 开发工具链与 CI（建议）
- Python 3.10+
- style：black, isort
- typing：mypy（可选）
- lint：ruff 或 flake8
- tests：pytest
- CI：GitHub Actions 流程：lint → mypy → pytest → build wheel

## 贡献流程与代码规范
- Fork → Branch（feature/xxx 或 fix/xxx）→ PR → Review → Merge
- 为新增功能编写清晰的单元测试
- PR 描述包含：problem / solution / impact / QA steps
- commit message 建议遵循 Conventional Commits
- 构建建议：pyproject.toml + Poetry 或 pip

## Roadmap（开发者视角）
- v0.1 — DSL core + Netlist/BOM/KiCad export + basic stdlib
- v0.2 — stackup presets + impedance model + more stdlib（USB-C, RPi40）
- v0.3 — SPICE export 支持 + mixed-signal impl binding
- v1.0 — exporter 插件生态 + 面向 FPGA 的 Verilog 生成

## 下一步建议
- 生成 circuitlang Python 包的最小骨架（core.py、stackup.py、exporters/netlist.py + tests）
- 完成 stdlib 中 STM32、USB-C、RPi40 三个组件的定义与测试
- 编写 KiCad netlist exporter 的工作示例（可导入 KiCad）