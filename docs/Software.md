# Software Solutions

## Operating Systems 
Here there are the pages dedicated to the Officially Supported OSs:


**Linux**

* [Ubuntu 24.04](Ubuntu-2404-LTS-GSG.md)
* [Ubuntu 22.04 (for reference)](Ubuntu-2204-LTS-GSG.md)
* [Yocto-based](Yocto-GSG.md)

**Windows**

* [Microsoft Windows](Windows-GSG.md)

**Other (community)**

* [pfSense](pfSense.md)

**RTOS**

* [Zephyr](https://docs.zephyrproject.org/latest/boards/x86/up_squared/doc/up_squared.html)

## Community Support 
The support for the UP board family is done through the [forum](https://forum.up-community.org).

For professional clients, customer support and development is also available. For more information please contact us via the [UP Shop](https://up-shop.org) page.

### Requesting support for Linux OS 
Before requesting support on the [forum](https://forum.up-community.org) please be sure to be running an updated supported OS and BIOS.

Please download the following [script](../scripts/sysinfo.zip) extract and copy on the target machine.

After that you need to run it like

` sudo ./sysinfo.sh > debug.log`

and include the generated debug.log file in the service request.

if the scripts complain about missing packages and exit you need to follow the instruction and install them


## Development Kits 

* [UP Squared AI Vision and Vision X Developer Kit](UPS_AI_Vision_Kit.md)

## Virtualization/Container technologies 

Projects that officially support UP SBCs:

* [ACRN on UP Squared](https://projectacrn.github.io/0.2/hardware.html#up-squared-board)



## Development 

### Linux Kernel 

* **UP Pinctrl driver is currently being upstreamed. Additional information will be provided once Linux Mainline will include a working driver for the UP Series.**

### Toolkits

* [Intel oneAPI](oneAPI.md)

### Device Management 

* [Balena.io - formerly Resin.io](https://www.balena.io/docs/learn/getting-started/up-board/nodejs/)
* [Mender.io](https://hub.mender.io/t/up-squared-up2/126)
* [Foundries.io](https://foundries.io)

### IoT Frameworks

* [EdgeX Foundry](https://www.edgexfoundry.org/start/get-started/)
* [Edge Central](https://www.iotechsys.com/products/edge-central/edge-central-installer-download/)
* [KaaIoT](https://www.kaaiot.com/docs/tutorials/device-integration/hardware-guides/connect-up-squared-series-to-kaa-platform)

### AI Frameworks 

* [Intel OpenVINO](https://software.intel.com/en-us/articles/OpenVINO-Install-Linux)

### Robotics Frameworks

* [ROS2](https://www.ros.org/blog/getting-started/)

### Industrial Protocols

* [Getting Started with OPC UA Open62541 and TSN](OPC_UA_Open62541.md)

## Tutorials 
### Linux 
* [Cloning UP Board disk](Cloning_UP_Board_disk.md)
* [Enable intel_idle driver](Enable_intel_idle.md)

### Community Tutorial

* [Setting up display without edid](https://forum.up-community.org/discussion/2329/setting-up-display-without-edid)

### Amazon Web Services (AWS) Greengrass

* [Connecting UP Squared to AWS](https://software.intel.com/en-us/articles/setting-up-a-time-series-for-sensor-data-using-amazon-web-services-aws-greengrass-and-the-up-squared-board)

### Network 

* [Enable PXE boot](Enable_PXE_boot.md)



## Archive

Older software documentation (software support overview, roadmap, the 2016-2017 operating system list, ubilinux and others) has moved to the [Archive](Archive.md).
