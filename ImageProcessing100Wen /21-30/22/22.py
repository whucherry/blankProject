#直方图操作

import cv2
import matplotlib.pyplot as plt
import numpy as np

def Histogram_process(img,m0=128,s0=52):
    m = np.average(img)
    s = np.std(img)

    out = img.copy()

    x_out = (s0*(out-m))/s + m0
    x_out[x_out<0] = 0
    x_out[x_out>255] = 255
    x_out = x_out.astype(np.uint8)

    return x_out

img = cv2.imread("../../imori_dark.jpg")
x_out = Histogram_process(img)

cv2.imshow("result",x_out)
plt.hist(x_out.ravel(),bins=255,rwidth=0.8,range=(0,255))
plt.show()
cv2.waitKey()
cv2.destroyWindow()



