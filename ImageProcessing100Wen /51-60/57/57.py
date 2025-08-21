#使用零均值归一化交叉相关(Zero-mean Normalization Cross Correlation)进行模式匹配

import cv2
import numpy as np
import matplotlib.pyplot as plt

img1 = cv2.imread("../../imori.jpg")
img2 = cv2.imread("../../imori_part.jpg")

H,W,C = img1.shape
h,w,c = img2.shape
i,j = -1,-1
v = -1

for y in range(H-h):
    for x in range(W-w):
        _v = np.sum((img1[y:y + h, x:x + w] - np.mean(img1)) * (img2 - np.mean(img2)))
        _v /= (np.sqrt(np.sum((img1[y:y + h, x:x + w] - np.mean(img1)) ** 2)) * np.sqrt(np.sum((img2 - np.mean(img2)) ** 2)))
        if _v > v:
            v = _v
            i,j = x,y

out = img1.copy()
cv2.rectangle(out, pt1=(i, j), pt2=(i+w, j+h), color=(0,0,255), thickness=1)
out = out.astype(np.uint8)

cv2.imshow("result",out)
cv2.waitKey(0)
cv2.destroyAllWindows()
