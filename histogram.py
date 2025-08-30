import cv2 as cv 
import matplotlib.pyplot as plt
import numpy as np 

# A histogram counts how many pixels have each possible intensity value 
#For grayscale images, it shows the frequency of pixel values (0 to 255).
#For color images, we compute histograms for each channel (B, G, R).

img = cv.imread('Photos/cats.jpg')
cv.imshow('CATS', img)

blank = np.zeros(img.shape[:2], dtype = 'uint8')

circle= cv.circle(blank,(img.shape[1]//2 , img.shape[0]//2), 100, 255, -1)


gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('GRAY', gray)

mask = cv.circle(blank, (img.shape[1]//2, img.shape[0]//2), 100, -1)
cv.imshow('Masked', mask)

# GRayscale histogram
mask = None
gray_hist = cv.calcHist([gray], [0], mask, [256], [0,256] )

plt.figure()
plt.title('Grayscale Histogram')
plt.xlabel('Bins')  # the no. of bins across the x axis basically represent the intervals of pixel intensities 
plt.ylabel('# of pixels')
plt.plot(gray_hist)
plt.xlim([0,256])
plt.show()

cv.waitKey(0)

#topics left:
#thresholding images/binarizing images 
#edge detections 

