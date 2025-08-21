#直方图

import cv2
import matplotlib.pyplot as plt

img = cv2.imread("../../imori_dark.jpg")
plt.hist(img.ravel(),bins=255,rwidth=0.8,range=(0,255))
plt.show()
#直方图显示不同像素出现的次数