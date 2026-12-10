# Yocto Getting Started Guide

## Yocto support for UP family boards  

### Supported Yocto versions 
* Yocto 2.3 (Pyro) - deprecated
* Yocto 2.5 (Sumo) - deprecated
* Yocto 2.7 (Warrior) - deprecated
* Yocto 3.1 LTS (Dunfell) - deprecated
* Yocto 4.0 (Kirkstone) - deprecated
* [Yocto 5.0 LTS](https://github.com/up-division/meta-up-board/tree/scarthgap) (Scarthgap) - Stable
* [Yocto Next](https://github.com/up-division/meta-up-board) - Development

### Supported hardware versions
* UP Board (up to Dunfell)
* UP Squared
* UP Squared Pro
* UP Squared V2
* UP Core
* UP Core Plus
* UP Xtreme
* UP Xtreme i11
* UP Xtreme i12
* UP Xtreme i14
* UP Squared 6000
* UP 4000
* UP 7000
* UP 7100
* UP Element i12
* UP Squared Pro 7000
* UP Squared i12


## Build Yocto based images for UP for UP family boards 

### Prerequisites 
* a build server with at least 100GB of disk space, check the official [Yocto Project Quick Build Documentation](https://docs.yoctoproject.org/brief-yoctoprojectqs/index.html) for more information
* a supported board or gateways from the UP Series
* a USB stick with at least 1Gb of space
* Keyboard, mouse, a screen and an Internet connection

### Build Procedure 

Refer to the relevant [GitHub project for further instructions](https://github.com/up-division/meta-up-board).

## Yocto Evaluation images for UP based systems and boards 

Highlights:

* Linux Kernel 6.6 LTS
* Sato image includes basic GUI
* Container support, includes docker, docker-compose
