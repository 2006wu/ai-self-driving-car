#!/usr/bin/env python3
''' JLL  2025.3.11
from /home/jinn/openpilot/tools/joystick/Yolo.py
root@localhost:/data/openpilot/tools/joystick$ python YoloC2C.py
'''
import numpy as np
from PIL import Image

if __name__ == '__main__':
  img = Image.open('preview.png')
  img.show()  # show on PC but not C2C
  img = img.resize((640, 416))
  #print("#--- img.size(w, h):", img.size)  #--- img.size(w, h): (640, 416)
  img.show()
  img = np.array(img)
  print("#--- img.shape(h, w, c):", img.shape)
  #runYolo(img)
