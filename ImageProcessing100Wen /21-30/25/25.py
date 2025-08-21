#最邻近插值

import cv2
import numpy as np


def nearest_neighbor_interpolation(img,ax=1.5,ay=1.5):
    H,W,C = img.shape

    aH = int(ay*H)
    aW = int(ax*W)

    y = np.arange(aH).repeat(aW).reshape(aW,-1)
    x = np.tile(np.arange(aW),(aH,1))
    y = np.round(y/ay).astype(int)
    x = np.round(x/ax).astype(int)

    out = img[y,x]
    out = out.astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
out = nearest_neighbor_interpolation(img,ax=1.5,ay=1.5)

cv2.imshow("result",out)
cv2.imwrite("out.jpg", out)
cv2.waitKey(0)