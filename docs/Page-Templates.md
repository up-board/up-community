# Page templates

Layouts used by the UP wiki, so that new pages look and behave like the existing ones.

## Product page

Every board has one setup guide page, named after the board (for example `UP-Xtreme-i11`). Copy the skeleton below, replace the `<...>` placeholders and delete the lines that do not apply.

```markdown
> **Quick reference** · Platform: <Intel codename> · Longevity: <year, if known> · [Hardware catalogue](https://github.com/up-board/up-community/wiki/Hardware#up-products) · [Hardware specification](https://github.com/up-board/up-community/wiki/<page>) · [Pinout (Linux)](https://github.com/up-board/up-community/wiki/<page>) · [I/O Matrix Overview](https://github.com/up-board/up-community/wiki/IO_Matrix_Overview)

# Introduction

This page is for [<Board> based products](<link to the product page on up-board.org>)

Compatibility List:
* <Board> Edge
* <Board> Board

## Hardware Specifications

* <Processor family> (formerly <codename>)
* <Graphics>
* Up to <memory>
* Up to <storage>
* 40Pin Header

[Full Specifications](<link to the TechSpecs section on up-board.org>) are available on up-board.org website.

## Pinout

This board includes a standard 40pin header as most of our UP series platforms.

More information can be found here: [40Pin Header](https://github.com/up-board/up-community/wiki/40Pin-Header)

## Extra Features

To check a summary of the I/O features for this board this is a [I/O Matrix Overview](https://github.com/up-board/up-community/wiki/IO_Matrix_Overview)

## Hardware Setup

To get started with the <Board>, you will need the following:
* Monitor
* HDMI cable (or another video cable with a HDMI adapter)
* USB keyboard and mouse
* PSU: <link to the PSU in the shop>

## Software Setup Guides

### Operating System

* [Ubuntu 24.04](https://github.com/up-board/up-community/wiki/Ubuntu-2404-LTS-GSG)
* [Ubuntu 22.04 (for reference)](https://github.com/up-board/up-community/wiki/Ubuntu-2204-LTS-GSG)   
* [Yocto Project](https://github.com/up-board/up-community/wiki/Yocto-GSG)
* [Windows](https://github.com/up-board/up-community/wiki/Windows-GSG)

Back to the [Hardware catalogue](https://github.com/up-board/up-community/wiki/Hardware#up-products)
```

After creating a page, add the board to the tables on the [Hardware catalogue](Hardware.md#up-products). The *Platform* codename is taken from the "formerly ..." text of the Hardware Specifications section.

## Archiving a page

Pages that are no longer maintained are **not deleted or renamed**, so existing links keep working.

1. Put this banner at the very top of the page (adapt the reason):

   ```markdown
   > **Archived page.** This page covers <reason>. It is kept for reference only and may be out of date. See the [Archive](https://github.com/up-board/up-community/wiki/Archive) for the full list.
   ```
2. Add the page to the matching group on the [Archive](Archive.md) page.
3. Remove it from the menus and hub pages (sidebar, Hardware, Software, Firmware, HAT hub).

## Conventions

* Start each page with a level-1 heading and use `##` and `###` below it.
* Link to other wiki pages with `[text](https://github.com/up-board/up-community/wiki/Page_Name)`; use the exact file name of the page.
* Put wiki images in the `images` folder of the [up-community repository](https://github.com/up-board/up-community) and reference them from there.
