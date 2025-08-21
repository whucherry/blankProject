#高斯金字塔（guassian pyramid）

import cv2
import numpy as np
import matplotlib.pyplot as plt

def Gussian_pyrimd(img):
    def bgr2gray(img):
        gray = 0.2126*img[...,2]+0.7152*img[...,1]+0.0722*img[...,0]
        return gray
    def bl_interpolate(img,ax = 1,ay = 1):
        if len(img.shape) >2:
            H,W,C = img.shape
        else:
            H,W = img.shape
            C = 1

        aH = int(ay*H)
        aW = int(ax*W)

        #get pos if resized img
        y = np.arange(aH).repeat(aW).reshape(aW,-1)
        x = np.tile(np.arange(aW),(aH,1))

        #get pos if origin pos
        y = (y/ay)
        x = (x/ax)

        ix = np.floor(x).astype(int)
        iy = np.floor(y).astype(int)

        ix = np.minimum(ix,W-2)
        iy = np.minimum(iy,H-2)

        #get distance
        dx = x-ix
        dy = y - iy

        if C > 1:
            dx = np.repeat(np.expand_dims(dx,axis=-1),C,axis=-1)
            dy = np.repeat(np.expand_dims(dy,axis=-1),C,axis=-1)

        #interpolation
        out = (1-dx)*(1-dy)*img[iy,ix] + dx*(1-dy)*img[iy,ix+1] + (1-dx)*dy*img[iy+1,ix] + dx*dy*img[iy+1,ix+1]

        out = np.clip(out,0,255)
        out = out.astype(np.uint8)

        return out

    def make_pyramid(gray):
        pyramid = [gray]
        #each scale
        for i in range(1,6):
            #define scale
            a = 2.**i
            #down scale
            p = bl_interpolate(gray,ax=1/a,ay=1/a)
            #add pyramid list
            pyramid.append(p)
        return pyramid


    gray = bgr2gray(img)
    res = make_pyramid(gray)

    return res

img = cv2.imread("../../imori.jpg")
res = Gussian_pyrimd(img)

for i in range(6):
    plt.subplot(1, 6, i+1)
    plt.imshow(res[i], cmap='gray')
    plt.axis('off')
    plt.xticks(color="None")
    plt.yticks(color="None")

plt.show()