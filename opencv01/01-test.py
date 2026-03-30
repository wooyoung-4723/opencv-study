import cv2
import numpy as np

img = np.full((512, 512, 3), 255, dtype=np.uint8)
drawing = False
ix, iy = -1, -1

def draw(event, x, y, flags, param):
    global drawing, ix, iy

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.line(img, (ix, iy), (x, y), (0, 0, 0), 3)
            ix, iy = x, y

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False

cv2.namedWindow("Canvas")
cv2.setMouseCallback("Canvas", draw)

while True:
    cv2.imshow("Canvas", img)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        img[:] = 255
    elif key == ord('q') or key == 27:
        break

cv2.destroyAllWindows()