#最大池化
#网格内的值不取平均值，而是取网格内的最大值进行池化操作。

import cv2
import numpy as np

def max_pooling(img,g = 8):
    out = img.copy()
    H,W,C = img.shape
    Nh = int(H/g)
    Nw = int(W/g)
    for y in range(Nh):#注意：这是个循环
        for x in range(Nw):
            for c in range(C):
                out[g*y:g*(y+1),g*x:g*(x+1),c] = np.max(out[g*y:g*(y+1),g*x:g*(x+1),c])

    return out

img = cv2.imread("../../imori.jpg")
img = max_pooling(img)

cv2.imshow("result", img)
cv2.waitKey()
cv2.destroyAllWindows()



