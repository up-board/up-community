# Wireless

_This page contains information related to WiFi adapters on the UP (known working devices and any needed configuration steps)._
***

## Verified devices
* TP-LINK TL-WN823N

## Realtek WiFi dongle issues 

Although the Realtek <tt>RTL8192CU</tt> chipset is very common (see [this list](http://elinux.org/RPi_USB_Wi-Fi_Adapters)), it still suffers from many known issues due to an unmaintained software stack.

### Patched kernel driver 

[ubilinux](ubilinux.md) bundles a script to install a [modified version](https://github.com/pvaret/rtl8192cu-fixes) of the driver which fixes some of these. This fix, as well as more information about the driver and the issue itself, can be found on [GitHub](https://github.com/pvaret/rtl8192cu-fixes).

To install it, simply run:<br><code>sudo /opt/install_rtl8192cu_fixes.sh</code>

Note that the script will automatically reboot the board once it's finished.
                                                                                
### Patched <tt>hostapd</tt> for Access Point mode 
***

This section assumes a working configuration for [hostapd](https://w1.fi/hostapd/) on a Debian-based machine. To learn how to set up and configure hostapd, see [this guide](https://learn.adafruit.com/setting-up-a-raspberry-pi-as-a-wifi-access-point/install-software#configure-access-point).

***

To use these Realtek dongles in AP mode, a [patched version](https://github.com/pritambaral/hostapd-rtl871xdrv) of <tt>hostapd</tt> is needed as well. For convenience, a pre-patched package is available in the ubilinux package repository:

<code>apt-get install hostapd-rtl871xdrv</code>

If the unpatched Debian <code>hostapd</code> package was installed before, this will transparently replace it. Only one further change is needed on the hostapd configuration file. Find the line starting by <code>driver=...</code>, and modify it (or add it if not found) so that it reads:

<code>driver=rtl871xdrv</code>

hostapd should now work, after (re)starting the service.


## Intel® Wireless-AC 9260
If you use AC9260 on APL platform, you need to adjust the BIOS settings to be recognized.
Please adjust the following two points to be recognized:

<tt>BIOS -> CRB Setup -> CRB Chipset -> South Closter Configuration -> PCI Express Configuration -> PCI Express Root Port 1 -> PCIe Speed</tt> => Change to Gen2.

<tt>BIOS -> CRB Setup -> CRB Chipset -> South Closter Configuration -> PCI Express Configuration -> PCI Express Root Port 1 -> PCIe Selectable De-em</tt> => Change to Disable.

For UP Squared, please select <tt>PCI Express Root Port 6</tt>

For UP 4000, please select <tt>PCI Express Root Port 1</tt>
