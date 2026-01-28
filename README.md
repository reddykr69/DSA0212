# OpenCV Experiments Repository

This repository contains various experiments demonstrating core concepts in Computer Vision (CV) using OpenCV library. Each experiment focuses on a specific CV technique or operation.

## Experiments Overview

### 1.py
**Core Concept:** Basic image reading and color space conversion.  
Demonstrates converting an RGB image to grayscale, a fundamental preprocessing step in many CV applications.

### experiment1.py
**Core Concept:** Basic image processing operations.  
Shows grayscale conversion, Gaussian blurring for noise reduction, Canny edge detection for feature extraction, and morphological operations (dilation and erosion) for shape manipulation.

### experiment2.py
**Core Concept:** Video playback manipulation.  
Demonstrates controlling video playback speed (normal, slow, fast) from a file, illustrating temporal processing in video analysis.

### experiment3.py
**Core Concept:** Real-time video processing from webcam.  
Shows live video capture with adjustable playback speeds, demonstrating real-time CV processing capabilities.

### experiment4.py
**Core Concept:** Image resizing and scaling.  
Illustrates geometric transformations for changing image dimensions while maintaining aspect ratio.

### experiment5.py
**Core Concept:** Image rotation.  
Demonstrates 90-degree rotations (clockwise and counter-clockwise) using built-in OpenCV functions.

### experiment6.py
**Core Concept:** Image translation (shifting).  
Shows how to move an image in 2D space using affine transformations.

### experiment7.py
**Core Concept:** Affine transformations.  
Demonstrates warping images using affine transformations, preserving parallel lines and ratios.

### experiment8.py
**Core Concept:** Perspective transformations.  
Shows how to correct perspective distortions using homography matrices.

### experiment9.py
**Core Concept:** Real-time perspective correction on video.  
Applies perspective transformations to live video feed from webcam.

### experiment10.py
**Core Concept:** Homography estimation.  
Demonstrates computing and applying homography transformations for image alignment.

### experiment11.py
**Core Concept:** Direct Linear Transformation (DLT) for homography.  
Shows the mathematical approach to computing homography using DLT algorithm.

### experiment12.py
**Core Concept:** Edge detection with Canny algorithm.  
Illustrates multi-stage edge detection including noise reduction and hysteresis thresholding.

### experiment13.py
**Core Concept:** Gradient-based edge detection (Sobel X).  
Demonstrates detecting horizontal edges using Sobel operator.

### experiment14.py
**Core Concept:** Gradient-based edge detection (Sobel Y).  
Shows vertical edge detection using Sobel operator.

### experiment15.py
**Core Concept:** Combined gradient edge detection.  
Combines horizontal and vertical Sobel gradients for comprehensive edge detection.

### experiment16.py
**Core Concept:** Image sharpening with Laplacian filter.  
Uses second-order derivatives for edge enhancement and sharpening.

### experiment17.py
**Core Concept:** 8-neighbor Laplacian sharpening.  
Extended Laplacian kernel for more comprehensive edge detection and sharpening.

### experiment18.py
**Core Concept:** Laplacian sharpening with positive center.  
Alternative Laplacian approach for image enhancement.

### experiment19.py
**Core Concept:** Unsharp masking.  
Classic sharpening technique using blurred version subtraction.

### experiment20.py
**Core Concept:** High-boost filtering.  
Advanced sharpening with adjustable boost factor for enhanced details.

### experiment21.py
**Core Concept:** Gradient-based sharpening.  
Uses first-order derivatives (Sobel) for edge enhancement.

### experiment22.py
**Core Concept:** Digital watermarking.  
Adding text overlays to images for copyright protection or identification.

### experiment23.py
**Core Concept:** Image cropping and region of interest (ROI) manipulation.  
Demonstrates extracting and repositioning image regions.

### experiment24.py
**Core Concept:** Boundary extraction.  
Uses Laplacian-like kernels for detecting object boundaries.

### experiment25.py
**Core Concept:** Morphological erosion.  
Removes small noise and shrinks objects in binary images.

### experiment26.py
**Core Concept:** Morphological dilation.  
Expands objects and fills small holes in binary images.

### experiment27.py
**Core Concept:** Morphological opening.  
Erosion followed by dilation to remove noise while preserving shape.

### experiment28.py
**Core Concept:** Morphological closing.  
Dilation followed by erosion to fill gaps while preserving shape.

### experiment29.py
**Core Concept:** Morphological gradient.  
Highlights object boundaries using morphological operations.

### experiment30.py
**Core Concept:** Top-hat transform.  
Extracts small bright objects and details from dark background.

### experiment31.py
**Core Concept:** Black-hat transform.  
Extracts small dark objects and details from bright background.

### experiment32.py
**Core Concept:** Feature detection and matching with ORB.  
Demonstrates keypoint detection and descriptor matching for object recognition.

### experiment33.py
**Core Concept:** Video temporal manipulation.  
Shows simultaneous forward and reverse video playback.

### experiment34.py
**Core Concept:** Face detection using Haar cascades.  
Classical machine learning approach for detecting faces in images.

### experiment35.py
**Core Concept:** Object detection in video.  
Real-time car detection using trained Haar cascade classifiers.

### experiment36.py
**Core Concept:** Region of interest (ROI) selection and cropping.  
Manual bounding box creation and image cropping.

### practice.py
**Core Concept:** (Empty file for practice exercises)

## Prerequisites
- Python 3.x
- OpenCV library (`pip install opencv-python`)
- NumPy library (`pip install numpy`)

## Usage
Run each experiment individually:
```bash
python experiment1.py
```

## Core CV Concepts Covered
- **Image Processing:** Filtering, enhancement, morphological operations
- **Geometric Transformations:** Translation, rotation, scaling, warping
- **Feature Detection:** Edges, corners, keypoints
- **Object Detection:** Face and car detection using cascades
- **Video Processing:** Real-time analysis, temporal manipulation
- **Image Enhancement:** Sharpening, noise reduction
- **Morphological Operations:** Shape analysis and manipulation
- **Feature Matching:** Descriptor-based object recognition
