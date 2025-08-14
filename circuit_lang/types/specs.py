from __future__ import annotations
from dataclasses import dataclass
from .electrical import Frequency
from .digital import DataSize, DataRate, BitWidth
from .physical import Length


@dataclass(frozen=True)
class ClockSpec:
    """时钟规格"""
    frequency: Frequency
    duty_cycle: float = 0.5  # 占空比
    jitter_ps: float = 0.0   # 抖动（皮秒）

    def __str__(self) -> str:
        return f"{self.frequency} @{self.duty_cycle*100:.1f}% duty"


@dataclass(frozen=True)
class MemorySpec:
    """内存规格"""
    capacity: DataSize
    data_width: BitWidth
    clock_freq: Frequency
    latency_cycles: int = 0

    @property
    def bandwidth(self) -> DataRate:
        """计算理论带宽"""
        # 简化计算：data_width * clock_freq (DDR考虑双倍数据率)
        bits_per_cycle = self.data_width.to("bit").value
        freq_hz = self.clock_freq.to("Hz").value
        bps = bits_per_cycle * freq_hz
        return DataRate(bps, "bps")

    def __str__(self) -> str:
        return f"{self.capacity} x{int(self.data_width.to('bit').value)}bit @{self.clock_freq}"


@dataclass(frozen=True)
class ProcessorSpec:
    """处理器规格"""
    core_count: int
    base_clock: Frequency
    max_clock: Frequency
    instruction_width: BitWidth
    cache_l1: DataSize | None = None
    cache_l2: DataSize | None = None
    process_node: Length | None = None  # 制程工艺节点

    def __str__(self) -> str:
        node_str = f" ({self.process_node})" if self.process_node else ""
        return f"{self.core_count}C {self.base_clock}-{self.max_clock}{node_str}"