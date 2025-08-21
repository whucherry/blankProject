#直方图归一化

import cv2
import numpy as np
import matplotlib.pyplot as plt

def Histogram_Normalization(img,a=0,b=255):
    c = img.min()
    d = img.max()

    out = img.copy()

    out = (b-a)/(d-c)*(out-c)+a
    out[out<a] = a
    out[out>b] = b
    out=out.astype(np.uint8)

    return out

img = cv2.imread("../../imori_dark.jpg")
H,W,C = img.shape
out = Histogram_Normalization(img)

cv2.imshow("result",out)
cv2.waitKey()
cv2.destroyAllWindows()

plt.hist(out.ravel(), bins=255, rwidth=0.8, range=(0, 255))
plt.show()