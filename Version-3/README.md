# PCB Inspection System - Version 3

## Overview

Version 3 represents a significant improvement over the previous versions by introducing interactive inspection features and a more refined interface.

The main objective of this version is to make defect inspection easier by allowing users to closely examine PCB regions using synchronized zoom and multiple result views.

---

## New Features

Compared to Version 2, this version introduces:

- Interactive zoom
- Hover-based synchronized inspection
- Clean Result View
- Grid Result View
- Improved image display
- Better folder organization
- Enhanced report generation
- Improved project structure

---

## Features

- Load Reference PCB
- Load Test PCB
- Grid-based comparison
- Match and mismatch calculation
- Interactive zoom
- Hover synchronization
- Clean inspection result
- Grid inspection result
- Save multiple output images
- Automatic inspection report

---

## Working

After loading both PCB images, the application performs a grid-based comparison.

Two result views are generated:

- Grid View showing comparison with grid overlays.
- Clean View showing highlighted defective regions.

Users can hover over the clean view to inspect corresponding regions in both images using synchronized zoom.

All inspection images and reports can be saved into a dedicated project folder.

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
Version-3
│
├── Source_Code
├── Sample_Images
├── Screenshots
├── Report
└── README.md
```

---

## Improvements Over Version 2

- Interactive zoom
- Synchronized image navigation
- Better visualization
- Separate Grid View and Clean View
- Better user experience
- Organized output structure

---

## Current Limitations

- Images still require similar alignment.
- Grid comparison may not precisely localize very small defects.
- Comparison relies on pixel intensity differences.

---

## Future Scope

Future versions may include:

- Image alignment using feature matching
- Edge-based PCB inspection
- Automatic defect localization
- Missing component detection
- AI-based PCB defect classification
- Adjustable sensitivity
- Export reports as PDF

---

## Status

Completed