# VRCBridge

A simple to use, minimal code solution for connecting SAMMI to VRChat.

Built in Python and made into an .exe with Pyinstaller (Pyinstaller can trigger antivirus software, this is a false positive)

![Preview](https://github.com/BruceKnight34/VRCBridge/blob/main/Images/preview.png?raw=true)

## Disclaimer
I am releasing VRCBridge as is. I do not want to commit to a roadmap of development and new releases. The code is very simple, feel free to fork it and adapt it to your needs, as long as whatever you do is free and publicly available, as per the terms of the GPL-2 license this project is under.
## Features

+ Setting Toggles On Any Avatar
+ Sending Any OSC Messages To VRChat
+ Import/Play/Stop Dolly
+ Changing Avatars
+ Setting Height
+ Sending MIDI Messages To World (Note ON, Note Off, CC)
+ Launch Any .vrcw World In Offline Mode Without EAC
+ Automatic Re-Connecting In Case Of Crash
+ Portable (No Installation Required)
+ Extremely Simple
+ No Backdoors
+ Human Made, No AI Code
+ No AI Integration

## Instructions

+ SAMMI Installation
  1. Open SAMMI, click **SAMMI Bridge** >> **Install Extension** >> choose "**VRCBridge SAMMI.sef**"
  2. Click **SAMMI Bridge** >> **Open In Browser** (Make sure it connects properly)
  3. Open **VRCBridge.exe**
  5. Open **VRChat**, go to: **Radial Menu** >> **Options** >> **OSC** >> **Enabled**
  6. Use **New SAMMI Commands** To Interact With VRChat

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

[![Jinxxy Store](https://github.com/BruceKnight34/VRCBridge/blob/main/Images/previewStore.png?raw=true)](https://jinxxy.com/BruceKnight/products)

## Thanks

Original Icon from https://www.flaticon.com/

Thank you to [Raqayeen](https://github.com/raqayeen) for helping me setup the extension to app communication

Thank you to [Polar Pop](https://www.twitch.tv/the_polar_pop) for testing it on his streams
