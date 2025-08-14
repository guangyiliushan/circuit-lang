# CircuitLang — 实现目标（v0.1 → v1）

目标受众：硬件工程师、开源硬件开发者、创客与 EDA 工具贡献者。
首要出口（MVP）：网表 + BOM + PCB 约束 / Stackup → 可导出到 KiCad / Altium。
后续阶段并行扩展：Verilog（digital） & SPICE（analog）导出、自动布线提示与协同仿真。

## 核心设计目标（短期）

- 可嵌入 Python DSL（首选宿主）
- 直观 API：Entity, Port, PCB, Net, Stackup, Rules, Exporter
- 最小示例能在 10–20 行代码内描述一个 MCU + 传感器 + I2C 上拉并导出 netlist/BOM。

### 强电气域类型系统（运行时与静态尽可能结合）
- 端口类型：power, ground, digital(level, voltage), analog(range), diffpair(spec), protocol(name, role)。
- 连接检查：电压/域不匹配发出错误或警告（可配置为 strict/warn）。

### PCB stackup 与 routing rules
- 预设 2-layer 和 4-layer 配置（用户可自定义）。
- 差分 pair / impedance rules、length matching、via 规范、return path 约束。
- 去耦 placement suggestion（语义标注到元件）。

### 导出器
- Netlist（KiCad）— 必须字段：元件 reference, value, footprint, pins mapping, nets。
- BOM — component, ref designators, quantity, footprint, value, supplier part（可选）。
- KiCad/Altium rules — 用于 DRC/constraint 的片段（线宽/clearance/diffpair/impedance targets）。

### 标准库（MVP 子集）
- 被动件（R/C/L，封装表）
- MCU 模板（STM32x family — minimal: power, gnd, i2c, uart, gpio, package pinmap）
- USB-C（receptacle minimal：VBUS, GND, CC, DP/DM diffpair）
- RPi 40-pin header
- 典型传感器（BME280）与上拉示例

## 可量化验收标准（MVP）
- 用 < 30 行 Python 定义一个“MCU + I2C 传感器 + USB 供电”的板，并输出 KiCad netlist + BOM。
- 类型/电气检查能发现 3 类常见错误（电压不匹配、差分对不成对、未配置上拉/终端）。
- 支持 2-layer / 4-layer stackup presets，并输出 stackup.json（或等效）供制造商参考。
- 提供至少 5 个标准库实体（resistor、capacitor、STM32、USB-C receptacle、RPi40 header）。

## 中期目标（v0.2 → v0.5）
- 添加 exporter 到 Altium / IPC-2581 片段。
- 更完整的 stdlib（USB PD 简化，HDMI minimal，MIPI DSI 接口模板）。
- SPICE 子电路导出能力（analog impl 的 mapping）。
- 基础静态类型检查（可选集成 mypy plugin 或静态分析器）。

## 长期目标（v1+）
- 支持 entity.impl.digital_rtl → 生成 Verilog + XDC / QSF（FPGA target）。
- AMS 协同仿真（混合 SPICE + RTL）挂接第三方仿真器接口。
- 自动布线建议 / 布局指导（规则合并与提示）。
- Java/Kotlin 版本或移植层（需要更强的编译期类型检查者）。

## 非功能需求
- 可扩展性：Exporter 插件机制，用户可实现 ExporterInterface 并在 board.exporter.register() 注册。
- 可测试性：每个 exporter 与类型检查器要有单元和集成测试。
- 文档：自动生成 API 文档 + 使用示例。
- 性能：对大型板（上百个元件、千条 net）导出时间应可接受（初期目标：< 5s 生成 KiCad netlist）。