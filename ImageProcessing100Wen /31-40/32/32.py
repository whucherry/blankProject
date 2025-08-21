#傅立叶变换

import cv2
import numpy as np
import matplotlib.pyplot as plt

#dft hyper-parameters
K,L=128,128
channel = 3

#DFT
def dft(img):
    H,W,_ = img.shape

    #prepare dft coefficient
    G = np.zeros((L,K,channel),dtype=complex)

    #prepare processed index corresponding to original img positions
    x = np.tile(np.arange(W),(H,1))
    y = np.arange(H).repeat(W).reshape(H,-1)

    #dft
    for c in range(channel):
        for l in range(L):
            for k in range(K):
                G[l,k,c] = np.sum(img[...,c]*np.exp(-2j*np.pi*(x*k/K+y*l/L)))/np.sqrt(K*L)
    return G

#IDFT
def idft(G):
    #prepare out img
    H,W,_ = G.shape
    out = np.zeros((H,W,channel),dtype=float)

    #prepare processed index corresponding to original img position
    x = np.tile(np.arange(W),(H,1))
    y = np.arange(H).repeat(W).reshape(H,-1)

    #idft
    for c in range(channel):
        for l in range(H):
            for k in range(W):
                out[l,k,c] = np.abs(np.sum(G[...,c]*np.exp(2j*np.pi*(x*k/W+y*l/H))))/np.sqrt(W*H)

    #clipping
    out = np.clip(out,0,255)
    out = out.astype(np.uint8)

    return out

img = cv2.imread("../../imori.jpg")
#discrete fourier transformation
G = dft(img)
ps = (np.abs(G)/np.abs(G).max()*255).astype(np.uint8)

out = idft(G)

cv2.imshow("result",out)
cv2.imwrite("ps_result.jpg", ps)
cv2.waitKey(0)

