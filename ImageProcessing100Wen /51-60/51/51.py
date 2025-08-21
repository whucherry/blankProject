#形态学梯度
#提取物体边缘，是语义分割的来源？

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

def Morphology_Gradient(img,dil_time = 1):
    H, W = img.shape

    # kernel
    MF = np.array(([0, 1, 0],
                   [1, 0, 1],
                   [0, 1, 0]), dtype=int)

    out1 = img.copy()
    out2 = img.copy()

    # each dilate time
    for i in range(dil_time):
        tmp = np.pad(out1, (1, 1), 'edge')
        for y in range(1, H + 1):
            for x in range(1, W + 1):
                if np.sum(MF * tmp[y - 1:y + 2, x - 1:x + 2]) >= 255:
                    out1[y - 1, x - 1] = 255
    for i in range(dil_time):
        tmp = np.pad(out2, (1, 1), 'edge')
        for y in range(1, H + 1):
            for x in range(1, W + 1):
                if np.sum(MF * tmp[y - 1:y + 2, x - 1:x + 2]) < 255 * 4:
                    out2[y - 1, x - 1] = 0

    gradient = np.abs(out1 - out2)

    return gradient

img = cv2.imread("../../imori.jpg")
H,W,C = img.shape
img = bgr2gray(img)
img = thresholding(img,th=128)
out = Morphology_Gradient(img,dil_time=1)

cv2.imshow("result",out)
cv2.waitKey(0)
cv2.destroyAllWindows()
