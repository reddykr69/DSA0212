import cv2
import numpy as np

img = cv2.imread("image1.png")

# Move image by 100 pixels right and 50 pixels down
tx, ty = 100, 50
M = np.float32([[1, 0, tx],
                [0, 1, ty]])

moved = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]))

cv2.imshow("Original", img)
cv2.imshow("Moved Image", moved)

cv2.waitKey(0)
cv2.destroyAllWindows()
