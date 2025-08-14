from circuit_lang import PCB


def test_create_pcb_and_export(tmp_path):
    pcb = PCB("demo")
    pcb.net("I2C_SCL")
    out_xml = tmp_path / "board.xml"
    out_bom = tmp_path / "bom.csv"
    pcb.export("kicad-netlist", str(out_xml))
    pcb.export("bom", str(out_bom))
    assert out_xml.exists()
    assert out_bom.exists()