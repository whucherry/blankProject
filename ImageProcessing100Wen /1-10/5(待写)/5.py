#HSV变换

import cv2
import numpy as np

def bgr2hsv(img):
    img = img.copy()/255

    hsv = np.zeros()

def rgb2hsv(img):
    r = (img[:, :, 0].copy())/256
    g = (img[:, :, 1].copy())/256
    b = (img[:, :, 2].copy())/256

    max = max(r,g,b)
    min = min(r,g,b)
    h = 0
    s = max - min
    v = max

    #置换h
    if min == max:
        h = 0 + 180
    elif min == b:
        h = 60*(g-r)/(max-min)+60 + 180
    elif min == r:
        h = 60*(b-g)/(max-min)+60 + 180
    elif min == g:
        h = 60*(r-b)/(max-min)+60 + 180

    return img

img = cv2.imread("../../imori.jpg")
img = bgr2rgb(img)
img = rgb2hsv(img)

cv2.imshow("hsv_img",img)
cv2.waitKey()
cv2.destroyAllWindows()






