# Hardware Specification UPS Pro

## Datasheet 
* [Quick reference](../files/datasheets/UP_Squared_Pro_Datasheet_v3.pdf)
* [2D/3D Drawings with/without heatsink](https://downloads.up-community.org/download/up-squared-pro-2d3d-drawing/)
* [Manual](https://downloads.up-community.org/download/up-squared-pro-user-manual/)
* [Connector Specification](https://downloads.up-community.org/download/up-squared-pro-user-manual/) - Information within Manual

## SoC
* [Intel® Celeron N3550](https://ark.intel.com/products/95598/Intel-Celeron-Processor-N3350-2M-Cache-up-to-2_4-GHz)
* [Intel® Pentium N4200](https://ark.intel.com/products/95592/Intel-Pentium-Processor-N4200-2M-Cache-up-to-2_5-GHz)
* [Intel Atom® x7-E3950](https://ark.intel.com/content/www/us/en/ark/products/96488/intel-atom-x7-e3950-processor-2m-cache-up-to-2-00-ghz.html)

## Memory
* 2GB/4GB/8GB LPDDR4

## Graphics(WIP)
* Intel® HD Graphics 500 for Intel® Celeron® N3350
* Intel® HD Graphics 505 for Intel® Pentium® N4200 / Intel Atom® x7-E3950


## Video Output 
* 1 Full HDMI 1.4b  – 4K (3840x2160) @ 30 hz
* 1 DisplayPort 1.2 – 4K (4096x2160) @ 60 hz
* 1 eDP display


## Storage
* 32 GB / 64 GB HS400 eMMC 

## Network 
* 2 x GbLAN (Intel i210 AT) support TSN (for industrial SoC only)

## USB
* 3 USB 3.0 host ports (USB3.0 Type A socket)
* 1 USB 3.0 OTG port (USB3.0 Micro-B socket)**
* 2 USB 2.0 host ports (10-pin header) (from HUB)
  * Device mode is currently supported through a configuration option from the BIOS menu
  * Additional [cable required](http://up-shop.org/up-peripherals/22-usb30-otg-cable.html) to provide Type A socket for host mode

## SATA 
* Full-size SATA3 port (SATA 6Gb/s)

## Expansion Slot(WIP) 
* 1 M2 E key 2230  slot (M.2 slot supports PCIe Gen.2, and 5Gbps bandwidth)
* 1 M2 M key 2280 slot
* 1 M2 B key co-lay 3042/3052 slot

## Digital I/O 
The UP Squared Pro has two connectors for GPIO/peripherals:

* m10 header
* HAT connector: pin-compatible with Raspberry Pi Pin position


### M10 header
The M10 header has one UART (max 3Mbaud) and two USB 2 ports available through an adapter cable,

http://up-shop.org/up-peripherals/110-usb-20-pin-header-cable.html

### HAT CONNECTOR(WIP)
Each of the HAT pins has a dual function, a standard GPIO in/out mode, and a function mode.
On the board start, all the pin are set in function mode by default but that can be changed within the bios menu
see [40-pin multi-function I/O header](Pinout_UPSPro.md)

* 28 GPIO-capable pins
* 2 I2C ports:
  * mode supported Standard, Fast, Fast Plus, High Speed)
* SPI0:
  * max speed 25MHZ
  * 2 Chip enable
  * supported modes 0 and 2
* SPI1:
  * max speed 25MHZ
  * 3 Chip enable
  * supported modes 0 and 2
* uart1
  * max baudrate 3Mbaud
  * hardware flow control
* 3 PWM output
* 1 i2s port



## RTC
* Present

## FPGA
(ALTERA) Intel® MAX® 10 FPGAs 10M02 (2K gates)

* part number 10M02SCU169C8G
* exposed jtag for in-system reprogramming
* 2K gates
* https://www.altera.com/products/fpga/max-series/max-10/overview.html

## Board Dimension
* 85.60 mm × 90.0 mm x 46 mm (with passive heatsink installed) 

## Power Supply Specifications(WIP)
* Without SATA hard drive/Celeron boards<br/>[12VDC @4A 5.5/2.1 mm jack]()
* With SATA hard drive/Pentium boards and for full USB current capability <br/> [12VDC @6A 5.5/2.1 mm jack]()

### Related links
* [UP Squared Pro Pinout]()
* [UP Squared Pro Main page](https://up-board.org/up-squared-pro/)
