# software support overview

> **Archived page.** This page covers software, an operating system or documentation that is no longer supported or maintained. It is kept for reference only and may be out of date. See the [Archive](Archive.md) for the full list.

|                               |     UP Board    |     UP Core     |    UP Squared   |   UP Core Plus  |  UP Xtreme  |
|:-----------------------------:|:---------------:|:---------------:|:---------------:|:---------------:|:-----------:|
| BIOS                          |                 |                 |                 |                 |             |
| UEFI Official BIOS            | UPC1DM23        | UCR1BM18        | UPA1AM52        | UPCPSM15        | UPW1AM19    |
| UEFI Open Source (TianoCore)  | No              | No              | Yes             | No              | No          |
| Slimbootloader                | No              | No              | Yes             | No              | No          |
| uboot                         | No              | No              | No              | No              | No          |
| Operating Systems             |                 |                 |                 |                 |             |
| Android Family                |                 |                 |                 |                 |             |
| Android IA                    | A6.0            | A6.0            | No              | No              | No          |
| Android X86 (OS Version)      | A6.0            | A6.0            | A7.0            | A7.0            | No          |
| Windows                       |                 |                 |                 |                 |             |
| Windows 10                    | Yes             | Yes             | Yes             | Yes             | Yes         |
| Windows IoT Core (Image)      | Yes             | Yes             | Yes             | Yes             | Yes         |
| Windows IoT Core (BSP)        | [Yes](https://downloads.up-community.org/download/windows-iot-core-bsp-and-guide/)             | [Yes](https://downloads.up-community.org/download/windows-iot-core-bsp-and-guide/)             | [Yes](https://downloads.up-community.org/download/windows-iot-core-bsp-and-guide/)             | [Yes](https://downloads.up-community.org/download/windows-iot-core-bsp-and-guide/)             | [Yes](https://downloads.up-community.org/download/windows-iot-core-bsp-and-guide/)         |
| Windows IoT Enterprise        | Yes             | Yes             | Yes             | Yes             | Yes         |
| Ubuntu Linux                  |                 |                 |                 |                 |             |
| Ubuntu 16.04                  | [Kernel 4.15](Ubuntu_16.04.md)     | [Kernel 4.15](Ubuntu_16.04.md)     | [Kernel 4.15](Ubuntu_16.04.md)     | [Kernel 4.15](Ubuntu_16.04.md)     | No          |
| Ubuntu 18.04                  | Kernel [5.4](Ubuntu_18.04.md) | Kernel [5.4](Ubuntu_18.04.md) | Kernel [5.4](Ubuntu_18.04.md) | Kernel [5.4](Ubuntu_18.04.md) | Kernel [5.4](Ubuntu_18.04.md)  |
| Ubuntu 20.04                  | Kernel [5.4](Ubuntu_20.04.md) | Kernel [5.4](Ubuntu_20.04.md) | Kernel [5.4](Ubuntu_20.04.md) | Kernel [5.4](Ubuntu_20.04.md) | Kernel [5.4](Ubuntu_20.04.md)  |
| Yocto Project                 |                 |                 |                 |                 |             |
| Yocto 2.5 Sumo                | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md)     | No          |
| Yocto 2.7 Warrior             | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md)     | [Kernel 4.14](Yocto-GSG.md) |
| Yocto 3.1 Dunfell             | [Kernel 5.4](https://github.com/aaeoncm/meta-up-board/tree/dunfell)     | [Kernel 5.4](https://github.com/aaeoncm/meta-up-board/tree/dunfell)     | [Kernel 5.4](https://github.com/aaeoncm/meta-up-board/tree/dunfell)     | [Kernel 5.4](https://github.com/aaeoncm/meta-up-board/tree/dunfell)     | [Kernel 5.4](https://github.com/aaeoncm/meta-up-board/tree/dunfell) |
| Other Linux OS                |                 |                 |                 |                 |             |
| Debian                        | Debian 10*      | Debian 10*      | Debian 10*      | Debian 10*      | Debian 10*  |
| Fedora                        |  ?              |  ?              |  ?              |  ?              |             |
| Suse                          |  ?              |  ?              |  ?              |  ?              |             |
| ClearLinux                    |  ?              |  ?              |  ?              |  ?              |             |
| ArchLinux                     | Yes(K4.12.x)*   |  ?              |  ?              |  ?              |             |
| BSD                           |                 |                 |                 |                 |             |
| FreeBSD                       | 11.1*           | 11.1*           | 11.1*           | 11.1*           |             |
| OpenBSD                       | 6.2*            | 6.2*            | 6.2*            | 6.2*            |             |
| pfSense                       | 2.4*            | 2.4*            | 2.4*            | 2.4*            |             |
| Virtualisation/Container Host |                 |                 |                 |                 |             |
| Vmware ESXi                   |  ?              |  ?              |  ?              |  ?              |             |
| XenServer                     | 7.2*            | 7.2*            | 7.2*            | 7.2*            |             |
| CoreOS                        |  ?              |  ?              |  ?              |  ?              |             |

<br>
<br>
<br>
<br>

|                                      | UP Board | UP Core | UP Squared | UP Core Plus | UP Xtreme |
|:------------------------------------:|:--------:|:-------:|:----------:|:------------:|:---------:|
| Software Platforms                   |          |         |            |              |           |
| Device Management Frameworks         |          |         |            |              |           |
| Balena.io                            | [Yes](https://www.balena.io/docs/learn/getting-started/up-board/nodejs/)      | [Yes](https://www.balena.io/docs/learn/getting-started/up-board/nodejs/)     | [Yes](https://www.balena.io/docs/learn/getting-started/up-board/nodejs/)        | [Yes](https://www.balena.io/docs/learn/getting-started/up-board/nodejs/)          | No        |
| Mender.io                            |  ?       |  ?      | [Yes](https://hub.mender.io/t/up-squared-up2/126)        | Yes          |  ?        |
| AI Frameworks and Toolkits           |          |         |            |              |           |
| Intel OpenVINO                       | No       | Yes**   | [Yes](https://docs.openvinotoolkit.org/latest/_docs_install_guides_installing_openvino_linux.html)        | [Yes](https://docs.openvinotoolkit.org/latest/_docs_install_guides_installing_openvino_linux.html)          | [Yes](https://docs.openvinotoolkit.org/latest/_docs_install_guides_installing_openvino_linux.html)       |
| ONNX                                 | No       | No      | [Yes](https://microsoft.github.io/ai-at-edge/docs/onnx_openvino/)        | Yes          | Yes       |
| Robotic Frameworks and Toolkits      |          |         |            |              |           |
| ROS                                  | [Yes](ROS.md)      | Yes     | [Yes](https://github.com/AAEONAEU-SW/upbot_ros)        | Yes          | Yes       |
| Amazon Web Services (AWS) RoboMaker  | No       | No      | Yes        | Yes          | Yes       |
| Libraries                            |          |         |            |              |           |
| Rpi.GPIO                             | Yes***   | No      | Yes***     | No           | Yes***    |
| MRAA/UPM                             | [Yes](MRAA.md)      | No      | [Yes](MRAA.md)        | No           | [Yes](MRAA.md#setup)       |
| Adafruit                             | [Yes](Adafruit.md)      | No      | [Yes](Adafruit.md)        | No           | [Yes](Adafruit.md)       |
| GroovePi                             | [Yes](GrovePi.md)      | No      | [Yes](GrovePi.md)        | No           | No        |
| Other Software/Protocols             |          |         |            |              |           |
| OPCUA                                | No       | No      | [Yes](OPC-UA_example_with_Up_Squared_and_Groove_Kit.md)        | No           | [Yes](https://www.youtube.com/watch?v=mDuX8IFq08c)       |
| Cloud Services and Connectors        |          |         |            |              |           |
| Amazon Web Services                  | Yes      | Yes     | [Yes](https://devices.amazonaws.com/detail/a3G0L00000AANtJUAX/UP-Squared)        | Yes          | Yes       |
| Amazon Web Services (AWS) Greengrass | Yes      | Yes     | [Yes](https://software.intel.com/content/www/us/en/develop/articles/setting-up-a-time-series-for-sensor-data-using-amazon-web-services-aws-greengrass-and-the-up-squared-board.html)        | Yes          | [Yes](https://software.intel.com/content/www/us/en/develop/articles/setting-up-a-time-series-for-sensor-data-using-amazon-web-services-aws-greengrass-and-the-up-squared-board.html)       |
| Amazon Web Services (AWS) RoboMaker  | No       | No      | [Yes](https://github.com/AAEONAEU-SW/upbot_ros)        | No           | Yes       |
| Microsoft Azure                      | Yes      | Yes     | [Yes](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/intel-6134848.openvino-ai-vision-module?tab=Overview)        | Yes          | Yes       |
| Microsoft Azure IoT Edge             | Yes      | Yes     | [Yes](https://software.intel.com/content/www/us/en/develop/articles/set-up-microsoft-azure-iot-edge-on-an-up-squared-board.html)        | Yes          | Yes       |



Note:

* Compatibility with \* _does not include 40pin header functionalities_
* Intel OpenVINO with \* _when running inference application on [AI Core-X](https://up-shop.org/up-ai-core-x-myriad-x-1.html) via [High-Speed Carrier board](UP_Core_carrier_board__high_speed_I.md) for UP Core_
* RPi.GPIO \* _works if compiled specifically for our platform removing the RPi board check_
