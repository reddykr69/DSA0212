import cv2
import numpy as np

# Read image
img = cv2.imread('image1.png')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 1: Blur the image
blur = cv2.GaussianBlur(gray, (5,5), 0)

# Step 2: Create mask
mask = gray - blur

# High-Boost factor A (>1)
A = 1.7   # You can change A for strong sharpening

# Step 3: Apply High-Boost filter
high_boost = gray + (A - 1) * mask
high_boost = np.clip(high_boost, 0, 255).astype(np.uint8)

# Display results
cv2.imshow("Original", gray)
cv2.imshow("Blurred", blur)
cv2.imshow("High-Boost Sharpened", high_boost)
cv2.waitKey(0)
cv2.destroyAllWindows()
