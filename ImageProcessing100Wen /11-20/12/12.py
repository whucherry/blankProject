#motion filter

import cv2
import numpy as np

def motion_filter(img,K_size =3):
    H,W,C = img.shape

    #Kernel
    K = np.diag([1]*K_size).astype(float)
    K /= K_size

    #zero padding
    pad = K_size // 2
    out = np.zeros((H + pad * 2, W + pad * 2, C), dtype=float)
    out[pad:pad + H, pad:pad + W] = img.copy().astype(float)

    tmp = out.copy()

    #filtering
    for y in range(H):
        for x in range(W):
            for c in range(C):
                out[pad + y, pad + x, c] = np.sum(K* tmp[y:y + K_size, x:x + K_size, c])

    out = out[pad:pad + H, pad:pad + W].astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
out = motion_filter(img,K_size=3)

cv2.imshow("result",out)
cv2.waitKey()
cv2.destroyAllWindows()