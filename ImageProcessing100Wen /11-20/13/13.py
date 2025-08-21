#max-min滤波器

import cv2
import numpy as np

def gray(img):
    r = img[:,:,2].copy()
    g = img[:,:,1].copy()
    b = img[:,:,0].copy()

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b
    out = out.astype(np.uint8)

    return out


def max_min_filter(out,K_size=3):
    H,W = img.shape

    #zero padding
    pad = K_size//2
    out = np.zeros((H+pad*2,W+pad*2),dtype = float)#归一化
    out[pad:pad+H,pad:pad+W] = img.copy().astype(float)

    tmp = out.copy()

    #filtering
    for y in range(H):
        for x in range(W):
            out[pad+y,pad+x] = np.max(tmp[y:y+K_size,x:x+K_size])-np.min(tmp[y:y+K_size,x:x+K_size])

    out = out[pad:pad+H,pad:pad+W].astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
img = gray(img)
out = max_min_filter(img,K_size=3)
cv2.imshow("result",out)
cv2.waitKey()
cv2.destroyAllWindows()