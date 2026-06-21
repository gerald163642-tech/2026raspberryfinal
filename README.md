# 2026raspberryfinal
Raspberry Pi Security Camera

This is a lightweight security camera server based on Python, Flask, and OpenCV, designed specifically for the Raspberry Pi. It provides real-time video streaming via a web browser and features motion detection. When abnormal movement is detected, it triggers a noticeable alert in the terminal.

Main Features:

Real-time Web Streaming: Once started, you can view the live monitor feed through a web browser on the same local network.
Motion Detection and Marking: Uses OpenCV for background image difference analysis, automatically drawing green bounding boxes around moving objects.
Terminal Alerts: Prints red alert text in the server terminal when movement is detected.
Alert Cooldown Mechanism: Built-in cooldown timer (default 10 seconds) to prevent notification spam during continuous movement.

Hardware and Environment Requirements:

Hardware: A Raspberry Pi board and a compatible Camera Module.
Operating System: A newer Raspberry Pi OS (Bullseye or Bookworm) is recommended, as the project uses the Picamera2 library which is based on libcamera.

Installation Dependencies:

Before running the program, you need to install the required Python libraries and system packages. Open your Raspberry Pi terminal and run the following commands:

Install system-level Picamera2 and OpenCV dependencies:
sudo apt update
sudo apt install python3-picamera2 libgl1-mesa-glx

Install Python packages using pip:
pip install Flask opencv-python
(Note: If your Raspberry Pi environment enforces virtual environments, please create one first, or use the --break-system-packages flag depending on your system setup.)

Usage Instructions:

Connect the camera module to the Raspberry Pi correctly and ensure the camera feature is enabled in the system.

Place watch.py in any directory on your Raspberry Pi.

Run the script in the terminal by typing: python watch.py

After the terminal shows a successful startup message, please keep the camera view clear of moving objects for 2 to 3 seconds. The program needs this time to establish the initial background baseline.

Open a browser on your computer or phone and enter the URL displayed in the terminal: http://:5000 (For example: http://192.168.1.100:5000)

Advanced Settings (Can be modified in the code):

If you want to adjust the sensitivity or notification frequency, open watch.py with a text editor and change the following values:

Modify Cooldown Time: Find "COOLDOWN_SECONDS = 10". Increase or decrease this number to adjust the interval between two alerts (in seconds).
Adjust Motion Detection Sensitivity: Find the line "if cv2.contourArea(c) < 3000:".
Increase 3000 to filter out smaller moving objects (e.g., only detect humans, ignoring flying insects or small pets).
Decrease 3000 to make the system more sensitive to small movements.
