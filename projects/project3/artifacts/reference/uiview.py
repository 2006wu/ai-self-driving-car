#!/usr/bin/env python3
''' JLL  2025.3.14 - 2026.1.8
250311:
--- OK C2C: root@localhost:/data/openpilot/tools/joystic$ python uiview.py
--- OK C2C Run: supercombo.thneed+modeld+camerad+uiview.py
    1. C2C: boot: press 2 side buttons => Network => WiFi IP: 10.0.0.20
       reboot: press small side button
    2. Google: Connecting to GitHub using SSH => Generate a New SSH Key Pair
       => jinn@Liu:~/.ssh$ ls => id_ed25519  id_ed25519.pub
       => :~$ ssh -T git@github.com => git@github.com: Permission denied (publickey).
       => Copy the contents of id_ed25519.pub to https://github.com/settings/ssh/new
       => Sign in to GitHub > https://github.com/settings/ssh/new > My iPhone > TOTP Authenticator
          > 444115 > jinnliu GitHub > Authentication code: 444115 > JL (jinnliu) > Add new SSH Key
          > :~/.ssh$ gedit id_ed25519.pub > Copy the contents of id_ed25519.pub
          > Paste it to "Key" > Click "Add SSH key" > :~$ ssh -T git@github.com
          > Hi jinnliu! You've successfully authenticated, but GitHub does not provide shell access.
          > C2C SSH Keys: ADD jinnliu > :~$ ssh root@10.0.0.20 > OK
    3. PC: (sconsvenv) jinn@Liu:~/openpilot$ ssh root@10.0.0.20
       The authenticity of host '10.0.0.20 (10.0.0.20)' can't be established.
       ECDSA key fingerprint is SHA256:5peozHRu3R3E8OzoS4dwhHBlWJX3v8EbjBq90zpCCEE.
       Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
    4. C2C: root@localhost:/data/openpilot$ tmux at
       type ` then c (` c) => in bash 1 => type exit => bash 0 => ` c
       => bash 1 => type `` (twice) to switch between 0 and 1
       => bash 0: type ctrl c (to kill all processes) => bash 1 =>
       root@localhost:/data/openpilot/tools/joystick$ python uiview.py
       => C2C Screen: Green Path
       => OK Run: supercombo.thneed + modeld + camerad + uiview.py
    5. Try 1: Run PC: /dataB6/UHD--2018-08-02--08-34-47--32/video.hevc => C2C Drving on Road
    6. Try 2: Install "FileZilla" (Fz) => C2C: Rename to uiview_old.py => PC: Change uiview.py
              => Fz => New uiview.py to C2C => New thing on C2C?
              => C2C: Rename uiview_old.py to uiview.py
    7. Read all output messages + this code
'''
import time

from cereal import car, log, messaging
from common.params import Params
from selfdrive.manager.process_config import managed_processes

if __name__ == "__main__":
  CP = car.CarParams(notCar=True)
  Params().put("CarParams", CP.to_bytes())

  procs = ['camerad', 'ui', 'modeld', 'calibrationd']
  for p in procs:
    managed_processes[p].start()

  pm = messaging.PubMaster(['controlsState', 'deviceState', 'pandaStates', 'carParams'])

  msgs = {s: messaging.new_message(s) for s in ['controlsState', 'deviceState', 'carParams']}
  msgs['deviceState'].deviceState.started = True
  msgs['carParams'].carParams.openpilotLongitudinalControl = True

  msgs['pandaStates'] = messaging.new_message('pandaStates', 1)
  msgs['pandaStates'].pandaStates[0].ignitionLine = True
  msgs['pandaStates'].pandaStates[0].pandaType = log.PandaState.PandaType.uno

  try:
    while True:
      time.sleep(1 / 100)  # continually send, rate doesn't matter
      for s in msgs:
        pm.send(s, msgs[s])
  except KeyboardInterrupt:
    for p in procs:
      managed_processes[p].stop()
