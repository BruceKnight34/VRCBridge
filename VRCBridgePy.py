import asyncio
from vrchat_oscquery.common import vrc_client
from websockets.asyncio.server import serve
import json
from time import localtime, strftime
import rtmidi

VERSION = 1.1
MATCH_MIDI = ["VRCBridge", "LoopBe", "LoopMIDI"]

async def echo(websocket):
    global osc_client
    global midiout

    async for message in websocket:
        now = strftime("%I:%M:%S %p", localtime())
        msg = json.loads(message)
        
        # --- OSC Message ---
        if "/" in str(msg[0]):
            
            try:
                match msg[2]:
                    case "b":
                        msg[1] = bool(msg[1])
                    case "i":
                        msg[1] = int(msg[1])
                    case "f":
                        msg[1] = float(msg[1])
                    case "s":
                        msg[1] = str(msg[1])
                    case "p":
                        msg[1] = str(msg[1])
            except:
                pass

            print(f"[{now}] Sending OSC Message [{str(msg[0])}, {str(msg[1])}]")
            
            try:
                osc_client.send_message(msg[0], msg[1])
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


async def main():

    ## -- Global variables --
    global osc_client
    global midiout
    global MATCH_MIDI

    ## -- Setup MIDI port --
    print("VRC Bridge by BruceKnight: Starting Server...")
    
    midiout = rtmidi.MidiOut()
    available_ports = midiout.get_ports()
    portName = ""

    ## -- Override MIDI Device --
    try:
        with open("midi.txt", "r") as file:
            device = file.read()
            MATCH_MIDI = [device]
    except:
        pass

    # Find first matching MIDI device name
    for midi in MATCH_MIDI:
        matched = midi
        portName = next((x for x in available_ports if midi.lower() in x.lower()), "")
        if portName != "":
            break

    # No matching device found
    if portName == "":
        del midiout
        print(f"No Virtual MIDI found! Sending MIDI messages will fail! Virtual MIDI device name must include ONE of these strings in its name: {str(MATCH_MIDI)} (NOT case sensitive)")
        if available_ports:
            print("Available MIDI Ports: " + str(available_ports))
        else:
            print("Available MIDI Ports: None")
    
    # Open port on MIDI device name
    else:
        try:
            midiout.open_port(available_ports.index(portName))
            print(f"MIDI port [{portName}] opened. Start vrchat with launch parameter '--midi={matched.lower()}' to receive MIDI messages")
        except Exception as e:
            print("MIDI port could not be opened! Check if other MIDI apps are running. Sending MIDI messages will fail! " + str(e.args))
            del midiout


    ## -- Setup VRC OSC Client --
    osc_client = vrc_client()


    ## -- Setup SAMMI websocket server --
    server = await serve(echo, "localhost", 8081)
    print(f"VRCBridge Server {VERSION} Started!")
    try:
        await server.serve_forever()
    except KeyboardInterrupt:
        print("VRCBridge Stopped!")
        del midiout
        return
    except Exception as e:
        del midiout
        print("VRCBridge Encountered an error!")
        raise e

asyncio.run(main())