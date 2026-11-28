import cv2
import numpy as np

def enhance(frame):
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    gray=cv2.GaussianBlur(gray,(5,5),0)
    return cv2.createCLAHE(2.0,(8,8)).apply(gray)

def segment(frame):
    gray=enhance(frame)
    response=np.zeros_like(gray)
    for size in (9,17,25):
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(size,size))
        response=np.maximum(response,cv2.morphologyEx(gray,cv2.MORPH_BLACKHAT,k))
    _,mask=cv2.threshold(response,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    return mask

def overlay(frame,mask):
    out=frame.copy()
    out[mask>0]=(0,255,0)
    return cv2.addWeighted(frame,.7,out,.3,0)
