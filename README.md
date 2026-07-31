# Proto-less MVP
An esp32-S31 based dev board, targeted towards protogen visor development.

---

![3D render of the populated PCB.](./Render.png)

Features:
- USB-C PD power delivery
- High efficiency switching powertrain
- 5V logic output
- Extensive IO
    - HUB75 support with up to 5A of power
    - Two 4 wire ARGB connectors
    - Two SPI connectors
    - Two QWIIC connectors

## Reproduction
The production folder contains the necessary files for PCB production and population. The board can be programmed over the included USB-C connector, flashing a bootloader is unnecessary. Note that 5V logic is outputs only. A cost calculation script is included for JLCPCB PCBA, though constants may need updating to reflect current prices.