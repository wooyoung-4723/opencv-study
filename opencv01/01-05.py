import cv2
import sys

img = cv2.imread('C:\python-opencv\lena.jpg')

if img is None:
    print("이미지 안보임")
    sys.exit()


def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_RBUTTONDBLCLK:
        print("오른쪽 버튼 더블클릭:", x, y)
        



cv2.imshow('a', img)
cv2.setMouseCallback('a', mouse_callback)
cv2.waitKey(0)
cv2.destroyAllWindows()