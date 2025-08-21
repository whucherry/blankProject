#大津二值化算法
#收获：本质是要求sigma最大


import cv2
import numpy as np

def bgr2gray(img):
    r = img[:, :, 2].copy()
    g = img[:, :, 1].copy()
    b = img[:, :, 0].copy()

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b
    out = out.astype(np.uint8)

    return out

def thresholding(img,th=128):
    max_sigma = 0
    max_t = 0

    # determine threshold
    for _t in range(1, 255):
        v0 = img[np.where(img < _t)]
        m0 = np.mean(v0) if len(v0) > 0 else 0.
        w0 = len(v0) / (H * W)
        v1 = img[np.where(img >= _t)]
        m1 = np.mean(v1) if len(v1) > 0 else 0.
        w1 = len(v1) / (H * W)
        sigma = w0 * w1 * ((m0 - m1) ** 2)
        if sigma > max_sigma:
            max_sigma = sigma
            max_t = _t

    # Binarization
    print("threshold >>", max_t)
    th = max_t
    img[img < th] = 0
    img[img > th] = 255
    return img

img = cv2.imread("../../imori.jpg")
H ,W, C = img.shape
#print(H,W,C)
img = bgr2gray(img)
img = thresholding(img)

cv2.imshow("otsus_img",img)
cv2.waitKey()
cv2.destroyAllWindows()

