#灰度化

import cv2
import numpy as np

def grayscale(img):
    r = img[:,:,2].copy()
    g = img[:,:,1].copy()
    b = img[:,:,0].copy()

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b
    out = out.astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
img = grayscale(img)

cv2.imshow("gray_img",img)
cv2.waitKey()
cv2.destroyAllWindows()