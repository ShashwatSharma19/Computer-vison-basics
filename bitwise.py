#bitwise operations are  imp for masking, image composition, and pixel-level manipulations in OpenCV
import cv2 as cv 
import numpy as np

blank = np.zeros((400,400), dtype = 'uint8')

rectangle = cv.rectangle(blank.copy(), (30,30), (370, 370), 255, -1)
circle = cv.circle(blank.copy(), (200,200), 200, 255, -1)

cv.imshow('Rectangle', rectangle)
cv.imshow('circle', circle)

#bitwise AND (for intersecting regions)
bitwise_AND =  cv.bitwise_and(rectangle, circle)
cv.imshow('BITWISE_AND', bitwise_AND)

#bitwise_OR(for non-intersecting and intersecting regions)
bitwise_OR =  cv.bitwise_or(rectangle, circle)
cv.imshow('BITWISE_OR', bitwise_OR)

#bitwise_XOR(for non-intersecting regions)
bitwise_XOR =  cv.bitwise_xor(rectangle, circle)
cv.imshow('BITWISE_XOR', bitwise_XOR)

#bitwise_NOT
#bitwise_OR(for non-intersecting and intersecting regions)
Rectangle_NOT = cv.bitwise_not(rectangle, circle)
cv.imshow('RECTANGLE_NOT', Rectangle_NOT)


cv.waitKey(0)