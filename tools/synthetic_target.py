import cv2,numpy as np
im=np.full((480,640,3),180,np.uint8)
for a,b in [((320,450),(300,220)),((300,220),(160,60)),((300,220),(450,50)),((300,220),(500,300))]:
    cv2.line(im,a,b,(65,65,65),8)
cv2.imwrite('synthetic_target.png',im)
