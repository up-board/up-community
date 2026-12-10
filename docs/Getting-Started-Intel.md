# Getting started with Intel-based UP boards

This guide applies to the UP boards with Intel processors (UP Board series, UP Squared, UP Nexus and UP Xtreme) and to the Intel-based AI dev kits. What you need in general is on the [Setup](Setup.md) page; this page adds the Intel-specific steps.

## 1. Find your board

Every board has a setup page with its specifications, hardware setup and operating system installation. Start at the [Overview UP Board Series](Hardware.md#up-products) or go straight to your series:

* **UP Board:** [UP 4000](UP-4000.md) · [UP 7000](UP-7000.md) · [UP 710S](UP-710S.md) · [UP TWL](UP-TWL.md) · [UP WCL](UP-WCL.md)
* **UP Squared:** [UP Squared](UP-Squared.md) · [UP Squared V2](UP-Squared-V2.md) · [UP Squared 7100](UP-Squared-7100.md) · [UP Squared i12](UP-Squared-i12.md)
* **UP Nexus (formerly Squared Pro):** [UP Squared Pro](UP-Squared-Pro.md) · [UP Squared 6000](UP-Squared-6000.md) · [UP Squared Pro 7000](UP-Squared-Pro-7000.md) · [UP Squared Pro 710H](UP-Squared-Pro-710H.md) · [UP Nexus WCL](UP-Nexus-WCL.md)
* **UP Xtreme:** [UP Xtreme](UP-Xtreme.md) · [UP Xtreme i11](UP-Xtreme-i11.md) · [UP Xtreme i12](UP-Xtreme-i12.md) · [UP Xtreme i14](UP-Xtreme-i14.md) · [UP Xtreme ARL](UP-Xtreme-ARL.md) · [UP Xtreme PTL](UP-Xtreme-PTL.md)

## 2. Power supply

> Please make sure you are using the correct PSU adapter with your board. Certified PSU are available from our [shop](https://up-shop.org)

The power supply stated on each board's page (Hardware Setup section):

| Board | Power supply (power cord sold separately) |
|---|---|
| [UP 4000](UP-4000.md) | [12V5A PSU](https://up-shop.org/up-core-plus-power-supply-12vat5a.html) |
| [UP 7000](UP-7000.md) | [12V6A PSU](https://up-shop.org/up-core-plus-power-supply-12vat5a.html) |
| [UP 710S](UP-710S.md) | [12V6A PSU](https://up-shop.org/up-core-plus-power-supply-12vat5a.html) |
| [UP TWL](UP-TWL.md) | [12V6A PSU](https://up-shop.org/up-core-plus-power-supply-12vat5a.html) |
| [UP WCL](UP-WCL.md) | [12V5A PSU](https://up-shop.org/default/up-core-plus-power-supply-12vat5a.html) |
| [UP Squared](UP-Squared.md) | [5V6A PSU](https://up-shop.org/up-squared-power-supply-5vat6a.html) |
| [UP Squared V2](UP-Squared-V2.md) | [12V6A PSU](https://up-shop.org/up-core-plus-power-supply-12vat5a.html) |
| [UP Squared 7100](UP-Squared-7100.md) | [12V6A PSU](https://up-shop.org/default/12v-6a-72w-psu.html) |
| [UP Squared i12](UP-Squared-i12.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Squared Pro](UP-Squared-Pro.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Squared 6000](UP-Squared-6000.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Squared Pro 7000](UP-Squared-Pro-7000.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Squared Pro 710H](UP-Squared-Pro-710H.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Nexus WCL](UP-Nexus-WCL.md) | [12V5A PSU](https://up-shop.org/default/up-core-plus-power-supply-12vat5a.html) |
| [UP Xtreme](UP-Xtreme.md) | [19V3.42A PSU](https://up-shop.org/up-xtreme-power-supply.html) |
| [UP Xtreme i11](UP-Xtreme-i11.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Xtreme i12](UP-Xtreme-i12.md) | [12V6A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Xtreme i14](UP-Xtreme-i14.md) | [12V10A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Xtreme ARL](UP-Xtreme-ARL.md) | [12V10A PSU](https://up-shop.org/up-squared-pro-i11-psu-72w.html) or [12V8A PSU](https://up-shop.org/up-squared-pro-psu.html) |
| [UP Xtreme PTL](UP-Xtreme-PTL.md) | [20V9A PSU](https://up-shop.org/default/up-xtreme-ptl-edge-180w-psu-w-o-power-cord.html) |

## 3. Install an operating system

Most boards do not come with an operating system preinstalled (check your board's page; some kits ship with software preinstalled). Choose one:

* [Ubuntu](Ubuntu.md): [Ubuntu 24.04 LTS guide](Ubuntu-2404-LTS-GSG.md), [Ubuntu 22.04 LTS guide](Ubuntu-2204-LTS-GSG.md) (for reference)
* [Yocto Project](Yocto-GSG.md)
* [Windows](Windows-GSG.md)

More software, tools and tutorials: [Software Solutions](Software.md).

## 4. First steps

* [40Pin Header](40Pin-Header.md): GPIO, I2C, SPI, UART, PWM and how to use the peripherals
* [Serial console](Serial-Console.md): use the board without a monitor
* [Intel UEFI](Firmware.md): BIOS updates and history
* [FAQs](FAQs.md)

## Intel-based AI dev kits

The AI dev kits come with the operating system and additional software preinstalled and include the PSU in the box. Once the system is booted you can log in with the username and password given on the kit's page.

* [UP TWL AI Dev Kit](UP-TWL-AI-Dev-Kit.md)
* [UP Xtreme ARL AI Dev Kit](UP-Xtreme-ARL-AI-Dev-Kit.md)

More about AI on UP: [Intel AI Ecosystem](up-ai-ecosystem-intel.md).
