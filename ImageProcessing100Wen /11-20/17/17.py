#Laplacian滤波器

import cv2
import numpy as np

def bgr2gray(img):
    r = img[:,:,2].copy()
    g = img[:,:,1].copy()
    b = img[:,:,0].copy()

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b
    out = out.astype(np.uint8)

    return out

def Laplacian_filter(img,K_size=3):
    if len(img.shape) == 3:
        H, W, C = img.shape
    else:
        img = np.expand_dims(img, axis=-1)
        H, W, C = img.shape

    # Zero padding
    pad = K_size // 2
    out = np.zeros((H + pad * 2, W + pad * 2), dtype=float)
    out[pad: pad + H, pad: pad + W] = gray.copy().astype(float)
    tmp = out.copy()

    #Kernal
    K= [[0,1,0],[1,-4,1],[0,1,0]]

    #filtering
    for y in range(H):
        for x in range(W):
            out[pad + y, pad + x] = np.sum(K * (tmp[y: y + K_size, x: x + K_size]))

    out = np.clip(out,0,255)
    out = out[pad:pad+H,pad:pad+W].astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
gray = bgr2gray(img)
out = Laplacian_filter(gray,K_size=3)

cv2.imshow("result",out)
cv2.waitKey()
cv2.destroyAllWindows()