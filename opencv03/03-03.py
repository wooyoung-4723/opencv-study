import numpy as np
import cv2

src = cv2.imread('lena.jpg')


sharpening_mask = np.array([[-1, -1, -1],
                            [-1,  9, -1],
                            [-1, -1, -1]])

dst_sharp = cv2.filter2D(src, -1, sharpening_mask) 
cv2.imshow('dst_sharp', dst_sharp)
cv2.waitKey(0)
cv2.destroyAllWindows()