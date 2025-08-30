import cv2 as cv 
import numpy as np 

blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('Blank', blank)


#painting the img a certain color 
# blank[:] = 0,0,255
# cv.imshow('Green',blank)

# blank[200:300, 300:400] = 0,0,255 #painting a certain area of the blank page
# cv.imshow('Green',blank)

#drawing a rectangle 
# cv.rectangle(blank, (0,0), (250,250), (0,255,0), thickness= 2) #use cv.FILLED or thickness =-1 for filling the rect with color
# cv.rectangle(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2), (0,255,0) , thickness= -1) # does the same thing 
# cv.imshow('Rectangle', blank)
# #Paint the image a certain color 

# cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2), 40, (0,0,255), 3)
# cv.imshow('Circle', blank)

# #drawing the line 
# cv.line(blank, (100,250),(300,400), (255,255,255) , thickness= 3)
# cv.imshow('Line', blank)

#writing text
cv.putText(blank, 'Hello, I am Shashwat!!', (0,255), cv.FONT_HERSHEY_COMPLEX_SMALL, 1.0,(0,255,0),2 )
cv.imshow('Text', blank)
cv.waitKey(0)