import cv2
import numpy as np

cap = cv2.VideoCapture(0)  # Webcam. For file use: VideoCapture("video.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w = frame.shape[:2]

    # Source points (corners of a rectangle)
    src = np.float32([[50,50], [w-50,50], [50,h-50], [w-50,h-50]])

    # Destination points (make a perfect square)
    dst = np.float32([[0,0], [300,0], [0,300], [300,300]])

    # Perspective transform
    M = cv2.getPerspectiveTransform(src, dst)
    output = cv2.warpPerspective(frame, M, (300,300))

    cv2.imshow("Original Video", frame)
    cv2.imshow("Perspective Video", output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
