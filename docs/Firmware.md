# Intel UEFI

## Official UEFI BIOS

The Official BIOS releases for the UP SBCs are available here: [UP Community Downloads](https://downloads.up-community.org)


## UEFI BIOS History 

* [UP Squared BIOS History](UP_Squared_BIOS_History.md)

## UEFI BIOS updates

***

> **Warning:** Updating the bios is a risky operation. Do it only if you're sure about what you're doing!

***
_**Note**: for the best compatibility, UEFI BIOS upgrades should generally be performed along with OS upgrades._

So be sure to install an OS on the board and to update it before doing the BIOS flashing procedure below.

In the case of [ubilinux](ubilinux.md), after installing you can run:
```
 sudo apt update && sudo apt full-upgrade
```
### Material Needed 
* a PC/ Mac to create the USB disk
* an empty USB drive

### Procedure 
* Download the appropriate bios update for your board [UP Community Downloads](https://downloads.up-community.org)
* Put the empty USB Pendrive in your pc.
* Format it to FAT32.
* Decompress the bios zip file into the formatted drive. At the end of those step you should have a USB drive similar to this:

![](../images/BIOS/600px-Bios_usb_up2.png) ![](../images/BIOS/765px-Bios_usb_up.png)

* Attach the USB disk to the board and a USB keyboard and power it on.
* During boot, hit **F7** on the USB keyboard to enter the UEFI BIOS boot menu.
* Navigate through the following menus and select (check also that your USB drive is shown):
  * UP Board:    <code>CRB Setup > CRB Save & Exit > Launch EFI Shell from filesystem device</code>
  * UP Squared:  <code>UEFI: Built in EFI Shell</code>

![](../images/BIOS/Bios_efi0.png)

* Press **Esc** to enter the shell. After that you should see output similar to the following:
![](../images/BIOS/Bios_efi1.png)

* Please take note of which filesystem number (<tt>fs*</tt>) your USB drive is mapped to. In this example, it's <tt>fs1</tt>.
* Switch to that filesystem by entering it with a leading colon. In this case:
  * <code>fs1:</code>
* Navigate to the path where you decompressed the update (the cd and ls commands are available here, as if in a Unix shell).
![](../images/BIOS/Bios_efi3.png)

* Run the following command:
<code>GO.nsh</code>

***

> **Warning:** The bios update procedure will take some time to complete: don't interrupt the procedure until the board reboot itself in the operating system.
***


* If the utility does not automatically reboot your device, you can restart your board with:
  * <code>reset</code>

_Note: if after pressing **F7** the BIOS asks for a password, simply press **Enter** to go to the next screen._

_Note: if on the first BIOS Menu or in the UEFI shell your USB drive is not shown probably the USB is corrupted. Please try it again with a new USB drive._

### Engineering BIOS password 
To avoid accidentally bricking the board by changing certain advanced BIOS parameters ("CRB" settings), these have been hidden behind an admin password.

***

> **Warning:** By changing settings in CRB BIOS menus, users risk bricking the board, and _will not_ be able to claim the warranty in this case.
***

> If you agree to the above, here is the password: <samp>**upassw0rd**</samp>

### BIOS chip hardware flashing for UP board 
If the board is unusable and the regular update procedure can't be applied, the board may be recoverable by directly flashing the BIOS chip with an SPI EEPROM programmer. See [BIOS chip flashing](BIOS_chip_flashing.md) for instruction.

### BIOS chip hardware flashing for UP Squared 
If the board is unusable and the regular update procedure can't be applied, the board may be recoverable by directly flashing the BIOS chip with an SPI EEPROM programmer. See [BIOS chip flashing on UP Squared](BIOS_chip_flashing_on_UP_Squared.md) for instruction.


## OpenSource UEFI BIOS

Intel made available the Open Source UEFI BIOS with support for UP2.
You can find more information and all the necessary instructions from this link: [Open Source Firmware UP2](https://firmware.intel.com/projects/IntelAtomProcessorE3900)

Coreboot added support for UP Squared, more information can be found from this link: [Coreboot on UP Squared](https://doc.coreboot.org/mainboard/up/squared/index.html)
