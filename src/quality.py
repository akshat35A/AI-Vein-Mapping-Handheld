import cv2
def assess(frame):
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    brightness=float(gray.mean())
    sharpness=float(cv2.Laplacian(gray,cv2.CV_64F).var())
    return {'brightness':brightness,'sharpness':sharpness,
            'usable':25<brightness<230 and sharpness>20}
