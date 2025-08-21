#伽玛校正

import cv2
import numpy as np
import matplotlib.pyplot as plt

def Gamma_correction(img,c=1,g=2.2):
    out = img.copy()
    out /= 255
    out = (1/c*out)**(1/g)

    out *=255
    out = out.astype(np.uint8)

    return out

img = cv2.imread("../../imori_gamma.jpg").astype(float)
out = Gamma_correction(img)

cv2.imshow("result",out)
cv2.waitKey(0)

