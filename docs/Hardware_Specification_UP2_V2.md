# Hardware Specification UP2 V2

## Datasheet
* [Quick reference](https://downloads.up-community.org/download/up-squared-v2-datasheet/)
* [Connector Specification](https://downloads.up-community.org/download/up-squared-v2-user-manual/)
* [2D/3D Drawings](https://downloads.up-community.org/download/up-squared-v2-2d3d-drawing/)
* [Block diagram](https://downloads.up-community.org/download/up-squared-v2-datasheet/)
* [Power Tree]()

## SoC
* [Intel Celeron N6210](https://www.intel.com/content/www/us/en/products/sku/214754/intel-celeron-processor-n6210-1-5m-cache-up-to-2-60-ghz/specifications.html)
* [Intel Pentium J6426](https://www.intel.com/content/www/us/en/products/sku/207903/intel-pentium-processor-j6426-1-5m-cache-up-to-3-00-ghz/specifications.html)


## Memory
* 2GB/4GB/8GB/16GB (Max 16GB) LPDDR4/4X 3200MT/s

## Graphics
* Intel® UHD Graphics

## Video Output
* 1 Full HDMI 2.0b – 4K (3840x2160) @ 30 hz
* 1 DisplayPort 1.2 – 4K (4096x2160) @ 60 hz
* eDP display – 4K (4096x2160) @ 60 hz

## Storage
* 32GB eMMC / 64GB eMMC and Optional:via 1x SATA with power connection / 1x NVMe M.2 2280

## Network
* 2x GbE via (1x Intel.WGI211AT ,1x Intel.I225-V) (for Intel® Celeron® N6210, Intel® Pentium® J6426 SKUs);
  2x GbE via (1x Intel.WGI210IT ,1x Intel.I225-IT) (for Intel Atom® x6413E, Intel Atom® x6425RE SKUs)

## USB
* 2x USB 2.0 via 10-pin header
* 3x USB 3.2 Gen2 Type A

## SATA
* Full-size SATA3 port (SATA 6Gb/s)

## Audio
* HDMI Audio x 1, DP Audio x 1, Audio 6 pin wafer (Line out + MIC in) x 1

## Expansion Slot 
* 1x M.2 2230 E-Key x 1 (PCIe x2, USB2.0 x1)
* 1x M.2 2280 M-key x 1 (PCIe x2)

## Digital I/O
The UP Squared V2 has connectors for GPIO/peripherals:

* HAT connector: pin-compatible with Raspberry Pi Pin position


## HAT Connector
Each of the HAT pins has a dual function, a standard GPIO in/out mode, and a function mode.

On the board start, all the pin are set in function mode by default but that can be changed within the bios menu
see 40-pin multi-function I/O header pinouts in Related Links below.

* I2C
  * mode supported Standard, Fast, Fast Plus, High Speed)
  * Bus frequency can be selected in BIOS settings
  * The default i2c channel is the one connected to the pin 3,5 of the hat
  * On some OSes the i2c-dev kernel module may need to be loaded manually to export the i2c device nodes

* SPI:
  * Bus frequencies up to 10MHz are supported
  * 3 Chip-selects
  * To enable SPI device nodes the ACPI tables need to be overwritten as explained [here](https://wiki.up-community.org/Pinout_UP2#SPI_Ports)

* UART
  * 1x UART via 10-pin header

Please note that a kernel with UP board support is required to enable the I/O interfaces above.

Refer to http://www.up-community.org for more information.
  


## RTC
* Present


## Board Dimension
* 85.6 mm × 90 mm

## Power Supply Specifications
* 12V wide range with lockable connector, validated PSU: (https://up-shop.org/up-core-plus-power-supply-12vat5a.html)

### Related links
* UP Squared V2 Pinout Linux
* [UP Squared V2 Main page](https://up-board.org/up-squared-v2/)
* [UP Squared V2 Shop page](https://up-shop.org/up-squared-v2-series.html)
