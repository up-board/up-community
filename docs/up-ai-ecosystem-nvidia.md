# Nvidia AI Ecosystem

## Setup Requirements

To get started with the NV8600-Nano AI developer Kit, you will need the following:

* PSU: included in the box


**And**

* Monitor
* HDMI cable (or another video cable with a HDMI adapter)
* USB keyboard and mouse (use a USB hub should you need to connect more than 2 USB devices)




### Software Setup

The NV8600-Nano AI developer Kit comes with the Operating System and additional software preinstall to kickstart and enable the development of your project.

Once the system is booted, you can login with the following username/password:

* devkit/devkit


#### Linux

Additionally you can re-flash the operating system using the steps from: 

* Ubuntu 22.04 GSG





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





#### How to use the MIPI-CSI2 camera provided

[Setup and usage of MIPI-CSI2 camera](up-nvidia-dev-kit-mipi-csi2.md)
