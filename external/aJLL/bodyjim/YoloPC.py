#!/usr/bin/env python3
''' JLL  2025.2.24 - 2026.4.10
from /openpilot/aJLL/bodyjim/follow_human.py
     /openpilot/aJLL/ModelB6/simulatorB6.py
(sconsvenv) jinn@Liu:~/openpilot/aJLL/bodyjim$ python YoloPC.py
'''
import ast
import cv2
import onnx
import pygame
import time
import numpy as np
import onnxruntime as ort  # ONNX Runtime is a high-performance inference engine for deploying ONNX models to production.
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# YOLOv5 Parameters
INPUT_SHAPE = (640, 416)  # img (width, height)
MODEL_FILE = Path(__file__).parent / 'yolov5n_flat.onnx'
  # YOLOv5n (nano), the smallest version in YOLOv5 family designed for edge and mobile devices,
  #   was primarily pre-trained on the MS COCO (Common Objects in Context) dataset.
  # YOLO Object Detection Explained: A Beginner's Guide
  # Ultralytics YOLOv5 Architecture

onnx_file = MODEL_FILE
if onnx_file.exists():
  print("Yolo exists:", onnx_file)
else:
  yolo_url = 'https://github.com/YassineYousfi/yolov5n.onnx/releases/download/yolov5n.onnx/yolov5n_flat.onnx'
  urllib.request.urlretrieve(yolo_url, onnx_file)

def xywh2xyxy(x):
  y = x.copy()
  y[:, 0] = x[:, 0] - x[:, 2] / 2  # top left x
  y[:, 1] = x[:, 1] - x[:, 3] / 2  # top left y
  y[:, 2] = x[:, 0] + x[:, 2] / 2  # bottom right x
  y[:, 3] = x[:, 1] + x[:, 3] / 2  # bottom right y
  return y

def compute_iou(box, boxes, box_area, boxes_area):
  # adapted from https://gist.github.com/CMCDragonkai/1be3402e261d3c239a307a3346360506
  assert boxes.shape[0] == boxes_area.shape[0]
  ys1 = np.maximum(box[0], boxes[:, 0])
  xs1 = np.maximum(box[1], boxes[:, 1])
  ys2 = np.minimum(box[2], boxes[:, 2])
  xs2 = np.minimum(box[3], boxes[:, 3])
  intersections = np.maximum(ys2 - ys1, 0) * np.maximum(xs2 - xs1, 0)
  unions = box_area + boxes_area - intersections
  ious = intersections / unions
  return ious

def non_max_suppression(boxes, scores, threshold):
  # adapted from https://gist.github.com/CMCDragonkai/1be3402e261d3c239a307a3346360506
  assert boxes.shape[0] == scores.shape[0]
  ys1 = boxes[:, 0]
  xs1 = boxes[:, 1]
  ys2 = boxes[:, 2]
  xs2 = boxes[:, 3]
  areas = (ys2 - ys1) * (xs2 - xs1)
  scores_indexes = scores.argsort().tolist()
  boxes_keep_index = []
  while len(scores_indexes):
    index = scores_indexes.pop()
    boxes_keep_index.append(index)
    if not len(scores_indexes):
      break
    ious = compute_iou(boxes[index], boxes[scores_indexes], areas[index], areas[scores_indexes])
    filtered_indexes = set((ious > threshold).nonzero()[0])
    scores_indexes = [
      v for (i, v) in enumerate(scores_indexes)
      if i not in filtered_indexes
    ]
  return np.array(boxes_keep_index)

def nms(prediction, conf_thres=0.3, iou_thres=0.45):
    #print(f"shape: {prediction.shape}")  # shape: (1, 16380, 85) for run1()
  prediction = prediction[prediction[..., 4] > conf_thres]
  boxes = xywh2xyxy(prediction[:, :4])
  res = non_max_suppression(boxes, prediction[:, 4], iou_thres)
  result_boxes = []
  result_scores = []
  result_classes = []
  for r in res:
    result_boxes.append(boxes[r])
    result_scores.append(prediction[r, 4])
    result_classes.append(np.argmax(prediction[r, 5:]))
  return np.c_[result_boxes, result_scores, result_classes]  # "column-wise" concatenation


