import cv2 as cv
camera = cv.VideoCapture(0)
if not camera.isOpened():
    print("Error: Camera not opened")
else:
    # Your code here
    camera.release()
