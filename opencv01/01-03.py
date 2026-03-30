import cv2
import sys

img = cv2.imread('C:\python-opencv\lena.jpg')

if img is None:
    print("이미지 안보임")
    sys.exit()

#특정 지점의 색상 파악하기

blue = img[100, 100, 0]
green = img[100, 100, 1]
red = img[100, 100, 2]

print("100행 100열의 색상은", blue, green, red)

img[10:100, 10:100] = [0, 0, 0]

cv2.imshow('a', img)

cv2.waitKey(0)
cv2.destroyAllWindows()