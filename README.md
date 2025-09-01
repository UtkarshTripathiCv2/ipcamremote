# ipcamremote
Phone Camera CV Stream
Use your Android phone's camera as a live video feed for computer vision projects on your laptop using Python and OpenCV. This project provides a simple script to capture the video stream over Wi-Fi and perform a basic CV operation (grayscale conversion) in real-time.

Features
Streams live video from your Android phone to your laptop over Wi-Fi.

Uses Python and OpenCV for real-time video processing.

Includes a sample computer vision operation (grayscale conversion).

Easy to set up and modify for your own projects.

Setup Instructions
Follow these steps to get the project running.

1. On Your Phone
Download the "IP Webcam" app from the Google Play Store.

Connect your phone to the same Wi-Fi network as your laptop.

2. On Your Laptop
Make sure you have Python 3 installed.

Open your terminal or command prompt and install the necessary library using pip:

pip install opencv-python

3. Configure the Python Script
Open the IP Webcam app on your phone, scroll to the bottom, and tap "Start server".

The app will display a URL at the bottom of the camera view (e.g., http://192.168.1.5:8080).

Open the simple_camera_feed.py file.

Replace the placeholder URL with the one from your phone. Crucially, you must add /video to the end of the URL.

# Before
URL = "[http://192.168.1.5:8080/video](http://192.168.1.5:8080/video)"

# After (example with your phone's IP)
URL = "[http://192.168.1.123:8080/video](http://192.168.1.123:8080/video)"

How to Run
Once configured, navigate to the project directory in your terminal and run the script:

python simple_camera_feed.py

A window should appear showing the live, grayscale feed from your phone. Press the 'q' key while the window is active to close the stream and stop the script.

Troubleshooting
If you get an Error: Could not open video stream, check the following:

Same Network: Are your phone and laptop on the exact same Wi-Fi network? (This is the most common issue).

Correct URL: Did you type the IP address and port number correctly?

"/video" Suffix: Did you remember to add /video at the end of the URL?

Firewall: Is your laptop's firewall or antivirus software blocking the connection? Try temporarily disabling it to check.
