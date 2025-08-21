#Hessian角点检测

import numpy as np
import matplotlib.pyplot as plt
import cv2

def bgr2gray(img):
    # Grayscale
    gray = 0.2126 * img[..., 2] + 0.7152 * img[..., 1] + 0.0722 * img[..., 0]
    return gray
#Sobel
def Sobel_filtering(gray):
    H,W = gray.shape

    #sobel kernel
    sobely = np.array(((1,2,1),(0,0,0),(-1,-2,-1)),dtype=float)
    sobelx = np.array(((1,0,1),(2,0,-2),(1,0,-1)),dtype=float)

    #padding
    tmp = np.pad(gray,(1,1),'edge')

    #prepare
    Ix = np.zeros_like(gray,dtype=float)
    Iy = np.zeros_like(gray,dtype=float)

    #get differential
    for y in range(H):
        for x in range(W):
            Ix[y,x] = np.mean(tmp[y:y+3,x:x+3]*sobelx)
            Iy[y,x] = np.mean(tmp[y:y+3,x:x+3]*sobely)
    Ix2 = Ix**2
    Iy2 = Iy**2
    Ixy = Ix*Iy

    return Ix2,Iy2,Ixy

#Hessian
def corner_detect(gray,Ix2,Iy2,Ixy):
    H,W = gray.shape

    #pre for show detection
    out = np.array((gray,gray,gray))
    out = np.transpose(out,(1,2,0))

    #get Hessian value
    Hes = np.zeros((H,W))

    for y in range(H):
        for x in range(W):
            Hes[y,x] = Ix2[y,x] * Iy2[y,x] - Ixy[y,x]**2

    #detect corner and show
    for y in range(H):
        for x in range(W):
            if Hes[y,x] == np.max(Hes[max(y-1,0):min(y+2,H),max(x-1,0):min(x+2,W)]) and Hes[y,x] > np.max(Hes)*0.1:
                out[y,x] = [0,0,255]
    out = out.astype(np.uint8)

    return out

def process(img):
    gray = bgr2gray(img)
    Ix2, Iy2, Ixy = Sobel_filtering(gray)
    out = corner_detect(gray, Ix2, Iy2, Ixy)
    out = out.astype(np.uint8)
    return out



img = cv2.imread("../thorino.jpg")
out = process(img)

cv2.imshow("result",out)
cv2.waitKey(0)
cv2.destroyAllWindows()