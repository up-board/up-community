# 40Pin Header

Most boards from the UP Series include a 40pin header for Embedded I/O interfaces, such as:

* GPIO
* I2C
* UART
* SPI
* PWM
* ADC
* I2S

The CPLD/FPGA act as a level shifter between the Intel Soc and the HAT interfaces.

Because almost every connection to HAT passes through the FPGA is also possible to provide customized firmware to expose other peripherals/pin mapping on HAT or to implement custom devices in the FPGA fabric.


This is the generic table that describe the 40pin header:

![](../images/UP_pinout_all.jpg)

A more detailed table with details of the I/O specifications for each board, is available here for download: [UP40pin_BoardsMapping.xlsx](../UP40pin_BoardsMapping.xlsx)

## Linux Compatibility 

The 40pin functionalities are enabled with a custom DKMS driver which can be installed following the instructions on the dedicated Github Repository:

[UP Pinctrl Driver](https://github.com/up-division/pinctrl-upboard)

The driver has been tested with Ubuntu 20.04 and 22.04 LTS kernel 5.15 and Ubuntu 24.04 LTS Kernel 6.8, but it can be leveraged also with newer Kernels and other Linux Distributions and Yocto (see [UP Board BSP](https://github.com/up-division/meta-up-board) as reference).

Once the driver is properly installed you can follow the examples on 

[How to use the peripherals on 40 Pin Header](How-to-use-the-peripherals-on-40-Pin-Header.md)


 
## Windows Compatibility

The 40pin functionalities are enabled with a custom SDK that leverages Windows EAPI.

The driver can be installed on Windows IoT Enterprise 2021, Windows 10 and Windows 11 and you can download it from our Downloads Section including the reference applications:

[UP SDK for Windows](https://downloads.up-community.org/download/up-sdk-for-windows-10-and-windows-iot/)

## 40 Pin header electrical characteristics

![](../HAT40_EC.JPG)
