#题目：通道交换;
#收获：cv2.imread读取的影像直接以rgb通道形式呈现；

import cv2

def bgr2rgb(image):#bgr
    red = image[:,:,2].copy()
    green = image[:,:,1].copy()
    blue = image[:,:,0].copy()

    image[:,:,2] = blue
    image[:,:,1] = green
    image[:,:,0] = red

    return image

image = cv2.imread("../../imori.jpg")#读取影像,以bgr的顺序排列
image = bgr2rgb(image)

cv2.imshow('rgb_image',image)
cv2.waitKey(0)
cv2.destroyAllWindows()

