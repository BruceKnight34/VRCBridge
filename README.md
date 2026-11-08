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

## Requirements

### Software:
+ For Setting Avatar Toggles: **OSC Toggled ON** In VRChat
+ For World Control: **LoopBe1**(Default), or **LoopMINI**

### Setup: 

+ World Control
  1. Install [LoopBe1](https://www.nerds.de/en/loopbe1.html) (NOT LoobBe30 or other. Read what you download) or [LoopMIDI](https://www.tobias-erichsen.de/software/loopmidi.html)
  2. (For LoopMIDI) Set the name of your virtual MIDI device to "VRCBridge"
  3. To listen for MIDI messages in your world check the official documentation [Link](https://creators.vrchat.com/worlds/udon/midi/realtime-midi/)

+ Launching .vrcw in Offline Mode Without EAC
  1. Put the VRCWLauncher next to VRChat.exe
  2. (For LoopMIDI) Create a text file called "midi" ("midi.txt") next to VRCLauncher, and write "VRCBRidge" (without the quotes) inside of it
  3. Set default app for .vrcw to the VRCWLauncher
  4. Double click on any .vrcw file

+ Toggle Controls
  1. In VRChat, go to: Radial Menu >> **Options** >> **OSC** >> **Enabled**

## Instructions

1. Open SAMMI and install a new extension from file --> "**VRCBridge SAMMI.sef**"
2. Open **SAMMI Bridge**
3. Open **VRCBridge.exe**
4. Use **New SAMMI Commands** To Interact With VRChat



## TLDR Code Preview
### Server Side:
```
[...]
async def echo(websocket):
    global osc_client
    global midiout

    async for message in websocket:
        now = strftime("%I:%M:%S %p", localtime())
        msg = json.loads(message)
        
        # --- OSC Message ---
        if "/" in str(msg[0]):
            print(f"[{now}] Sending OSC Message {str(msg)}")
            
            try:
                osc_client.send_message(*msg)
            except Exception as e:
                print("OSC Message could not be sent! " + str(e.args))
        
        # --- MIDI Message ---
        else:
            midi = [int(msg[0]), int(msg[1]), int(msg[2])]
            print(f"[{now}] Sending MIDI Message {str(msg)}")
            
            try:
                midiout.send_message(midi)
            except Exception as e:
                print("MIDI Message could not be sent! " + str(e.args))

[...]
server = await serve(echo, "localhost", 8081)
await server.serve_forever()
[...]

```
## SAMMI Side

```
[...]

function VRCSetParameter(parameter,value){
    console.log("Sending parameter", parameter, value);
    var VariableValue;
    
    if (value.includes(".")){
        VariableValue = parseFloat(value)
    }
    else if(value.toLowerCase().includes("true")){
        VariableValue = true
    }
    else if(value.toLowerCase().includes("false")){
        VariableValue = false
    }
    else{
        VariableValue = parseInt(value)
    }
    
    soc.send(JSON.stringify([parameter, VariableValue]));
}

function VRCSendMidi(a,b, c){
    console.log("Sending MIDI", a,b,c);
    soc.send(JSON.stringify([a, b, c]));
}

// ----------------------------
// ---------- SYSTEN ----------
// ----------------------------


// ---------- Bridge Interaction ----------

function ToggleAlerts(){
    element = document.getElementById("VRCBridgeAlertButton")
    if (alerts){
        element.innerHTML = "Enable Alerts";
        alerts = false;
    }
    else{
        element.innerHTML = "Disable Alerts";
        alerts = true;
    }
}

// ---------- Websocket Communication ----------

function socketStart(firstTime = false){
    if (firstTime){
        connected = false;                          
        alerts = true;
    }
    soc = new WebSocket('ws://localhost:8081');
    soc.addEventListener('open', socketOpenListener);
    soc.addEventListener('close', socketCloseListener);
}
 
const socketOpenListener = (event) => {
    if (alerts){
        SAMMI.alert("VRCBridge CONNECTED!");
    }
    connected = true;

    element = document.getElementById("VRCBridgeInfo")
    element.style = "color:green;"
    element.innerHTML = "Connected!"
};

const socketCloseListener = (event) => {
    if (soc) {
        if (connected){
            if (alerts){
                SAMMI.alert('VRCBridge Disconnected! Attempting to reconnect...');
            }
            
            element = document.getElementById("VRCBridgeInfo")
            element.style = "color:red;"
            element.innerHTML = "Disconnected! Attempting to reconnect..."
        }
    }
    setTimeout(socketStart, 1000)
};

```

## VRCW Launcher

```
[...]

command = f'"{file_path}\\VRChat.exe" "--url=create?roomId={roomID}&hidden=true&name=BuildAndRun&url=file:///{world_path}" --watch-worlds --watch-avatars --no-vr --midi={MIDI}'
subprocess.Popen(command, start_new_session=True)
```

## Thanks

Original Icon from https://www.flaticon.com/

Thank you to [Raqayeen](https://github.com/raqayeen) for helping me setup the extension to app communication
