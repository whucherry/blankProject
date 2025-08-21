#平均池化
#请把大小为 的 imori.jpg 使用 的网格做平均池化。

import cv2
import numpy as np

def average_pooling(img,G=8):
    out = img.copy()
    H, W, C = img.shape
    Nh = int(H/G)
    Nw = int(W/G)

    for y in range(Nh):
        for x in range(Nw):
            for c in range(C):
                out[G*y:G*(y+1),G*x:G*(x+1),c] = np.mean(out[G*y:G*(y+1),G*x:G*(x+1),c]).astype(np.int_)

    return out

img = cv2.imread("../../imori.jpg")
img = average_pooling(img)

cv2.imshow("result",img)
cv2.waitKey()
cv2.destroyAllWindows()
