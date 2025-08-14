from circuit_lang import PCB
from circuit_lang.types import Voltage


def test_create_pcb_and_export(tmp_path):
    pcb = PCB("demo")
    # Create nets with endpoints that have voltage attributes for validation
    class EP:
        def __init__(self, voltage=None):
            self.voltage = voltage

    ep33 = EP(Voltage(3.3, "V"))
    ep50 = EP(Voltage(5.0, "V"))

    # One unconnected net (warn)
    pcb.net("I2C_SCL")
    # One connected with consistent voltage
    pcb.net("VDD33", ep33, EP(Voltage(3.29, "V")))
    # One connected with mismatch
    pcb.net("VDD_MIX", ep33, ep50)

    out_xml = tmp_path / "board.xml"
    out_bom = tmp_path / "bom.csv"
    pcb.export("kicad-netlist", str(out_xml))
    pcb.export("bom", str(out_bom))
    assert out_xml.exists()
    assert out_bom.exists()

    content = out_xml.read_text(encoding="utf-8")
    assert "NET_UNCONNECTED" in content
    assert "VOLTAGE_MISMATCH" in content