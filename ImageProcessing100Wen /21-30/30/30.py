#仿射变换-旋转

import cv2
import numpy as np
import matplotlib.pyplot as plt

def Afine_transformations(img, a, b, c, d,tx, ty):
    H,W,C = img.shape
    _img = img.copy()

    #temporary img
    img = np.zeros((H+2,W+2,C),dtype=float)#添0，不是归一化
    img[1:H+1,1:W+1] = _img

    #get shape of new img
    H_new = np.round(H).astype(int)
    W_new = np.round(W).astype(int)
    out = np.zeros((H_new,W_new,C),dtype=float)

    #get position of new img
    x_new = np.tile(np.arange(W_new),(H_new,1))
    y_new = np.arange(H_new).repeat(W_new).reshape(H_new,-1)

    #get position of original img by affine
    adbc = a*d-b*c
    x = np.round((d*x_new-b*y_new)/adbc).astype(int)-tx+1
    y = np.round((-c*x_new+a*y_new)/adbc).astype(int)-ty+1

    #adjust center of affine
    dcx = (x.max()+x.min())//2-W//2
    dcy = (y.max()+y.min())//2-H//2

    x-=dcx
    y-=dcy

    x=np.clip(x,0,W+1)
    y = np.clip(y,0,H+1)

    #assgin pixcel
    out[y_new,x_new] = img[y,x]
    out = out.astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")

#Affine
A = 30
theta = -np.pi*A/180
out = Afine_transformations(img,a=np.cos(theta),b=-np.sin(theta),c=np.sin(theta),d=np.cos(theta),tx=0,ty=0)

cv2.imshow("result",out)
cv2.waitKey(0)



