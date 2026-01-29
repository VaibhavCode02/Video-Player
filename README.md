# 💧 Liquid Media Player

A modern, aesthetically pleasing video player built with **Python** and **PyQt5**. This project features a unique **"Liquid/Deep Ocean" theme**, utilizing advanced QSS (Qt Style Sheets) to create glassmorphism effects, 3D bubble buttons, and fluid gradients.

## ✨ Features

### 🎨 Visual Interface
* **Deep Ocean Background:** A soothing gradient simulating deep water.
* **Liquid Buttons:** Custom radial gradients on buttons to mimic 3D water droplets or bubbles.
* **Glassmorphism:** Semi-transparent control bar with blur effects and soft shadows.
* **Fluid Sliders:** Custom styled seek and volume bars that look like water streams.

### 🛠 Functionality
* **Universal Playback:** Supports common formats (`.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`).
* **Transport Controls:**
    * Play / Pause
    * Forward (skip 10s)
    * Rewind (go back 10s)
* **Speed Control:** Adjustable playback speed from **0.5x** to **2.5x**.
* **Volume & Seeking:** Real-time volume adjustment and clickable progress bar.

---

## ⚙️ Prerequisites

You need **Python 3.x** installed on your system. The player relies on the `PyQt5` library for the GUI and multimedia handling.

### Install Dependencies
Open your terminal or command prompt and run:

```bash
pip install PyQt5

Note: On Linux, you might need to install additional multimedia plugins (like libqt5multimedia5-plugins or gstreamer) if videos do not play immediately.

🚀 How to Run
Clone or Download this repository.

Navigate to the project directory.

Run the Python script:

Bash
python main.py
(Replace main.py with whatever you named the python file)

Click the "Open" button to select a video file from your computer.

📂 Project Structure
The code is contained in a single file for ease of use, but is structured into distinct logical sections:

LiquidVideoPlayer Class: The main window controller.

create_ui(): Sets up the widgets, layout, and shadows.

apply_theme(): Contains the QSS (CSS for Qt). This is where the magic happens—defining the radial gradients for the bubble buttons and the linear gradients for the background.

Logic Methods: Handles media loading, seeking, volume, and speed calculations.

🖌️ Customization Guide
Want to change the colors? Look for the apply_theme method in the code:

Change Water Color: Modify the stop points in the QMainWindow background gradient.

Change Button Bubble Effect: Tweak the qradialgradient parameters in the bubble_style variable.

Resize Buttons: Change the fixedSize parameters in the create_ui method.

📄 License
This project is open-source and free to use. Feel free to modify the theme or add new features!