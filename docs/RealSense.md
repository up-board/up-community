# RealSense

> ![](../images/realsense/450px-Realsense-capture.png)<br>
> Capture from a RealSense camera (color, infrareds and depth composition)

[Intel RealSense](http://www.intel.com/content/www/us/en/architecture-and-technology/realsense-overview.html) is a series of depth-sensing cameras. RealSense technology combines a classical camera with infrared emitters and sensors, which allows perceiving depth in the vision field, as well as tracking movement and gestures in 3D space. These cameras are available in both short-range (user-facing) and long-range (rear-facing) variants as part of specific laptops, tablets, convertibles, and all-in-one devices.

The [ubilinux](ubilinux.md) kernel comes pre-patched to support RealSense-specific video formats.

## librealsense 
An open-source, multi-platform capture driver called [librealsense](https://github.com/IntelRealSense/librealsense) is available on GitHub.

### Installation 
Please ensure first that you are running the latest ubilinux kernel:

<code>sudo apt update && sudo apt full-upgrade</code>

After a successful upgrade and reboot, follow these steps:

* Clone the <tt>librealsense</tt> repository:
  * <code>git clone https://github.com/IntelRealSense/librealsense.git</code>

* Install all dependencies:
  * <code>sudo apt-get install g++ pkg-config libusb-1.0-0-dev libglfw3-dev libxrandr-dev libxi-dev</code>
   * **Note**: <code>libglfw3-dev libxrandr-dev libxi-dev</code> are only needed if you want to build the examples as well.''

* Within the <tt>librealsense</tt> directory, build and install the library and examples:
  * <code>make && sudo make install</code>
    * **Note**: if you only want to build the library, use: <code>make library && sudo make install</code>''

The library should now be installed. To verify, you can now plug your camera and run one of the provided sample applications from the same directory:

<code>bin/cpp-pointcloud</code>

You should now see a capture of only the objects that are within a certain depth range, as in this example:

![](../images/realsense/Realsense-pointcloud.png)

## Integration with processing software 
### Robot Operating System (ROS)
ROS packages for the RealSense cameras are available at https://github.com/intel-ros/realsense
