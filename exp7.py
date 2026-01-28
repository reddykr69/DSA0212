import cv2
import numpy as np

img = cv2.imread("image1.png")
rows, cols = img.shape[:2]

# Source points
src_pts = np.float32([[50, 50], [200, 50], [50, 200]])

# Destination points (move points to new positions)
dst_pts = np.float32([[70, 100], [220, 80], [100, 250]])

# Affine matrix
M = cv2.getAffineTransform(src_pts, dst_pts)

# Apply affine transformation
affine_img = cv2.warpAffine(img, M, (cols, rows))

cv2.imshow("Original", img)
cv2.imshow("Affine Transformed Image", affine_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
