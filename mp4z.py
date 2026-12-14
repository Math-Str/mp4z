
import cv2

video = cv2.VideoCapture("video.mp4")

while video.isOpened():
    ok, frame = video.read()
    if not ok:
        break

    cv2.imshow("MP4 Player", frame)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()
