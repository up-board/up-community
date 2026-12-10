# Enable Swap on ubilinux

> **Archived page.** This page covers software, an operating system or documentation that is no longer supported or maintained. It is kept for reference only and may be out of date. See the [Archive](Archive.md) for the full list.

The ubilinux™ installer does not enable Swap by default as it is not recommended to use with Flash memory chips (eMMC, SDcard, SSD).

If you still need to use Swap for a specific reason, you can still enable using a simple procedure as the one described on this page where we are going to enable a 1GB Swap file.

From the ubilinux desktop, open a terminal window and type the following steps:

<code>sudo dd if=/dev/zero of=/swapfile bs=1G count=1</code>

<code>sudo chmod 600 /swapfile</code>

<code>sudo mkswap /swapfile</code>

<code>sudo swapon /swapfile</code>

To verify that your Swap is enabled you can use the command free or

<code>sudo swapon -s </code>


To make the Swap file available at boot edit <code>/etc/fstab</code> to include the following entry:

<code>/swapfile swap swap defaults 0 0</code>

Save and close and reboot your system to verify that the Swap file is enabled at boot.
