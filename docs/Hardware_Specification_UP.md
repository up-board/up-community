# Hardware Specification UP

> **Archived page.** This page covers legacy hardware (UP Board / UP Core) that has reached its end of life (stated longevity: 2024). It is kept for reference only. For current boards see the [Hardware catalogue](Hardware.md#up-products). See also the [Archive](Archive.md).

## Datasheet
* [Quick reference](../files/datasheets/UPDatasheetV8.5.pdf)
* [Connector Specification](https://downloads.up-community.org/download/up-board-user-manual/)
* [2D/3D Drawings](https://downloads.up-community.org/download/up-board-2d3d-drawing/)
* [A0.3 PCB Block diagram](../images/up/UP_A0.3_block_diagram.jpeg): UP-CHT01-A10 series
* [A1.1 PCB Block diagram](../images/up/UP_A1.1_block_diagram.jpeg): UP-CHT01-A20-XXXX-A11 series

## SoC
* [Intel Atom® x5-Z8350 Processor](https://ark.intel.com/content/www/us/en/ark/products/93361/intel-atom-x5-z8350-processor-2m-cache-up-to-1-92-ghz.html)

## Memory
* 1, 2 or 4GB DDR3L-1600

## Graphics

* Intel® HD 4000 Graphics (Intel Gen8 12EU Graphics)
* HDMI 1.4a display output
* DSI or eDP display (currently supported on Windows, Linux support will be added with an upcoming BIOS update release)

## Storage

* 16, 32 or 64GB eMMC

## Network

* 1 GbE Realtek RTL8111G

## USB

* 4 USB 2.0 host ports (USB2.0 Type A socket) (3 natives, 1 from HUB)
* 2 USB 2.0 host ports (10-pin header) (from HUB)
* 1 USB 3.0 OTG port (USB3.0 Micro-B socket)
  * Device mode is currently supported through a configuration option from the BIOS menu
  * Additional cable required to provide Type A socket for host mode

## Camera Interface
(currently only supported on Windows)

* 1 MIPI-CSI2 (2-lane) --support Chicony 2M pixel camera part number: [CJFGF1820][005190LH]

## Digital I/O 

* [40-pin multi-function I/O header](Pinout.md)
  *28 GPIO-capable pins
  * 2 400kHz I2C ports
  * 1 25MHz SPI port
  * 1 high-speed UART ports
  * 1 19.2MHz I2S port
  * 2 PWM outputs (293Hz - 97.6kHz)

## Related links 
* [Pinout](Pinout.md)
* [UP Specifications page](http://up-board.org/up/specifications/)
* [Other documents](https://downloads.up-community.org/) (connector descriptions, drawings...)
