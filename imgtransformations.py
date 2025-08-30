import cv2 as cv 
import numpy as np

img = cv.imread('Photos/park.jpg')
cv.imshow('Boston', img)

#translation
def translate(img, x,y):
    transMat = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1], img.shape[0])
    return cv.warpAffine(img, transMat, dimensions )


# -x --> left
# -y --> Up
# x --> right
# Y --> DOWN 

translated = translate(img, -100, 100)
cv.imshow('Translated', translated)

#rotation
def rotate(img, angle, rotPoint=None):
    (height,width) = img.shape[:2]

    if rotPoint is None:
        rotPoint = (width//2, height//2)

        rotMat = cv.getRotationMatrix2D(rotPoint, angle, 1.0)
        dimensions = (width,height)

        return cv.warpAffine(img,rotMat, dimensions)

rotated = rotate(img, -45) # negative for clockwise
cv.imshow('Rotated', rotated)

rr = rotate(rotated,-90)
cv.imshow("rotated rotates", rr)
 

 #resizing 
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow('Resized',resized)

#flipping
flip = cv.flip(img,0) # 0 implies flipping img vertically 
# 1 will imply horizontal and -1 will do both (flip horizonatal and vertical)


#cropped
cropped = img[200:400, 300,400]
cv.imshow('Cropped', cropped)

cv.waitKey(0)