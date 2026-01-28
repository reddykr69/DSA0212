import cv2
import numpy as np

# Read image
img = cv2.imread("image2.png")

# a. Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# b. Gaussian Blur
blur = cv2.GaussianBlur(img, (7,7), 0)

# c. Canny Edge Detection
edges = cv2.Canny(img, 100, 200)

# d. Dilate
kernel = np.ones((3,3), np.uint8)
dilated = cv2.dilate(img, kernel)

# e. Erode
eroded = cv2.erode(img, kernel)

# Display all results
cv2.imshow("Original", img)
cv2.imshow("Grayscale", gray)
cv2.imshow("Blur", blur)
cv2.imshow("Edges", edges)
cv2.imshow("Dilated", dilated)
cv2.imshow("Eroded", eroded)

cv2.waitKey(0)
cv2.destroyAllWindows()
