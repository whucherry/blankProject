#二值化
#收获：做二值化需要图像变为单一像素表达，即灰度化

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
    img[img < th] = 0
    img[img > th] = 255
    return img

img = cv2.imread("../../imori.jpg")
img = bgr2gray(img)
img = thresholding(img)

cv2.imshow("thr_img",img)
cv2.waitKey()
cv2.destroyAllWindows()