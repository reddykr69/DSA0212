import cv2

# Read image
img = cv2.imread("image2.png")

# -------- CLOCKWISE ROTATION (90°) --------
clockwise = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# -------- COUNTER-CLOCKWISE ROTATION (90° CCW) --------
counter_clockwise = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Display outputs
cv2.imshow("Original Image", img)
cv2.imshow("Clockwise Rotation", clockwise)
cv2.imshow("Counter Clockwise Rotation", counter_clockwise)

cv2.waitKey(0)
cv2.destroyAllWindows()

