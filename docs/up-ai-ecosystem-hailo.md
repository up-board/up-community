# Hailo AI Ecosystem

## Setup Requirements

To get started with the UP Squared Pro TWL AI Dev Kit with Hailo 8L, you will need the following:

* PSU: included in the box


**And**

* Monitor
* HDMI cable (or another video cable with a HDMI adapter)
* USB keyboard and mouse (use a USB hub should you need to connect more than 2 USB devices)




### Software Setup

The UP Squared Pro TWL AI Dev Kit with Hailo 8L comes with the Operating System and additional software preinstall to kickstart and enable the development of your project.

Once the system is booted, you can login with the following username/password:

* devkit/devkit


#### Linux

Additionally you can re-flash the operating system using the steps from: 

* [Ubuntu 24.04 GSG](Ubuntu-2404-LTS-GSG.md)





#### Getting Started Guide

You can immediately start using your Dev Kit for your AI project.
To support you in the development we preinstalled Network Optix Meta with its NX AI Manager Plugin.

You can follow the dedicated documentation for how to use the software: [https://nx.docs.scailable.net/nx-ai-manager/1.-install-network-optix](https://nx.docs.scailable.net/nx-ai-manager/1.-install-network-optix)

As everything is already installed, please follow the steps from "Next, set up the server by accessing the NX Meta Server..."


##### Configure the USB Camera

With the provided USB camera you would need to follow few additional steps which will allow NX Meta to discover and use the device.

From NX Meta Client, login to the NX Meta Server and select the unit to open the settings page
![](../images/nxmeta_usb1.png)

Enable the USB Camera detection
![](../images/nxmeta_usb2.png)

Confirm the new settings and connect the USB camera, which will show up under the Dev Kit unit as shown on the following image
![](../images/nxmeta_usb3.png)

Now that the USB camera is enabled, follow the steps to [configure the new Camera device to use the AI Manager](https://nx.docs.scailable.net/nx-ai-manager/3.-configure-the-nx-ai-manager-plugin).


##### Additional Information

Additional documentation on how to leverage Network Optix AI Manager for your AI development can be found here: [https://nx.docs.scailable.net/](https://nx.docs.scailable.net/)




#### Other AI Software tools


##### AAEON UP AI Toolkit

It is a comprehensive software solution designed to accelerate AI development and deployment on AAEON edge computing platforms.

[Check out the AAEON UP AI Toolkit](https://github.com/up-division/up-ai/wiki)


##### Intel® Distribution of OpenVINO™ Toolkit (Intel compute units)

OpenVINO™ toolkit is an open source toolkit that accelerates AI inference with lower latency and higher throughput while maintaining accuracy, reducing model footprint, and optimizing hardware use.

[Check out the Intel® Distribution of OpenVINO™ Toolkit](https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html)

##### Hailo Developer Zone (Hailo compute unit)

If you want to leverage the Hailo SDK, runtime and demo applications, please refer to the [Hailo Developer Zone](https://hailo.ai/authorization/?redirect_to=https%3A%2F%2Fhailo.ai%2Fdeveloper-zone%2F)
