
import cv2 
import numpy as np 
import matplotlib.pyplot as plt 


img = cv2.imread('silversurfer2.webp') 
plt.imshow(img) 
plt.show() 

# Apply kernel for embossing 
emboss_kernel = np.array([[-1, 0, 0], 
					[0, 0, 0], 
					[0, 0, 1]]) 


emboss_img = cv2.filter2D(src=img, ddepth=-1, kernel=emboss_kernel) 

 
plt.imshow(emboss_img) 
plt.show()
