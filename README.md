# AI-Powered Waste Sorter

## Project Overview

This repository contains the software and model for a smart bin that automatically sorts household waste. The project uses a Raspberry Pi 4, a webcam, and a custom-trained YOLOv5 model to classify items as either `BIODEGRADABLE` or `NON-BIODEGRADABLE` and then uses a servo motor to direct the item into the correct compartment.

!

---

## Key Features

-   **Real-Time Object Detection:** Uses a lightweight YOLOv5 model (`.tflite`) to classify objects in real-time directly on the Raspberry Pi.
-   **Automated Physical Sorting:** A high-torque servo motor physically directs waste based on the AI's classification.
-   **User Feedback System:** An I2C LCD screen provides real-time status updates (e.g., "System Ready," "Analyzing...", "Sorting...").
-   **Sensor-Triggered Operation:** An IR sensor automatically detects when an item has been placed in the sorter, triggering the classification process.
-   **Standalone Operation:** The final script is designed to run automatically on boot, turning the device into a standalone appliance.

---

## Hardware Components

-   **Computer:** Raspberry Pi 4 Model B (4GB)
-   **Camera:** Logitech C270 Webcam
-   **Servo Motor:** MG996R High-Torque Servo
-   **Sensor:** IR Infrared Obstacle Sensor
-   **Display:** 16x2 I2C LCD Module
-   **Power:**
    -   Official Raspberry Pi 4 Power Supply
    -   Separate 5V 2A Power Supply for the servo motor
-   **Prototyping:** Breadboard and Jumper Wires

---

## Software & Dependencies

-   **Operating System:** Raspberry Pi OS (Legacy, 32-bit)
-   **Language:** Python 3
-   **Core Libraries:**
    -   `tflite-runtime`
    -   `OpenCV`
    -   `NumPy` (<2.0)
    -   `RPi.GPIO`
    -   `RPLCD`

---

## Setup & Installation

1.  **Clone the Repository:**
    ```bash
    git clone <your-repository-url>
    cd <your-repository-name>
    ```

2.  **Install System Dependencies:**
    ```bash
    sudo apt-get update
    sudo apt-get install python3-opencv libatlas-base-dev
    ```

3.  **Install Python Libraries:**
    ```bash
    pip3 install tflite-runtime "numpy<2" RPLCD
    ```

---

## Usage

1.  Ensure all hardware is connected according to the circuit diagram.
2.  Power on the Raspberry Pi and the separate servo power supply.
3.  The main script (`sorter.py`) will run automatically on boot (if configured as a service).
4.  Place an item in front of the IR sensor to begin the sorting process.

---

## AI Model

The project uses a custom-trained YOLOv5 model converted to the TensorFlow Lite (`.tflite`) format for high-speed performance on the Raspberry Pi. The model is trained on a diverse dataset to classify objects into two main categories: `BIODEGRADABLE` and `NON-BIODEGRADABLE`.
