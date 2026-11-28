import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import numpy as np
from vision import segment,overlay
from quality import assess
class VisionTests(unittest.TestCase):
    def test_shapes(self):
        frame=np.full((128,128,3),150,np.uint8)
        mask=segment(frame)
        self.assertEqual(mask.shape,(128,128))
        self.assertEqual(overlay(frame,mask).shape,frame.shape)
        self.assertFalse(assess(frame)['usable'])
    def test_dark(self):
        self.assertFalse(assess(np.zeros((64,64,3),np.uint8))['usable'])
if __name__=='__main__': unittest.main()
