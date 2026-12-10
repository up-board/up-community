# BIOS chip flashing on UP Squared

> _**Warning:** The procedure described below is a risky operation reserved for people that know what they are doing. Do it only if you're really sure and you've tried every other method._

***

If the board becomes unusable due to a bad BIOS upgrade (e.g. if the wrong BIOS image was used, or if the flashing step was interrupted), and you cannot re-flash it with the regular bios update the BIOS chip can still be re-flashed with an EEPROM programmer with the correct image.

This document is a guide for a known working re-flashing procedure.

## Requirements
* BIOS image file for the UP Squared (available from [here](https://downloads.up-community.org/categories/)<br>This image is exactly <tt>8388608</tt> bytes in size. In UP Squared BIOS update releases, it is a <tt>.bin</tt> file.
* SPI programmer<br>The [Dediprog SF-100](http://www.dediprog.com/pd/spi-flash-solution/sf100) is known to work, but any SPI programmer should do.
* [flashrom](https://www.flashrom.org/) (version <tt>0.9.9</tt> or newer for Dediprog support)

## Procedure
1. First, make sure you have made a custom cable to connect SF100 and UP Squared CN22 connector.

![](../images/BIOS/BIOS_cable.png)


2. Connect SF100 and UP Squared.

![](../images/BIOS/BIOS_1.png)

3. Execute the program “DediProg Engineering”.

![](../images/BIOS/BIOS2.png)

4. Click Detect. Check the IC name and click ok.

![](../images/BIOS/Bios3.png)

5. If Memory List is empty, please check the connectivity between UP Square and SF100.

![](../images/BIOS/BIOS4.png)

6. Click File icon and click Find to select bin file.

![](../images/BIOS/BIOS5.png)

7. Select target bin file and click Open.

![](../images/BIOS/BIOS6.png)

8. Click OK.

![](../images/BIOS/BIOS7.png)

9. You can see .bin file is loaded.Then click Batch.

![](../images/BIOS/BIOS8.png)

10. After click batch.it will start flashing BIOS.

![](../images/BIOS/BIOS9.png)

11. Flashing BIOS done.

![](../images/BIOS/BIOS10.png)
