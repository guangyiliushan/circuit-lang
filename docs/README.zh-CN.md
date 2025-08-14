# CircuitLang — 用于描述电路、元器件与 PCB 的可嵌入 DSL（Python 库）

阅读英文版：../README.md

状态：概念验证 → 迭代中（Python-first，导出 → KiCad/Netlist/BOM/PCB 规则）

CircuitLang 是一门面向硬件与 PCB 设计的领域专用语言（DSL），初期实现为 Python 库，用于以清晰、可组合、可验证的方式描述：

- 元器件（R/C/L、TVS、LDO…）
- 芯片/模块（MCU、FPGA、DSP、SoC）
- 接口（Raspberry Pi 40-pin、USB-C、HDMI、I2C、SPI、UART）
- 集成装置（开发板、触摸模组、屏幕、键盘）
- PCB 叠层 / 走线规则 / 差分对 / 去耦建议

目标：用同一套语义描述从“原理级描述”到“可导出的网表 / BOM / PCB 约束”，同时为未来扩展（Verilog/SPICE/AMS）预留接口。

## 主要特性（v0.1 设想 / MVP）

- Python-embedded DSL：用 Python 作为宿主语言快速上手并可与现有工具链集成。
- 强电气域模型：power/ground/digital/analog/diffpair/protocol 等端口类型与自动匹配检查。
- 实体（Entity）抽象：可复用、参数化的元件/芯片/板定义。
- 网（Net）与实例（Instance）体系：自然表达连线与拓扑。
- 板叠层（Stackup）与规则（Rules）：线宽、差分阻抗、长度匹配、回流参考层等 PCB 约束。
- 导出器：生成 Netlist、BOM、KiCad 片段（规则/stackup）、DRC/约束文件。
- 标准库（草案）：被动件、常见 MCU 模板、USB-C/HDMI/RPi40 模块、常用电源模块、传感器模板等。

## 快速开始（示例）

以下为一个最小示例的目标效果（待实现）：
```python
from circuitlang import PCB, stdlib

pcb = PCB("env_board")
# 添加 MCU、传感器和上拉电阻（API 以最终实现为准）
# pcb.add(stdlib.STM32F103, alias="mcu")
# pcb.add(stdlib.BME280, alias="sensor")
# pcb.net("I2C_SCL", pcb.mcu.SCL, pcb.sensor.SCL, stdlib.R(4.7e3).to("3V3"))
# pcb.export("kicad-netlist", path="build/env_board.xml")
```

## 设计理念与选型

为什么先做 Python 库？
- 语法简洁适合 DSL；
- 开发迭代速度快；
- 生态中已有 EDA/仿真/导出库（便于集成）。

早期目标是快速验证语法与导出管线（netlist/BOM/KiCad），把“语言”先做成易用的库。
后续视需要可移植到 Java/Kotlin（静态类型、编译期检查）或用 C++ 做高性能后端。

## 输出（MVP）

- Netlist（KiCad/Altium 可读）
- BOM（CSV）
- PCB 约束/DRC 片段（例如 KiCad DRU / .kicad_pcb 片段）
- Stackup JSON / IPC-2581 片段（用于制造/阻抗控制）

## 未来扩展

- SPICE 子电路导出、AMS 协同仿真
- Verilog（digital_rtl）生成以支持 FPGA 综合
- 更深的自动布线/布局提示与约束合并工具

## 路线与参与

- 开发路线与验收标准：见 IMPLEMENTATION_GOALS.md
- 开发者指南（扩展点、测试、CI）：见 DEVELOPER_GUIDE.md
- 贡献请参考英文 CONTRIBUTING.md（简版贡献指南，包含提交与质量要求）