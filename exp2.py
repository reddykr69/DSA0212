import cv2

cap = cv2.VideoCapture("video.mp4")   # Load video from PC

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Normal speed
    cv2.imshow("Normal Video", frame)
    cv2.waitKey(2)

    # Slow motion
    cv2.imshow("Slow Motion Video", frame)
    cv2.waitKey(5)

    # Fast motion
    cv2.imshow("Fast Motion Video", frame)
    cv2.waitKey(120)

   
cap.release()
cv2.destroyAllWindows()
