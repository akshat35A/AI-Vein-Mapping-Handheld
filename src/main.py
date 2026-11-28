import argparse
import cv2
import numpy as np

def visualize(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8)).apply(gray)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))
    dark = cv2.morphologyEx(gray,cv2.MORPH_BLACKHAT,kernel)
    _, mask = cv2.threshold(dark,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    mask = cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    overlay = frame.copy()
    overlay[mask>0] = (0,255,0)
    return cv2.addWeighted(frame,0.7,overlay,0.3,0)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--camera',type=int,default=0)
    args=p.parse_args()
    cap=cv2.VideoCapture(args.camera)
    try:
        if not cap.isOpened(): raise RuntimeError('Camera unavailable')
        while True:
            ok,frame=cap.read()
            if not ok: break
            out=visualize(frame)
            cv2.putText(out,'EXPERIMENTAL - NOT FOR CLINICAL USE',(10,25),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,255),1)
            cv2.imshow('Vein contrast prototype',out)
            if cv2.waitKey(1)&255==ord('q'): break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__=='__main__': main()
