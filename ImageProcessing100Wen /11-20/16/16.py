#Prewitt滤波器

import cv2
import numpy as np

def bgr2gray(img):
    r = img[:,:,2].copy()
    g = img[:,:,1].copy()
    b = img[:,:,0].copy()

    out = 0.2126 * r + 0.7152 * g + 0.0722 * b
    out = out.astype(np.uint8)

    return out

def prewitt_filter(img, K_size=3):
	if len(img.shape) == 3:
		H, W, C = img.shape
	else:
		img = np.expand_dims(img, axis=-1)
		H, W, C = img.shape

	# Zero padding
	pad = K_size // 2
	out = np.zeros((H + pad * 2, W + pad * 2), dtype=float)
	out[pad: pad + H, pad: pad + W] = gray.copy().astype(float)
	tmp = out.copy()

	out_v = out.copy()
	out_h = out.copy()

	## prewitt vertical kernel
	Kv = [[-1., -1., -1.],[0., 0., 0.], [1., 1., 1.]]
	## prewitt horizontal kernel
	Kh = [[-1., 0., 1.],[-1., 0., 1.],[-1., 0., 1.]]

	# filtering
	for y in range(H):
		for x in range(W):
			out_v[pad + y, pad + x] = np.sum(Kv * (tmp[y: y + K_size, x: x + K_size]))
			out_h[pad + y, pad + x] = np.sum(Kh * (tmp[y: y + K_size, x: x + K_size]))


	out_v = np.clip(out_v, 0, 255)
	out_h = np.clip(out_h, 0, 255)

	out_v = out_v[pad: pad + H, pad: pad + W].astype(np.uint8)
	out_h = out_h[pad: pad + H, pad: pad + W].astype(np.uint8)

	return out_v, out_h

img = cv2.imread("../../imori.jpg")
gray = bgr2gray(img)
out_v,out_h = prewitt_filter(gray,K_size=3)

cv2.imshow("result_v",out_v)
while cv2.waitKey(100) != 27:# loop if not get ESC
    if cv2.getWindowProperty('result_v',cv2.WND_PROP_VISIBLE) <= 0:
        break
cv2.destroyWindow('result_v')

cv2.imshow("result_h",out_h)
while cv2.waitKey(100) !=27:
    if cv2.getWindowProperty("result_h",cv2.WND_PROP_VISIBLE) <=0:
        break
cv2.destroyWindow("result_h")
cv2.destroyAllWindows()