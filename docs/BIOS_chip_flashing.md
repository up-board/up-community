# BIOS chip flashing

> _**Warning:** The procedure described below is a risky operation reserved for people that know what they are doing. Do it only if you're really sure and you've tried every other method._
***

If the board becomes unusable due to a bad BIOS upgrade (e.g. if the wrong BIOS image was used, or if the flashing step was interrupted), and you cannot re-flash it with the regular bios update the BIOS chip can still be re-flashed with an EEPROM programmer with the correct image.

This document is a guide for a known working re-flashing procedure.

## Requirements
* BIOS image file for the UP board (available from the [Downloads section](https://downloads.up-community.org/)<br>This image is exactly <tt>8388608</tt> bytes in size. In UP board BIOS update releases, it is a <tt>.bin</tt> file.
* SPI programmer<br>The [Dediprog SF-100](http://www.dediprog.com/pd/spi-flash-solution/sf100) is known to work, but any SPI programmer should do.
* [SOIC-8](https://en.wikipedia.org/wiki/Small_Outline_Integrated_Circuit) test clip
* [flashrom](https://www.flashrom.org/) (version <tt>0.9.9</tt> or newer for Dediprog support)

## Procedure
1. First, shut down the board and unplug any sources of current (DC jack, USB, and GPIO pins).

2. Locate the BIOS chip on the back of the board. It is a [https://www.winbond.com/resource-files/da00-w25q64fwc1.pdf Winbond 25Q64FW] in a SOIC-8 package.

3. Connect the test clip to your programmer, ensuring that the pins are correctly mapped to the 25Q64FW pinout.
<br>For the Dediprog SF-100, we added wiring between the pin and programmer to get this mapping:

|Clip pin|Programmer pin|
|-|-|
|1 | CS
|2 | MISO
|3 | -
|4 | GND
|5 | MOSI
|6 | CLK
|7 | -
|8 | Vcc

4. Carefully clamp the chip legs with the clip, making sure there is good contact and the clip stays in place. Pin 1 from the clip (usually marked and attached to a red cable) should match pin 1 on the chip (next to the circular mark).

5. Connect the programmer to your system. At this point, our setup looks like this:
<br>![](../images/BIOS/Up-dediprog-flashing.jpg)

6. Run flashrom as root. It's a good idea to save a copy of the current flash contents first:
<pre>$ sudo flashrom --programmer dediprog --read up-bios-backup.bin
flashrom v0.9.8-r1931 on Linux 4.4.3-1-ARCH (x86_64)
flashrom is free software, get the source code at https://flashrom.org

Calibrating delay loop... OK.
Found Winbond flash chip "W25Q64.W" (8192 kB, SPI) on dediprog.
Reading flash... done.
</pre>

If the contact with the chip is bad, or the wiring is incorrect, you may get instead:
<pre>No EEPROM/flash device found.
Note: flashrom can never write if the flash chip isn't found automatically.</pre>


7. If everything has worked correctly so far, it's time to flash the new image (let's suppose we want version <tt>UPC1BM0R</tt>):
<pre>$ sudo flashrom --programmer dediprog --write UPC1BM0R.bin
flashrom v0.9.8-r1931 on Linux 4.4.3-1-ARCH (x86_64)
flashrom is free software, get the source code at https://flashrom.org

Calibrating delay loop... OK.
Found Winbond flash chip "W25Q64.W" (8192 kB, SPI) on dediprog.
Reading old flash chip contents... done.
Erasing and writing flash chip... 
Erase/write done.
</pre>

8. Wait for all programmer activity to stop first, then release the clip.
