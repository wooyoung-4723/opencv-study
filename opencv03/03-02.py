import cv2
import numpy as np

def mean_blur(img):
    h, w = img.shape
    dst = np.zeros((h, w), dtype=np.uint8)

    for y in range(1, h-1):
        for x in range(1, w-1):
            value = (
                int(img[y-1, x-1]) + int(img[y-1, x]) + int(img[y-1, x+1]) +
                int(img[y, x-1])   + int(img[y, x])   + int(img[y, x+1]) +
                int(img[y+1, x-1]) + int(img[y+1, x]) + int(img[y+1, x+1])
            ) // 9

            dst[y, x] = value

    return dst

img = cv2.imread('lena.jpg', cv2.IMREAD_GRAYSCALE)
blur = mean_blur(img)

cv2.imshow("original", img)
cv2.imshow("blur", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()