import cv2
import numpy as np

# Read Image
img = cv2.imread("image3.png")

# Four points in the original image
src_points = np.float32([[50, 50], [300, 50], [50, 300], [300, 300]])

# Four points in the desired output
dst_points = np.float32([[10, 100], [280, 80], [50, 320], [300, 300]])

# Compute Homography
H, _ = cv2.findHomography(src_points, dst_points)

# Apply Transformation
height, width = img.shape[:2]
output = cv2.warpPerspective(img, H, (width, height))

# Display results
cv2.imshow("Original Image", img)
cv2.imshow("Homography Output", output)

cv2.waitKey(0)
cv2.destroyAllWindows()
