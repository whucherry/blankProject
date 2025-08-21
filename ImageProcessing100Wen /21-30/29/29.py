#仿射变换-放大缩小

import cv2
import numpy as np
import matplotlib.pyplot as plt

def Afine_transformations(img, a, b, c, d, tx, ty):
    H,W,C = img.shape
    _img = img.copy()

    #temporary img
    img = np.zeros((H+2,W+2,C),dtype=float)#添0，不是归一化
    img[1:H+1,1:W+1] = _img

    #get new img shape
    H_new = np.round(H*d).astype(int)
    W_new = np.round(W*a).astype(int)
    out = np.zeros((H_new+1,W_new+1,C),dtype=float)

    #get position of new img
    x_new = np.tile(np.arange(W_new),(H_new,1))
    y_new = np.arange(H_new).repeat(W_new).reshape(H_new,-1)

    #get position of original img by affine
    adbc = a*d-b*c

    x = np.round((d*x_new-b*y_new)/adbc).astype(int)-tx+1
    y = np.round((-c*x_new+a*y_new)/adbc).astype(int)-ty+1

    x = np.minimum(np.maximum(x,0),W+1).astype(int)
    y = np.minimum(np.maximum(y,0),H+1).astype(int)

    #assgin pixcel to new img
    out[y_new,x_new] = img[y,x]

    out = out[:H_new,:W_new]
    out = out.astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
out = Afine_transformations(img,a=1.3,b=0,c=0,d=0.8,tx=30,ty=-30)

cv2.imshow("result",out)
cv2.waitKey(0)



