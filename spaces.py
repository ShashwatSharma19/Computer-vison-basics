
import cv2 as cv 
import matplotlib.pyplot as plt 
img = cv.imread('Photos/park.jpg')

cv.imshow('BOSTON', img )
# plt.imshow(img)
# plt.show()



#BGR to grayscale 
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)

#converting to HSV format 

hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV', hsv)

#BGR to L+a+b
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow('LAB', lab)

#BGR to rgb

rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('RGB', rgb)

#we cannot convert grayscale to hsv directly, to do that we have to 
hsv_bgr =  cv.cvtColor(hsv, cv.COLOR_HSV2BGR)
cv.imshow('HSV-->BGR', hsv_bgr)


lab_bgr =  cv.cvtColor(lab, cv.COLOR_LAB2BGR)
cv.imshow('LAB-->BGR', lab_bgr)





cv.waitKey(0)