class YoloRunner:
  def __init__(self):
    model = onnx.load(onnx_file)
    classes_dict = ast.literal_eval(model.metadata_props[0].value)
      #print("#--- classes_dict =", classes_dict)
        #--- classes_dict = {0: 'person', 1: 'bicycle', 2: 'car', 3: 'motorcycle', 4
      # Abstract Syntax Trees.literal_eval evaluates a string containing a Python literal or a container object.
      # Python literal structures: strings, bytes, numbers, tuples, lists, dicts, sets, booleans, None, bytes and sets.
    self.classes = [classes_dict[i] for i in range(len(classes_dict))]
    print("#--- len(self.classes) =", len(self.classes))  # = 80
    providers = ['CUDAExecutionProvider'] if ort.get_device() == 'GPU' else ['CPUExecutionProvider']
      #print("#--- ort.get_device() =", ort.get_device())  #--- ort.get_device() = CPU
    self.infer = ort.InferenceSession(onnx_file, providers=providers)
      #print(f"input shape: {self.infer.get_inputs()[0].shape}")  # shape: [1, 3, 416, 640]

  def preprocess_image(self, img):
    img = cv2.resize(img, INPUT_SHAPE)  # (416, 640, 3) second resize for img or video
    img = np.expand_dims(img, 0).astype(np.float32)  # (1, 416, 640, 3)
    img = img.transpose(0, 3, 1, 2)  # (1, 3, 416, 640)
    img /= 255 # 0-255 -> 0-1
    return img

  def run(self, img):  # img.shape: (480, 640, 3)
    img = self.preprocess_image(img)  # (1, 3, 416, 640)
    results = self.infer.run(None, {'image': img})
      #print("  # len(results):", len(results))  # len(results): 1 (list)
      #print(f"shape: {results[0].shape}")  # shape: (1, 1392300): flat output
      # COCO dataset output: [batch_size, num_predictions, 5 + num_classes = 5+80]
      # YOLOv5 models use 3 multi-scale outputs at strides 8, 16 and 32
    res = nms(results[0].reshape(1, 16380, 85))  # 1392300 = 16380×85
      # Total anchor boxes: 16380 = 5460 cells * 3 anchors, 5460 = 80*52 + 40*26 + 20*13, 80 = 640/8, 52 = 416/8
    print(f"shape: {res.shape}")  # shape: (10, 6) for run1()
    return [
      {
        "pred_class": self.classes[int(opt[-1])],
        "prob": opt[-2],
        "pt1": opt[:2].astype(int).tolist(),
        "pt2": opt[2:4].astype(int).tolist()
      }
      for opt in res
    ]

def runYolo1(img1, img):
  yolo = YoloRunner()
  outputs = yolo.run(img1)
    #print("#--- outputs:", outputs)
    #--- outputs: [{'pred_class': 'car', 'prob': 0.846263587474823, 'pt1': [534, 183], 'pt2': [640, 224]}, {'pred_class': 'car', 'prob': 0.7400893568992615, 'pt1': [376
    #print("#--- len(outputs):", len(outputs))  # = 10
    #print("#--- len(outputs[0]):", len(outputs[0]))  # = 4
    #pt1, pt2 = outputs[0]["pt1"], outputs[0]["pt2"]
    #print("#--- pt1, pt2:", pt1, pt2)  # [534, 183] [640, 224]
  img2 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)  # cv2 reads images in BGR format (not RGB)

  plt.clf()  # clear figure
  plt.subplot(121)  # 121: 1 row, 2 columns, 1st sub-figure
  plt.imshow(img2)  # Merge raw image and plot together
  plt.axis('off')
  plt.subplot(122)
  for i in range(len(outputs)):
    pt1, pt2 = outputs[i]["pt1"], outputs[i]["pt2"]
    w, h = abs(pt1[0] - pt2[0]), abs(pt1[1] - pt2[1])
    plt.gca().add_patch(Rectangle((pt1[0], pt1[1]), w, h, edgecolor='r', facecolor='none'))
  plt.imshow(img2)
  plt.axis('off')

  cv2.imshow('Image Window', img)
  cv2.waitKey(1000)

  plt.show()
  input("Press ENTER to close Frame # ...")
  if cv2.waitKey(1000) == 27:   # if ENTER is pressed
    cv2.destroyAllWindows()
  cv2.destroyAllWindows()

