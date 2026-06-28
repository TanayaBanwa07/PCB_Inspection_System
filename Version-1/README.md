# PCB Inspection System - Version 1

## Overview

Version 1 is the first working prototype of the PCB Inspection System.

The objective of this version was to develop a simple image comparison tool capable of identifying differences between a reference PCB image and a test PCB image using a grid-based comparison approach.

This version focuses mainly on implementing the core comparison logic.

---

## Features

- Load Reference PCB Image
- Load Test PCB Image
- Grid-based image comparison
- Match percentage calculation
- Mismatch percentage calculation
- Color-coded inspection result
- Simple graphical user interface
- Save comparison results
- Generate a basic inspection report

---

## Working

1. Load the reference PCB image.
2. Load the test PCB image.
3. Divide both images into equal-sized grids.
4. Compare each grid using pixel intensity differences.
5. Highlight matching grids in green.
6. Highlight mismatching grids in red.
7. Display the overall match and mismatch percentages.

---

## Technologies Used

- Python
- OpenCV
- Tkinter
- NumPy
- Pillow

---

## Folder Contents

```
Version-1
│
├── Source_Code
├── Sample_Images
├── Screenshots
├── Report
└── README.md
```

---

## Limitations

- Sensitive to image alignment.
- Small shifts may produce incorrect mismatches.
- Entire grid is marked even if only a small defect exists.
- No zoom functionality.

---

## Future Improvements

- Better user interface
- Improved result visualization
- Automatic save location
- Interactive inspection tools

---

## Status

Completed