# Hailo

## Introduction
Hailo offers a breakthrough microprocessor uniquely designed to accelerate embedded AI applications on edge devices.

## Modules
You can take advantage of this microprocessor on our boards and system using the:

* [Hailo-8 M.2 Module](https://hailo.ai/product-hailo/hailo-8-m2-module/)


## Compatible Boards/Systems

Celeron/Pentium/Atom/Processor Platforms

* UP Squared Pro
* UP Squared 6000
* UP Squared v2
* UP Squared Pro 7000

![](../images/hailo_compatibility_atom.jpg)

Core-i Platforms

* UP Xtreme i11
* UP Xtreme i12
* UP Squared i12
* UP Xtreme i14

![](../images/hailo_compatibility_corei.jpg)

## Getting Started Guide

After assembling the Hailo-8 M.2 module on our compatible boards/systems, you would need to setup your system with Ubuntu operating system as described in our [tutorial](Ubuntu.md).

Boot into the newly setup Operating System, download the hailo.tar.gz from our [download section](https://downloads.up-community.org/download/hailo-8-setup/) into your board.

Before starting make sure you have installed DKMS and your board kernel headers, if not please proceed with the following command (headers version may be different depending on your platform):

`$ sudo apt install dkms linux-headers-$(uname -r)`

Reboot the system before proceeding.
After reboot, from the terminal, go to the folder where you have downloaded the setup file (e.g. /home/user/Downloads/), you can now execute the following commands:

`$ chmod +x prerequisites_setup.sh`

`$ ./prerequisites_setup.sh`

Now reboot the system and then open the terminal again, go to the hailo folder and run:

`$ cd ~/hailo/`

and then run the command:

`$ ./run_tappas_docker.sh --tappas-image hailo-docker-tappas-v3.28.0.tar --container-name hailo_tappas_container`

You will be prompted into the container terminal at the end of the setup process, you can exit anytime.

RESUME: for resuming an existing container (also after reboot) you can use the following commmand:

`$ ./run_tappas_docker.sh --resume`

To run one of the many sample applications included, you can run the following commands in this case for the Detection app:

`$ cd apps/h8/gstreamer/general/detection/`

`$ ./detection.sh`


## Sample Application Documentation

The TAPPAS Documentation is available on Github: [Latest Documentation](https://github.com/hailo-ai/tappas)


## Model Zoo

If you need additional models to evaluate and develop your application, you can find them on Github: [Hailo Model Zoo](https://github.com/hailo-ai/hailo_model_zoo)


## SDK and additional Documentation

Please visit the [Hailo Developer Zone](https://hailo.ai/developer-zone/) and sign up to get access to the SDK and additional Documentation.
