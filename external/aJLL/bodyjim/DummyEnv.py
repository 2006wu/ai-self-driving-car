'''  JLL, 2025.3.31
for 250402
from 2503汪家丞Report1
'''
import numpy as np

class DummyEnv():
  def step(self, action):
    return(
      {"cameras": {"driver": np.zeros((480, 640, 3), dtype=np.uint8)}},
      0,
      False,
      {},
      None
    )
  def reset(self):
    return {"cameras": {"driver": np.zeros((480, 640, 3), dtype=np.uint8)}}, None
  def render(self): pass
  def close(self): pass
