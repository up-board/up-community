# GPS

GPS functionality is available when combining a 3G/LTE modem with GPS to your UP based system.

Depending on the board you might need additional components to integrate a 3G/LTE Modem.

## Introduction

This document describes testing receiving of GPS data using the Quectel EC25-E/EG25-G 4G/LTE module

## Boards 

* [UP Squared](https://up-board.org/upsquared/specifications/)

## Environment Setup 

* Connect SIM card with mobile internet or use WiFi connection for the DUT
* Insert Quectel E25-E/EG25-G module on the board

### NOTE 

GPS data can be obtained using minicom or python script

## Section 1: Using Minicom 

This test attempts to activate GNSS (Global Navigation Satellite Systems) engine present on the module and read GPS data using minicom

### Test Setup 

* DUT powered on
* [Minicom](https://help.ubuntu.com/community/Minicom) installed
* Type

<pre>sudo minicom -s</pre>
* Go to Serial port setup
* Make the following changes to the setting

<pre>Serial Device : /dev/ttyUSB2
Hardware Flow Control: No</pre>

* Save setup as dfl and then exit

#### Test case 1.0a 

Check connectivity with

<pre>AT</pre>
Turn on GNSS with

<pre>AT+QGPS=1</pre>
#### Expected result 

* Minicom console returns OK after each command

#### Test case 1.1a 

Receive GPS NMEA data

* Type

<pre>sudo minicom -s</pre>
* Go to Serial port setup and use this settings

<pre>Serial device: /dev/tty/USB1
Hardware Flow Control: No</pre>

* Save setup as dfl and exit

#### Expected result 

* Minicom console returns GPS [NMEA](https://www.gpsinformation.org/dale/nmea.htm) data

## Section 2: Using Python script 

This test attempts to activate GNSS (Global Navigation Satellite Systems) engine present on the module and read GPS data using python script
You can download the python script from [here](../scripts/gpstest.zip).

### Test Setup 

* DUT powered on

#### Test case 2.0a

* Run the python script

<pre>sudo python3 gpstest.py</pre>
#### Expected result

* Python script returns GPS [NMEA](https://www.gpsinformation.org/dale/nmea.htm) data
* You can decode the GPRMC and GPGGS NMEA sentences from this [link](https://rl.se/gprmc)

### Version 

0.1

### Author 

* _Camillus Teteh_

### Acknowledgments 

* Hat tip to anyone whose code was used
