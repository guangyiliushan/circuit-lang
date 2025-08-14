from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Param:
    name: str
    default: Any | None = None


@dataclass
class Port:
    name: str
    etype: Any  # Placeholder for ElectricalType
    pinned_to: Any | None = None  # PinMap placeholder


@dataclass
class Entity:
    name: str
    params: Dict[str, Param] = field(default_factory=dict)
    ports: Dict[str, Port] = field(default_factory=dict)
    package_options: List[Any] = field(default_factory=list)  # Footprint placeholder
    impl: Any | None = None

    def add_param(self, name: str, default: Any | None = None) -> None:
        self.params[name] = Param(name, default)

    def add_port(self, name: str, etype: Any, pinned_to: Any | None = None) -> None:
        self.ports[name] = Port(name=name, etype=etype, pinned_to=pinned_to)


@dataclass
class Instance:
    entity: Entity
    alias: Optional[str] = None
    params: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Net:
    name: str
    endpoints: List[Any] = field(default_factory=list)


@dataclass
class PCB:
    name: str
    stackup: Any | None = None
    instances: List[Instance] = field(default_factory=list)
    nets: Dict[str, Net] = field(default_factory=dict)
    rules: Any | None = None

    def add(self, entity: Entity, alias: str | None = None, params: Dict[str, Any] | None = None) -> Instance:
        inst = Instance(entity=entity, alias=alias, params=params or {})
        self.instances.append(inst)
        return inst

    def net(self, name: str, *endpoints: Any) -> Net:
        net = self.nets.get(name) or Net(name=name)
        net.endpoints.extend(endpoints)
        self.nets[name] = net
        return net

    def export(self, target: str, path: str) -> None:
        # Placeholder export logic; will be implemented in exporters
        if target == "kicad-netlist":
            from .exporters.netlist import export_kicad_netlist
            export_kicad_netlist(self, path)
        elif target == "bom":
            from .exporters.bom import export_bom
            export_bom(self, path)
        else:
            raise ValueError(f"Unknown export target: {target}")