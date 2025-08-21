#均值滤波器

import cv2
import numpy as np

def mean_filter(img,K_size = 3):
    H, W, C = img.shape

    pad = K_size // 2
    out = np.zeros((H + pad * 2, W + pad * 2, C), dtype=float)
    out[pad:pad + H, pad:pad + W] = img.copy().astype(float)

    tmp = out.copy()

    for y in range(H):
        for x in range(W):
            for c in range(C):
                out[pad + y, pad + x, c] = np.mean(tmp[y:y + K_size, x:x + K_size, c])

    out = out[pad:pad + H, pad:pad + W].astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
out = mean_filter(img,K_size=3)

cv2.imshow("result",out)
cv2.waitKey()
cv2.destroyAllWindows()