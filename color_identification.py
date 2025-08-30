# Importing the libraries OpenCV and numpy 
import cv2 
import numpy as np 

# Read the image
img = cv2.imread("shapes.jpg")  # Make sure the image is in the same directory or provide the full path

# Check if the image was loaded successfully
if img is None:
    print("Error: Could not read image. Please check the image path.")
    exit()

# Resizing the image 
image = cv2.resize(img, (700, 600)) 

# Convert Image to Image HSV 
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV) 

# Defining lower and upper bound HSV values 
lower = np.array([50, 100, 100]) 
upper = np.array([70, 255, 255]) 

# Defining mask for detecting color 
mask = cv2.inRange(hsv, lower, upper) 

# Display Image and Mask
cv2.imshow("Original Image", image) 
cv2.imshow("Mask", mask) 

# Wait for a key press and close the windows
cv2.waitKey(0) 
cv2.destroyAllWindows()