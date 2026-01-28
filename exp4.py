import cv2

# Read image
img = cv2.imread("image2.png")

# Smaller size (50% of original)
small = cv2.resize(img, (0,0), fx=0.5, fy=0.5)

# Bigger size (150% of original)
big = cv2.resize(img, (0,0), fx=1.0, fy=1.0)

# Display images
cv2.imshow("Original", img)
cv2.imshow("Smaller Image", small)
cv2.imshow("Bigger Image", big)

cv2.waitKey(0)
cv2.destroyAllWindows()
