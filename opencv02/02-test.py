import cv2
import numpy as np

src = cv2.imread('chroma (1).jpg')
src = cv2.resize(src, (512, 512))
lena = cv2.imread('lena.jpg')
lena = cv2.resize(lena, (512, 512))

green_mask = cv2.inRange(src, (0, 120, 0), (100, 255, 100))

fg_mask = cv2.bitwise_not(green_mask)

fg = cv2.bitwise_and(src, src, mask=fg_mask)

bg = cv2.bitwise_and(lena, lena, mask=green_mask)

result = cv2.add(bg, fg)

cv2.imshow("result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()