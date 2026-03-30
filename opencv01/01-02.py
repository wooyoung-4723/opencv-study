import cv2
import sys

img = cv2.imread('C:\python-opencv\lena.jpg')

if img is None:
    print("이미지 안보임")
    sys.exit()

cv2.imshow('a', img)

cv2.waitKey(0)
cv2.destroyAllWindows()