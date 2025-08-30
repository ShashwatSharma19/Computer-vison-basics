import cv2 as cv

# Function to resize frame
def rescaleFrame(frame, scale=0.75):
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

# For resizing images (uncomment to use)
# img = cv.imread('Photos/cats.jpg')
# resized_img = rescaleFrame(img, scale=0.5)
# cv.imshow('Original Image', img)
# cv.imshow('Resized Image', resized_img)
# cv.waitKey(0)


# def changeRes(width, height):
#     #only works for live videos, not for stand alone videos 
#     capture.set(3,width)
#     capture(4,height)

# For resizing videos
capture = cv.VideoCapture('Videos/dog.mp4')

while True:
    isTrue, frame = capture.read()
    
    if not isTrue:  # Break if video ends or frame not read
        break
    
    frame_resized = rescaleFrame(frame, scale=0.2)
    cv.imshow('Original Video', frame)
    cv.imshow('Resized Video', frame_resized)
    
    if cv.waitKey(20) & 0xFF == ord('d'):  # Press 'd' to exit
        break

capture.release()
cv.destroyAllWindows()