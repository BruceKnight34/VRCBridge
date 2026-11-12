# VRCBridge

A simple to use, minimal code solution for connecting SAMMI to VRChat.

Built in Python and turned into an .exe with Pyinstaller (This used to trigger Antivirus software. Build it from source yourself if this bothers you)
![Preview](https://github.com/BruceKnight34/VRCBridge/blob/main/preview.png?raw=true)
## Features

+ Setting Toggles On Any Avatar Through SAMMI
+ Sending Any OSC Messages To VRChat
+ Sending MIDI Messages To World (Note ON, Note Off, CC)
+ Launch Any .vrcw World In Offline Mode Without EAC
+ Automatic Re-Connecting And Crash Recovery
+ Portable (No Installation Required)
+ Extremely Simple
+ No Backdoors
+ Human Made, No AI Code
+ No AI Integration

## Instructions

1. Open SAMMI and install a new extension from file --> "**VRCBridge SAMMI.sef**"
2. Open **SAMMI Bridge**
3. Open **VRCBridge.exe**
4. In VRChat, go to: Radial Menu >> **Options** >> **OSC** >> **Enabled**
5. Use **New SAMMI Commands** To Interact With VRChat

+ World Control
  1. Install [LoopMIDI](https://www.tobias-erichsen.de/software/loopmidi.html) or [LoopBe1](https://www.nerds.de/en/loopbe1.html) (**NOT LoobBe30** or other. Read what you download)
  2. (For LoopMIDI) Set the name of your virtual MIDI device to "VRCBridge"
  3. To listen for MIDI messages in your world check the official documentation [Link](https://creators.vrchat.com/worlds/udon/midi/realtime-midi/)
  4. You can use a custom MIDI device instead of LoopMIDI/LoopBe1 by making a "midi.txt" file next to the .exe and writing a word from the midi device's name inside 

+ Launching .vrcw World in Offline Mode Without EAC
  1. Put the VRCWLauncher next to VRChat.exe
  2. (For LoopMIDI) Create a text file called "midi" next to VRCLauncher, and write "VRCBRidge" (without the quotes) inside of it
  3. Set default app for .vrcw to the VRCWLauncher
  5. Double click on any .vrcw file to load into that VRChat world in offline mode without EAC
  6. To find your [Build & Test](https://creators.vrchat.com/worlds/udon/using-build-test/) .vrcw files, go to "C:\Users\USER_NAME\AppData\LocalLow\VRChat\VRChat\Worlds"

## Consider Supporting
This app is and will always remain free. If you like it, consider checking out some of my other stuff!

[![Jinxxy Store](https://github.com/BruceKnight34/VRCBridge/blob/main/previewStore.png?raw=true)](https://jinxxy.com/BruceKnight/products)

## Thanks

Original Icon from https://www.flaticon.com/

Thank you to [Raqayeen](https://github.com/raqayeen) for helping me setup the extension to app communication

Thank you to [Polar Pop](https://www.twitch.tv/the_polar_pop) for testing it on his streams
