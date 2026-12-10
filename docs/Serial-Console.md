The UP board can be controlled without a monitor or input peripherals (_headless_ setup) but through a serial connection to a host machine. Various hardware ports can be enabled for this serial console. The following sections document the procedure for each of them.

# 10-pin connector CN7 (UART0)
> ![](../images/serialconsole/300px-Up-drawing-highlight-cn7.png) 
> <br> Location of 10-pin connector CN7 on the UP board, highlighted in blue

> ![](../images/serialconsole/300px-10-pin-adapter.png)
> <br>CN7 adapter to serial + USB2.0. Find it at [UP shop](https://up-shop.org/up-peripherals/110-usb-20-pin-header-cable.html)

> ![](../images/serialconsole/300px-FTDI_Cable.jpg)
> <br> FTDI (serial to USB) cable

The `UART0` interface can be found in pins 9 and 10 on 10-pin connector <tt>CN7</tt>.



It is enabled as a debug terminal as early as the BIOS stage.

To use it, connect your serial cable to the UP and configure the serial client (such as <tt>minicom</tt> or <tt>picocom</tt>, included with [ubilinux](ubilinux.md), or <tt>putty</tt>, for Windows) on your host with these parameters:

* Speed: 115200 bps
* Data bits: 8
* Parity bit: no
* Stop bits: 1
* Hardware flow control: no

`Tips: The port name is Communications Port (COM1) in Windows 10`

## Required parts
* 10-pin wafer box connector cable (one such adapter is available from the [UP shop](https://up-shop.org/up-peripherals/110-usb-20-pin-header-cable.html ))
* 3.3V Serial cable (for example, an FTDI cable)
* Depending on the type of serial cable: jumper wires

## Using the provided adapter
The adapter from the [UP shop](http://up-shop.org/up-board-chassis-peripherals/55-usb-20-pin-header-cable.html) brings three connectors out of <tt>CN7</tt>:

<table class="wikitable">
<tr>
<th><tt>CN7</tt> pin
</th>
<th>Description
</th>
<th>Group
</th>
<th>Adapter connector
</th></tr>
<tr>
<td>1    </td>
<td> <tt>USB_VCC</tt> </td>
<td rowspan="4"> <tt>USB 1</tt> </td>
<td rowspan="4"> USB 2.0 plug
</td></tr>
<tr>
<td>2    </td>
<td> <tt>USB_HSIC_P3_D-</tt>
</td></tr>
<tr>
<td>3    </td>
<td> <tt>USB_HSIC_P3_D+</tt>
</td></tr>
<tr>
<td>4    </td>
<td> <tt>GND</tt>
</td></tr>
<tr>
<td>5    </td>
<td> <tt>USB_VCC</tt> </td>
<td rowspan="4"> <tt>USB 1</tt> </td>
<td rowspan="4"> USB 2.0 plug
</td></tr>
<tr>
<td>6    </td>
<td> <tt>USB_HSIC_P3_D-</tt>
</td></tr>
<tr>
<td>7    </td>
<td> <tt>USB_HSIC_P3_D+</tt>
</td></tr>
<tr>
<td>8    </td>
<td> <tt>GND</tt>
</td></tr>
<tr>
<td>9    </td>
<td> <tt>UART0_RXD</tt> </td>
<td rowspan="3"> <tt>UART0</tt> </td>
<td> 3-pin: pin 2 <img src="../images/serialconsole/75px-Wire_red.png" alt="" ></img>
</td></tr>
<tr>
<td>10   </td>
<td> <tt>UART0_TXD</tt>                               </td>
<td> 3-pin: pin 1 <img src="../images/serialconsole/75px-Wire_white.png" alt="" ></img> (with ▲ mark)
</td></tr>
<tr>
<td>4, 8 </td>
<td> <tt>GND</tt>                                     </td>
<td> 3-pin: pin 3 <img src="../images/serialconsole/75px-Wire_black.png" alt="" ></img>
</td></tr></table>

For serial console usage, the 3-pin connector can then be brought to some other kind of serial cable (for instance, using jumper wires).

For a FTDI cable, for example, the mapping should be:

<table class="wikitable">
<tr>
<th>3-pin
</th>
<th>FTDI
</th></tr>
<tr>
<td> 1 <img src="../images/serialconsole/75px-Wire_white.png" alt="" ></img> </td>
<td> <img src="../images/serialconsole/75px-Wire_yellow.png" alt="" ></img> 5
</td></tr>
<tr>
<td> 2 <img src="../images/serialconsole/75px-Wire_red.png" alt="" ></img>   </td>
<td> <img src="../images/serialconsole/75px-Wire_orange.png" alt="" ></img> 4
</td></tr>
<tr>
<td> 3 <img src="../images/serialconsole/75px-Wire_black.png" alt="" ></img> </td>
<td> <img src="../images/serialconsole/75px-Wire_black.png" alt="" ></img> 1
</td></tr>
</table>

## BIOS menu access
You can get to the BIOS menu by pressing <code>Esc</code> on your client after booting the board.

## ubilinux
By default, [ubilinux](ubilinux.md) allows using <tt>UART0</tt> as an interface from installation time to installed system.

To install ubilinux through the serial console:

* Configure the terminal as shown above before booting the installation media.
* On the GRUB menu that appears, pick the <code>Install (serial console)</code> entry.

After installation, a TTY is always available on <tt>UART0</tt>, no matter how you installed the system in the first place.

## Ubuntu
To enable the serial console on Ubuntu, first configure GRUB:
<br><br>
`$ sudoedit /etc/default/grub`
<br>
Remove the options: quiet splash
<br>
` $ sudo mkdir /etc/default/grub.d`
<br>
`$ sudoedit /etc/default/grub.d/serial.cfg`

Note: in the below configurations, use ttyS5 (instead of ttyS4) if using UP Xtreme, use ttyS0 (instead of ttyS4) if using upboard
<br><br>
On that file, add the following config:
<br><br>
` GRUB_CMDLINE_LINUX="$GRUB_CMDLINE_LINUX console=tty0 console=ttyS4,115200n8"`
<br> `GRUB_TERMINAL_INPUT="console serial"`
<br>`GRUB_TERMINAL_OUTPUT="gfxterm serial"`
<br> `GRUB_SERIAL_COMMAND="serial --unit=0 --speed=115200"`

If you are working on **Ubuntu 18.04 LTS**, you should use the next configuration:<br><br>
` GRUB_CMDLINE_LINUX="console=tty1 console=ttyS4,115200n8"`
<br> `GRUB_TERMINAL_INPUT="console serial"`
<br> `GRUB_TERMINAL_OUTPUT="gfxterm serial"`
<br> `GRUB_SERIAL_COMMAND="serial --unit=0 --speed=115200 --stop=1"`

To finish this step, run <code>update-grub</code>.

### ttyS4 - getty (allows console login)

Using ttyS4 with Upstart to get a login console.

On Ubuntu 16.04 (Xenial) and 18.04 (Bionic), if you also need a terminal on the serial TTY (which is probably the case), Upstart must be configured to start one. 
<br><br>
Run sudo /etc/init/ttyS4.conf and add this config:<br><br>
` sudo systemctl enable getty@ttyS4`
<br> `sudo reboot`

## 40-pin GPIO header (UART1)
_Notes_

* BIOS menus are not available through this interface by default.
* Detailed instructions will be added here. For now, see: [Pinout_UART](Pinout.md#uart)

### Required parts
* Serial cable (for example, an FTDI cable)
* Jumper cables for the GPIO pins may be needed

## USB3.0 OTG port in device mode
> ![](../images/serialconsole/450px-Usb-3.0-male-a-to-micro-b.png)`
> USB 3.0 device mode (Type-A to Micro-B) cable`

### UP

It is also possible to use the USB3.0 OTG port as an interface for the serial console.
To enable this feature, ensure that these BIOS settings are in place:
<br><br>
` Chipset > South Bridge > Default DRD Config: DeviceMode`
<br> `Chipset > South Bridge > USB OTG Support: PCI mode`

This switches the OTG port role from host mode to device mode.

### UP Squared
The functionality should work out of the box from BIOS version 2.1.
No bios settings modifications are needed.

#### g-serial device 
If you want to use your UP2 board as a serial device, first you must load the g-serial module:<br><br>
` sudo modprobe g_serial `

You could check a new device was created:
<br><br>
` ls /dev/ttyG*`

Then, just enable the device and check the board is ready:
<br><br>
` sudo systemctl enable getty@ttyGS0`
<br> `sudo systemctl start getty@ttyGS0`
<br>`dmesg | tail`

#### Storage device
For Linux UP2 devices, you will need to create your own disk partition and enable the g_mass_storage module:
<br>`dd if=/dev/zero of=usb-up2.img bs=1M count=400`
<br>`parted -s usb-up2.img mklabel msdos` 
<br>`parted -s usb-up2.img mkpart primary fat32 0 100%`

Optionally enable it for EFI
<br>`parted -s usb-up2.img set 1 boot on`
<br>`parted -s usb-up2.img set 1 esp on`

Then
<br>`dev=$(sudo losetup -f --show usb-up2.img)`
<br>`sudo partprobe ${dev}`
<br>`sudo mkdosfs ${dev}p1`

Optionally mount and play with your new file system
<br>`mkdir -p tmpmnt`
<br>`sudo mount ${dev}p1 tmpmnt`

add or modify files in the partition if needed

<br>`# Unmount`
<br>`sudo umount tmpmnt`

Enable Mass Storage
<br>`sudo modprobe g_mass_storage file=usb-up2.img stall=0`

Connect UP Squared via OTG to Windows/Linux Host
The Host should now detect the UP Squared as device and mount the partition created above.

Cleanup
<br>`sudo losetup -d ${dev}`

### Required parts
* Device mode USB3.0 cable

### ubilinux
Once the BIOS is correctly configured, you can follow these steps to test USB3.0 serial console:

* Plug the device end of the cable to the UP board and boot the board.
* Execute<br><br>
`$ sudo modprobe g_serial` <br>
`$ sudo systemctl start getty@ttyGS0`

* Plug the host end of the cable to your host and look for a new TTY device entry in <tt>/dev</tt> (for example, <tt>/dev/ttyACM0</tt>).

You should now be able to access a TTY from your host device:
<br><br>
` $ sudo picocom /dev/ttyACM0`
