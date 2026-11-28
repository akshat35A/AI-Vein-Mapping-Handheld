"""Optional ONNX segmentation inference; no trained weights supplied."""
import cv2
import numpy as np
class Segmenter:
    def __init__(self,path):
        self.net=cv2.dnn.readNetFromONNX(path)
    def predict(self,frame):
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        blob=cv2.dnn.blobFromImage(gray,1/255.,(256,256))
        self.net.setInput(blob)
        logits=self.net.forward()
        if logits.shape!=(1,1,256,256):
            raise ValueError('Expected NCHW single-channel logits')
        prob=1/(1+np.exp(-np.clip(logits[0,0],-30,30)))
        return cv2.resize((prob>.5).astype(np.uint8)*255,(frame.shape[1],frame.shape[0]),interpolation=cv2.INTER_NEAREST)
