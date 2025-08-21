#仿射变换-倾斜

import cv2
import numpy as np

def Afine_transformations(img,dx =30,dy=30):
    H,W,C = img.shape
    _img = img.copy()

    #affine hyper para
    a = 1
    b = dx/H
    c = dy/W
    d = 1
    tx = 0
    ty = 0

    #para temp
    _img = np.zeros((H+2,W+2,C),dtype=float)#添0，不是归一化

    #insert img to center of temp
    _img[1:H+1,1:W+1] = img

    #prepare affine img temp
    H_new = np.ceil(dy + H).astype(int)
    W_new = np.ceil(dx + W).astype(int)
    out = np.zeros((H_new, W_new, C), dtype=float)

    # preprare assigned index
    x_new = np.tile(np.arange(W_new), (H_new, 1))
    y_new = np.arange(H_new).repeat(W_new).reshape(H_new, -1)

    #prepare inverse matrix for affine
    adbc = a*d-b*c
    x = np.round((d*x_new-b*y_new)/adbc).astype(int)-tx+1
    y = np.round((-c*x_new+a*y_new)/adbc).astype(int)-ty+1

    x = np.minimum(np.maximum(x, 0), W + 1).astype(int)
    y = np.minimum(np.maximum(y, 0), H + 1).astype(int)

    # assign value from original to affine image
    out[y_new, x_new] = _img[y, x]
    out = out.astype(np.uint8)

    return out


img = cv2.imread("../../imori.jpg")

#Affine
xy_out = Afine_transformations(img, dx=30, dy=30)
x_out = Afine_transformations(img,dx=30,dy=0)
y_out = Afine_transformations(img,dx=0,dy=30)


cv2.imshow("result",y_out)
cv2.waitKey(0)