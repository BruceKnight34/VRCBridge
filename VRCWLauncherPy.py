import os
import sys
import subprocess
import random

MIDI = "LoopBe"

try:
    with open("midi.txt", "r") as file:
        device = file.read()
        MIDI = device

except:
    pass
print("Midi Device Name Search: " + MIDI)

if getattr(sys, 'frozen', False):
    file_path = os.path.dirname(sys.executable)
else:
    file_path = os.path.realpath(os.path.dirname(__file__))


if (len(sys.argv) > 1):
    world_path = sys.argv[1]
else:
    print("Error: No world specified!")
    sys.exit()

roomID = ""
for i in range(10):
    roomID += str(random.randint(0,9))

command = f'"{file_path}\\VRChat.exe" "--url=create?roomId={roomID}&hidden=true&name=BuildAndRun&url=file:///{world_path}" --watch-worlds --watch-avatars --no-vr --midi={MIDI}'
print (command)
subprocess.Popen(command, start_new_session=True)