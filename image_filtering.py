import cv2 
import numpy as np 
import matplotlib.pyplot as plt 

# Reading the image from the disk using cv2.imread() function 
# Showing the original image using matplotlib library function plt.imshow() 
img = cv2.imread('silversurfer2.webp') 
plt.imshow(img) 
plt.show() 

# Kernel for box blur filter 
# It is a unity matrix which is divided by 9 
box_blur_ker = np.array([[0.1111111, 0.1111111, 0.1111111], 
					[0.1111111, 0.1111111, 0.1111111], 
					[0.1111111, 0.1111111, 0.1111111]]) 

 
Box_blur = cv2.filter2D(src=img, ddepth=-1, kernel=box_blur_ker) 

plt.imshow(Box_blur) 
plt.show()