def runYolo(img1):
  yolo = YoloRunner()
  outputs = yolo.run(img1)
  img2 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)  # cv2 reads images in BGR format (not RGB)
  plt.clf()  # clear figure
  plt.subplot(121)  # 121: 1 row, 2 columns, 1st sub-figure
  plt.imshow(img2)  # Merge raw image and plot together
  plt.axis('off')
  plt.subplot(122)
  for i in range(len(outputs)):
    pt1, pt2 = outputs[i]["pt1"], outputs[i]["pt2"]
    w, h = abs(pt1[0] - pt2[0]), abs(pt1[1] - pt2[1])
    plt.gca().add_patch(Rectangle((pt1[0], pt1[1]), w, h, edgecolor='r', facecolor='none'))
  plt.imshow(img2)
  plt.axis('off')
  plt.show()

def run1():
  img = cv2.imread('preview.png')
    #print("# (height (y), width (x), channels):", img.shape)  # (874, 1164, 3)
  img1 = cv2.resize(img, INPUT_SHAPE)
    # img2.shape: (416, 640, 3) = (fy, fx, _), f: scaling factor by interpolation
  runYolo1(img1, img)

def run2():
  video = '/home/jinn/dataB6/UHD--2018-08-02--08-34-47--37/video.hevc'
  cap = cv2.VideoCapture(video)
  try:
    while True:
      ret, img = cap.read()
      if img is not None:
        img = cv2.resize(img, INPUT_SHAPE)
        runYolo(img)
    if cv2.waitKey(10) == 27:
      cv2.destroyAllWindows()
  except KeyboardInterrupt:
    print("Interrupt")
  finally:
    cap.release()
    cv2.destroyAllWindows()

def run3():
  cap = cv2.VideoCapture(0)  # 0: default/first camera
  try:
    while True:
      ret, img = cap.read()  # img.shape: (480, 640, 3)
      if img is not None:
        runYolo(img)
  except KeyboardInterrupt:
    print("Interrupt")
  finally:
    cap.release()
    cv2.destroyAllWindows()

def make_action(x_center, img_width):
  center_offset = x_center - img_width / 2
  speed = 0.3  # fix forward speed
  turn = -center_offset / (img_width / 2) * 0.5  # left/right turn angle
  return [round(speed, 2), round(turn, 2)]

def run4():
  screen = pygame.display.set_mode((640, 480))
  cap = cv2.VideoCapture(0)
  yolo = YoloRunner()
  try:
    while True:
      ret, img = cap.read()
      if not ret:
        print("Carema Failed")
        break
      outputs = yolo.run(img)
      action = [0.0, 0.0]
      for i in range(len(outputs)):
        if outputs[i]['pred_class'] == 'person':
            #print("#--- i, outputs[i]['pred_class'] =", i, outputs[i]['pred_class'])
            #--- i, outputs[i]['pred_class'] = 1 person
          pt1, pt2 = outputs[i]["pt1"], outputs[i]["pt2"]
          cx = int((pt1[0] + pt2[0]) /2 )
          cy = int((pt1[1] + pt2[1]) /2 )
          cv2.rectangle(img, (pt1[0], pt1[1]), (pt2[0], pt2[1]), (0, 255, 0), 2)
          cv2.circle(img, (cx, cy), 5, (0, 0, 255), -1)
          action = make_action(cx, img.shape[1])  # img.shape: (480, 640, 3)
          break
      print(f"Action: {action}")
      img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # img_rgb.shape: (480, 640, 3)
      surface = pygame.surfarray.make_surface(np.rot90(img_rgb))  # np.rot90(img_rgb).shape: (640, 480, 3)
      screen.blit(surface, (0, 0))
      pygame.display.update()
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          raise KeyboardInterrupt
      time.sleep(0.03)
  except KeyboardInterrupt:
    print("Interrupt")
  finally:
    cap.release()
    pygame.quit()

if __name__ == '__main__':  # run yolo
  run1()  # on img, show by plt
  #run2()  # on video, type ctrl c to quit
  #run3()  # on PC camera
  #run4()  # on camera, show by pygame
