# UPXtreme i11 Known Issues

Here you can find a list of Known issues with the UPXtreme i11

### ADC
ADC is currently not working due to kernel regression (future kernel releases will fix the issue).
 
### i225IT Ethernet controller
The latest NVM for i225IT Ethernet controller is not working in the Ubuntu Linux image available from our Evaluation kit, due to the bug highlighted here [here](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/1945178) for more info. A fix has been released in an updated kernel version, please update it to enable the i225IT Ethernet controller.

`sudo apt update`

`sudo apt dist-upgrade`
