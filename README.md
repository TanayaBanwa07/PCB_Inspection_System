# PCB Inspection System

## Overview

The PCB Inspection System is a Python-based desktop application developed to compare a reference Printed Circuit Board (PCB) image with a test PCB image using computer vision techniques. The project was built as a step-by-step learning journey, beginning with a simple comparison algorithm and gradually evolving into a more user-friendly inspection tool with advanced visualization features.

The project focuses on helping users identify differences between two PCB images by dividing them into grids and highlighting matching and mismatching regions. Throughout its development, several improvements were made to the graphical user interface, report generation, image visualization, and inspection workflow.

Instead of replacing the previous versions, each version has been preserved to demonstrate the complete development process and the gradual enhancement of the application.

---

# Project Evolution

This repository contains three versions of the PCB Inspection System.

## Version 1

The first working prototype of the application.

Features include:

* Basic GUI
* Grid-based PCB comparison
* Match and mismatch calculation
* Result visualization
* Simple report generation

---

## Version 2

Improved usability and better project organization.

New additions include:

* Better graphical user interface
* Improved save functionality
* Automatic report generation
* Better status messages
* Exit confirmation
* Organized output folder

---

## Version 3

The latest version introduces interactive inspection features.

Major improvements include:

* Zoomable image viewer
* Hover-based synchronized zoom
* Grid View
* Clean View
* Improved output organization
* Better inspection workflow
* Enhanced report generation

---

# Technologies Used

* Python 3.x
* OpenCV
* Tkinter
* Pillow (PIL)
* NumPy

---

# Repository Structure

```
PCB-Inspection-System
│
├── Version-1
│   ├── Source_Code
│   ├── Sample_Images
│   ├── Screenshots
│   ├── README.md
│   └── pcb_inspection_v1.py
│
├── Version-2
│   ├── Source_Code
│   ├── Sample_Images
│   ├── Screenshots
│   ├── README.md
│   └── pcb_inspection_v2.py
│
├── Version-3
│   ├── Source_Code
│   ├── Sample_Images
│   ├── Screenshots
│   ├── README.md
│   └── pcb_inspection_v3.py
│
├── Report
│   └── PCB_Inspection_System_Report.pdf
│
├── requirements.txt
├── LICENSE
└── README.md
```

---

# Features

* Load Reference PCB Image
* Load Test PCB Image
* Grid-based Image Comparison
* Match Percentage Calculation
* Mismatch Percentage Calculation
* Color-coded Defect Visualization
* Save Inspection Results
* Automatic Inspection Report Generation
* Interactive Zoom (Version 3)
* Clean Inspection View (Version 3)
* Grid Inspection View (Version 3)

---

# Installation

Clone the repository.

```
git clone https://github.com/yourusername/PCB-Inspection-System.git
```

Move into the project directory.

```
cd PCB-Inspection-System
```

Install the required libraries.

```
pip install -r requirements.txt
```

Run any version of the project.

Example:

```
python Version-3/pcb_inspection_v3.py
```

---

# Sample Workflow

1. Load the reference PCB image.
2. Load the test PCB image.
3. Click **Compare**.
4. Observe the highlighted matching and mismatching regions.
5. Review the calculated match percentage.
6. Save the generated inspection results and report.

---

# Future Improvements

The project can be extended with several additional features such as:

* Automatic image alignment
* Edge-based PCB inspection
* Contour-based defect detection
* Missing component detection
* Missing track detection
* AI-based PCB defect classification
* Adjustable grid size
* Adjustable sensitivity
* PDF report generation
* Database integration
* Real-time camera-based inspection

---

# Learning Outcomes

This project helped in gaining practical knowledge of:

* Image Processing
* Computer Vision
* GUI Development using Tkinter
* File Handling
* OpenCV
* Software Design
* Report Generation
* Project Documentation
* Version-wise Software Development

---

# Author

**Tanaya S**

---

# License

This project is developed for educational and learning purposes. Feel free to use, modify, and improve it for academic or personal projects.
