# Hardware Specification UP Xtreme

## Datasheet
* [Quick reference](../files/datasheets/Datasheet-UP-xtreme.pdf)
* [Connector Specification](https://downloads.up-community.org/download/up-xtreme-users-manual-and-datasheet/)
* [2D/3D Drawings](https://downloads.up-community.org/download/up-xtreme-2d3d-drawing/)
* [Block diagram](https://wiki.up-community.org/images/f/f3/UP_Xtreme_block_diagram.JPG)
* [Power Tree](../images/xtreme/Up_xtreme_power_tree.jpg)

## SoC
* [Intel Celeron](https://ark.intel.com/content/www/us/en/ark/products/193565/intel-celeron-processor-4305ue-2m-cache-2-00-ghz.html)
* [Intel Core-i3](https://ark.intel.com/content/www/us/en/ark/products/193560/intel-core-i3-8145ue-processor-4m-cache-up-to-3-90-ghz.html)
* [Intel Core-i5](https://ark.intel.com/content/www/us/en/ark/products/193559/intel-core-i5-8365ue-processor-6m-cache-up-to-4-10-ghz.html)
* [Intel Core-i7](https://ark.intel.com/content/www/us/en/ark/products/193554/intel-core-i7-8665ue-processor-8m-cache-up-to-4-40-ghz.html)

## Memory
* 4GB/8GB/16GB LPDDR4

## Graphics
* Intel® UHD Graphics 610 (Celeron)
* Intel® UHD Graphics 620 (Core-i)

## Video Output
* 1 Full HDMI 2.0  – 4K (3840x2160) @ 60 hz
* 1 DisplayPort 1.2 – 4K (4096x2160) @ 60 hz
* eDP display

## Storage
* 64 GB HS400 eMMC 

## Network
* i7-8665UE/i5-8365UE:1x GbLAN (i210AT), 1x GbLAN (i219LM)
* i3-8145UE/Celeron-4305UE:1x GbLAN (i210AT), 1x GbLAN (i219V)

## USB
* 4 USB 3.0 host ports (USB3.0 Type A socket)
* 1 USB 2.0 host ports (10-pin header) (from HUB)

## SATA
* Full-size SATA3 port (SATA 6Gb/s)

## Audio
* ALC887 for Audio Out/Mic In via combo jack

## Expansion Slot 
* 1 mini-PCIe+USB/mSATA slot
  * mini PCI-e slot supports PCIe Gen.3
  * mSATA mode is currently supported through a configuration option from the BIOS menu
* 1 M2 2280  slot B/M-key (M.2 slot supports PCIe Gen.3)
* 1 M2 2230  slot E-key (M.2 slot supports PCIe Gen.3)

## Digital I/O
The UP Squared has three connectors for GPIO/peripherals:

* m10 header
* HAT connector: pin-compatible with Raspberry Pi Pin position
* MCU connector: extra GPIO/peripheral from the integrated STM32F103C8 MCU

### M10 header
The M10 header has one UART (max 3Mbaud) and one USB 2.0 port available through an adapter cable

http://up-shop.org/up-peripherals/110-usb-20-pin-header-cable.html (only one of the two ports of the adapter can work with UP Xtreme)

### 2 x M5 header
* 2x Fintech F81801 RS232/422/485

### Docking Connector (100pin)
* 12V, GND
* 3xPCIe x1
* 2x PCIe x1 or USB3.0
* 2xUSB2.0

## HAT Connector
Each of the HAT pins has a dual function, a standard GPIO in/out mode, and a function mode.

On the board start, all the pin are set in function mode by default but that can be changed within the bios menu
see [40-pin multi-function I/O header](Pinout_Xtreme.md)

* 28 GPIO-capable pins
* 2 I2C ports:
  * mode supported Standard, Fast, Fast Plus, High Speed)
* SPI0:
  * max speed 25MHZ
  * 2 Chip enable
  *supported modes 0 and 2
* SPI1:
  * max speed 25MHZ
  * 3 Chip enable
  * supported modes 0 and 2
* UART1
  * max baud rate 3Mbaud
  * hardware flow control
* 3 PWM output (not currently supported due to limitation on Intel PWM driver for WHL-U SoC)
* 1 i2s port (not currently supported due to lack of I2S drivers from Intel for WHL-U SoC)

### MCU connector
Programmable I/O managed by an STM32F103C8 MCU.

* 40 pin with 3.3V, 5V, GND, programming pins (for STLink Programmer) and multifunction I/O (GPIO, PWM, I2C, ADC, CAN, I2S, UART, SPI)

## RTC
* Present

## FPGA 
Intel® MAX® 5 CPLD 

* https://www.intel.com/content/www/us/en/products/programmable/cpld/max-v.html

## Board Dimension
* 120 mm × 122.0 mm

## Power Supply Specifications
* 13-60V wide range with lockable connector, validated PSU: [https://up-shop.org/up-peripherals/351-up-xtreme-power-supply.html 19VDC @3.42A 5.5/2.5 mm jack]

### Related links
* [UP Xtreme Pinout](Pinout_Xtreme.md)
* [UP Xtreme MCU Pinout](Pinout_Xtreme_MCU.md)
* [UP Xtreme Main page](http://www.up-board.org/up-xtreme/)
* [UP Xtreme Specifications page](../files/datasheets/Datasheet-UP-xtreme.pdf)
