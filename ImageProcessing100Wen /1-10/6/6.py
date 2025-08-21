#减色处理

import cv2

def reduce(img):
    out = img.copy()
    out = out // 64 * 64 + 32

    return out

img = cv2.imread("../../imori.jpg")
img = reduce(img)

cv2.imshow("reduce_img",img)
cv2.waitKey()
cv2.destroyAllWindows()
