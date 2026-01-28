import cv2
import numpy as np

img = cv2.imread("image4.png", 0)

kernel = np.array([[-1,-1,-1],
                   [-1, 8,-1],
                   [-1,-1,-1]])

edges = cv2.filter2D(img, -1, kernel)
cv2.imshow("original",img)
cv2.imshow("Boundary", edges)
cv2.waitKey(0)
