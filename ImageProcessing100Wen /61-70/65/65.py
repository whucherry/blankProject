#Zhang-Suen细化算法

import cv2
import numpy as np
import matplotlib.pyplot as plt

def Zhang_Suen_thining(img):
    H,W,C = img.shape

    #prepare out img
    out = np.zeros((H,W),dtype=int)
    out[img[...,0]>0] = 1

    #inverse
    out = 1-out

    while True:
        s1 = []
        s2 = []

        #step 1(rasta scan)
        for y in range(1,H-1):
            for x in range(1,W-1):

                #condition1
                if out[y,x] > 0:
                    continue
                #condition2
                f1 = 0
                if(out[y-1,x+1] - out[y-1,x]) == 1:
                    f1 += 1
                if(out[y,x+1] - out[y-1,x+1]) == 1:
                    f1 += 1
                if(out[y+1,x+1] - out[y,x+1]) == 1:
                    f1 += 1
                if(out[y+1,x] - out[y+1,x+1]) == 1:
                    f1 += 1
                if(out[y+1,x-1] - out[y+1,x]) == 1:
                    f1 += 1
                if(out[y,x-1] - out[y+1,x-1]) == 1:
                    f1 += 1
                if(out[y-1,x-1] - out[y,x-1]) == 1:
                    f1 += 1
                if(out[y-1,x] - out[y-1,x-1]) == 1:
                    f1 += 1

                if f1 != 1:
                    continue

                #condition3
                f2 = np.sum(out[y-1:y+2,x-1:x+2])
                if f2 < 2 or f2 > 6:
                    continue

                #condition4
                if out[y-1,x] + out[y,x+1] + out[y+1,x] < 1:
                    continue

                #condition5
                if out[y,x+1] + out[y+1,x] + out[y,x-1] <1:
                    continue
                s1.append([y,x])

        for v in s1:
            out[v[0],v[1]] = 1

        #step 2(rasta scan)
        for y in range(1,H-1):
            for x in range(1,W-1):

                #condition1
                if out[y,x] > 0:
                    continue

                #condition2
                f1 = 0
                if(out[y-1,x+1] - out[y-1,x]) == 1:
                    f1 += 1
                if(out[y,x+1] - out[y-1,x+1]) == 1:
                    f1 += 1
                if(out[y+1,x+1] - out[y,x+1]) == 1:
                    f1 += 1
                if(out[y+1,x] - out[y+1,x+1]) ==1:
                    f1 += 1
                if(out[y+1,x-1] - out[y+1,x]) == 1:
                    f1 += 1
                if(out[y,x-1] - out[y+1,x-1]) == 1:
                    f1 += 1
                if(out[y-1,x-1] - out[y,x-1]) == 1:
                    f1 += 1
                if(out[y-1,x] - out[y-1,x-1]) == 1:
                    f1 += 1

                if f1 != 1:
                    continue

                #condition3
                f2 = np.sum(out[y-1:y+2,x-1:x+2])
                if f2 < 2 or f2 > 6:
                    continue

                #condition4
                if out[y-1,x] + out[y,x+1] + out[y,x-1] < 1:
                    continue

                #condition5
                if out[y-1,x] + out[y+1,x] + out[y,x-1] < 1:
                    continue

                s2.append([y,x])

        for v in s2:
            out[v[0],v[1]] = 1

        #if not any pixel is change
        if len(s1) < 1 and len(s2) <1:
            break


    out = 1 -out
    out = out.astype(np.uint8) * 255

    return out

img = cv2.imread("../../gazo.png")
out = Zhang_Suen_thining(img)

cv2.imshow("result",out)
cv2.waitKey(0)
cv2.destroyAllWindows()