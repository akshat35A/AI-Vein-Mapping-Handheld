import argparse,time,cv2
from vision import segment,overlay
from quality import assess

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
            start=time.perf_counter()
            q=assess(frame)
            out=overlay(frame,segment(frame)) if q['usable'] else frame.copy()
            ms=(time.perf_counter()-start)*1000
            cv2.putText(out,f"Experimental | {ms:.1f} ms | quality {q['usable']}",(10,25),0,.5,(0,0,255),1)
            cv2.imshow('Nonclinical visualization',out)
            if cv2.waitKey(1)&255==ord('q'): break
    finally:
        cap.release()
        cv2.destroyAllWindows()
if __name__=='__main__': main()
