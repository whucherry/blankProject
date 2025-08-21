#JPEG压缩——第三步：YCbCr色彩空间

import cv2
import numpy as np
import matplotlib.pyplot as plt

channel = 3

def bgr2YCbCr(img):
    H,W,_ = img.shape

    ycbr = np.zeros([H,W,3],dtype=float)

    ycbr[...,0] = 0.299*img[...,2] + 0.5870*img[...,1] + 0.114*img[...,0]
    ycbr[...,1] = -0.1687*img[...,2] -0.3313*img[...,1] + 0.5*img[...,0] + 128
    ycbr[...,2] = 0.5*img[...,2] - 0.4187*img[...,1] - 0.0813*img[...,0] + 128

    return ycbr

def YCbCr2bgr(ycbr):
    H,W,_ = ycbr.shape

    out = np.zeros([H,W,channel],dtype=float)
    out[...,2] = ycbr[...,0] + (ycbr[...,2]-128)*1.402
    out[...,1] = ycbr[...,0] - (ycbr[...,1] - 128)*0.3441 - (ycbr[...,2] - 128)*0.7139
    out[...,0] = ycbr[...,0] + (ycbr[...,1] - 128)*1.7718

    out = np.clip(out,0,255)
    out = out.astype(np.uint8)

    return out

#read img
img = cv2.imread("../../imori.jpg").astype(float)
ycbr= bgr2YCbCr(img)

ycbr[...,0] *= 0.7
out = YCbCr2bgr(ycbr)

cv2.imshow("result",out)
cv2.waitKey(0)