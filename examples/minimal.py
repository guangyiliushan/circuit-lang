from circuit_lang import PCB


def main():
    pcb = PCB("env_board")
    pcb.net("I2C_SCL")
    pcb.net("I2C_SDA")
    pcb.export("kicad-netlist", "build/env_board.xml")
    pcb.export("bom", "build/bom.csv")


if __name__ == "__main__":
    main()