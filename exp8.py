import cv2
import numpy as np

# Read image
img = cv2.imread('image3.png')

# Source and Destination Points
src = np.float32([[50, 50], [250, 50], [50, 250], [250, 250]])
dst = np.float32([[0, 0], [300, 0], [0, 300], [300, 300]])

# Perspective Transform
M = cv2.getPerspectiveTransform(src, dst)
output = cv2.warpPerspective(img, M, (300, 300))

# Display
cv2.imshow("Original", img)
cv2.imshow("Perspective Output", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
