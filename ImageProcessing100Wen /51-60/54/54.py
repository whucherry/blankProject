#使用误差平方和算法(Sum of Squared Difference)进行模式匹配(Template Matching)
#用于物体检测任务

import cv2
import numpy as np
import matplotlib.pyplot as plt

img1 = cv2.imread("../../imori.jpg")
img2 = cv2.imread("../../imori_part.jpg")

H,W,C = img1.shape
h,w,c = img2.shape
i,j = -1,-1
v = H*W*C*255

for y in range(H-h):
    for x in range(W-w):
        tmp = img1[y:y+w,x:x+w]
        S = np.sum((tmp-img2)**2)
        if S < v:
            v = S
            i,j = x,y

out = img1.copy()
cv2.rectangle(out, pt1=(i, j), pt2=(i+w, j+h), color=(0,0,255), thickness=1)
out = out.astype(np.uint8)

cv2.imshow("result",out)
cv2.waitKey(0)
cv2.destroyAllWindows()
