import cv2 as cv 
import numpy as np

img = cv.imread('Photos/cats.jpg ')
cv.imshow('BOSTON', img )

#averaging
average = cv.blur(img, (3,3))
cv.imshow('Average blur', average)

#gausian blur 
gaus = cv.GaussianBlur(img, (7,7), 0)
cv.imshow('gausian blur', gaus )

gauss = cv.GaussianBlur(img, (3,3), 0)
cv.imshow('Gaussian Blur', gauss)

# Median Blur
median = cv.medianBlur(img, 3)
cv.imshow('Median Blur', median)

# Bilateral
bilateral = cv.bilateralFilter(img, 10, 35, 25)
cv.imshow('Bilateral', bilateral)


cv.waitKey(0)