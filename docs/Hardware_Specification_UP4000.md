# Hardware Specification UP4000

## Datasheet 
* [Quick reference](https://downloads.up-community.org/download/up-4000-datasheet/)
* [2D/3D Drawings with/without heatsink](https://downloads.up-community.org/download/up-4000-2d3d-drawings/)
* [Manual](https://downloads.up-community.org/download/up-4000-user-manual/)
* [Connector Specification](https://downloads.up-community.org/download/up-4000-user-manual/)

## SoC
* [Intel® Celeron N3350](https://ark.intel.com/content/www/us/en/ark/products/95598/intel-celeron-processor-n3350-2m-cache-up-to-2-40-ghz.html)
* [Intel® Pentium N4200](https://ark.intel.com/products/95592/Intel-Pentium-Processor-N4200-2M-Cache-up-to-2_5-GHz)
* [Intel® Atom E3950](https://ark.intel.com/content/www/us/en/ark/products/96488/intel-atom-x7e3950-processor-2m-cache-up-to-2-00-ghz.html)



## Memory
* 2GB/4GB/8GB LPDDR4

## Graphics(WIP)
* Intel® HD Graphics 500 for Intel® Celeron® N3350
* Intel® HD Graphics 505 for Intel® Pentium® N4200 / Intel Atom® x7-E3950


## Video Output 
* 1 Full HDMI 1.4b  – 4K (3840x2160) @ 30 hz
* 1 DisplayPort 1.2 – 4K (4096x2160) @ 60 hz via USB Type-C


## Storage
* 16GB / 32GB / 64GB / 128GB HS400 eMMC 

## Network 
* 1 x GbE GbE (Realtek RTL8111G-CG)

## USB
* 3x USB 3.2 Gen 1 Type-A
* 1x USB 3.2 Gen 1 Type-C
* 2x USB 2.0 via 10-pin wafer

## Expansion Slot
* 1x FPC connector for carrier board

## Digital I/O 
The UP 4000 has two connectors for GPIO/peripherals:

* m10 header
* HAT connector: pin-compatible with Raspberry Pi Pin position


### HAT CONNECTOR(WIP)
Each of the HAT pins has a dual function, a standard GPIO in/out mode, and a function mode.
On the board start, all the pin are set in function mode by default but that can be changed within the bios menu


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
* 85.60 mm × 56.50 mm (with passive heatsink installed) 

## Power Supply Specifications(WIP)
* Celeron boards<br/>[12VDC @4A 5.5/2.1 mm jack]()
* Pentium boards and for full USB current capability <br/> [12VDC @6A 5.5/2.1 mm jack]()

### Related links
* [UP 4000 Pinout]()
* [UP 4000 Main page](https://up-board.org/up-4000/)
