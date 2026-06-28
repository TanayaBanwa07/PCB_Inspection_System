# PCB Inspection System - Version 2

## Overview

Version 2 builds upon the first version by improving the user interface and making the inspection process more convenient.

The comparison algorithm remains grid-based, but several usability features have been added to improve the overall experience.

---

## New Features

Compared to Version 1, this version introduces:

- Improved graphical user interface
- Automatic saving inside the Documents folder
- Better status notifications
- Automatic report generation
- Exit confirmation dialog
- Improved project organization
- Better error handling

---

## Features

- Load Reference Image
- Load Test Image
- Grid-based comparison
- Match and mismatch percentage
- Save all inspection images
- Generate inspection report
- Automatic output folder creation
- User-friendly interface

---

## Working

The application compares the reference PCB with the test PCB using a fixed grid size.

Each grid is analyzed individually.

If the average pixel difference exceeds the threshold, the grid is marked as defective; otherwise, it is marked as matching.

---

## Technologies Used

- Python
- OpenCV
- Tkinter
- Pillow
- NumPy

---

## Folder Contents

```
Version-2
│
├── Source_Code
├── Sample_Images
├── Screenshots
├── Report
└── README.md
```

---

## Improvements Over Version 1

- Cleaner interface
- Easier file saving
- Better user interaction
- Organized output folders
- Improved report generation

---

## Limitations

- Comparison is still grid-based.
- Images must have similar alignment.
- Small defects may affect an entire grid.

---

## Future Improvements

- Zoom support
- Interactive inspection
- Multiple result views
- Better defect localization

---

## Status

Completed