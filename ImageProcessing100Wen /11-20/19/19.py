#LoG滤波器

import cv2
import numpy as np

def bgr2gray(img):
    r = img[:,:,2].copy()
    g = img[:,:,1].copy()
    b = img[:,:,0].copy()

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b
    out = out.astype(np.uint8)

    return out

# LoG filter
def LoG_filtering(img,K_size =5,sigma = 3):
    H,W = img.shape

    #zero padding
    pad = K_size//2
    out = np.zeros((H+pad*2,W+pad*2),dtype = float)
    out[pad:pad+H,pad:pad+W] = gray.copy().astype(float)

    tmp = out.copy()

    #LoG kernal
    K = np.zeros((K_size,K_size),dtype=float)
    for x in range(-pad,-pad+K_size):
        for y in range(-pad,-pad+K_size):
            K[y+pad,x+pad] = (x**2+y**2-sigma**2)*np.exp(-(x**2+y**2)/(2*(sigma**2)))
    K /= (2*np.pi*(sigma**6))
    K /= K.sum()

    # filtering
    for y in range(H):
        for x in range(W):
            out[pad + y, pad + x] = np.sum(K * tmp[y: y + K_size, x: x + K_size])

    out = np.clip(out, 0, 255)
    out = out[pad: pad + H, pad: pad + W].astype(np.uint8)

    return out

# Read image
img = cv2.imread("../../imori_noise.jpg")
gray = bgr2gray(img)
out = LoG_filtering(gray,K_size=5,sigma=3)

cv2.imshow("result", out)
cv2.waitKey(0)
cv2.destroyAllWindows()