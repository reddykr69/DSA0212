import cv2
import numpy as np

img = cv2.imread("image1.png", 0)
kernel = np.ones((5,5), np.uint8)

eroded = cv2.erode(img, kernel, 1)

cv2.imshow("Eroded", eroded)
cv2.imshow("original",img)
cv2.waitKey(0)
