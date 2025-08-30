import cv2

# 1. Read the image (BGR format by default)
img= cv2.imread('Photos/park.jpg')

# 2. Convert to grayscale
gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#blur
blur = cv2.GaussianBlur(img , (9,9), cv2.BORDER_DEFAULT)
cv2.imshow('Blur', img)

# Edge cascade
canny = cv2.Canny(blur, 125,175)
cv2.imshow('Canny edges', canny)

#Dilating the image
dilated = cv2.dilate(canny, (7,7), iterations=3)
cv2.imshow('Dilated', dilated)

#Eroding 
eroded = cv2.erode(dilated, (3,3), iterations=1 )
cv2.imshow('Eroded', eroded)

#Resize
res  = cv2.resize(img, (500,500), interpolation=cv2.INTER_CUBIC)
cv2.imshow('Resized', res)

#cropping 
cropped = img[50:200, 200:400]
cv2.imshow('Cropped')


# 3. Display/Save results
cv2.imshow('Original', img)
cv2.waitKey(0)
cv2.destroyAllWindows()