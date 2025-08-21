#透明混合Alpha Blending

import cv2
import numpy as np
import matplotlib.pyplot as plt

img1 = cv2.imread("../../imori.jpg")
img2 = cv2.imread("thorino.jpg")

alpha=0.6
out=img1*alpha+img2*(1-alpha)
out = out.astype(np.uint8)

cv2.imshow("result",out)
cv2.waitKey(0)
cv2.destroyAllWindows()