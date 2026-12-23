# Embedded Room Automation

**Problem.** Immersive rooms run on sensors, relays and electro-pneumatic valves. Debugging that logic on live hardware, mid-show, is how effects fire late or doors open early.

**What I built.** At Mystery Rooms India I engineered Arduino/Raspberry Pi automation for themed rooms including Harry Potter and TMNT. This repo is the control logic as a testable Python state machine: sensors → rules → relays/valves, with safety interlocks (a pneumatic drop never fires while its path sensor says blocked).

## Run

```bash
python3 simulator.py
```

Demo sequence: pull the book (UV light), keypad solved while path blocked (interlock holds), path clears (key drops), weight plate + keypad (secret door opens).

## Architecture

`Room.sensors` → `Room.tick()` rules → `Relay.set()` outputs. Same shape as the firmware loop, minus the wiring. Next: Arduino sketch port, MQTT bridge, per-puzzle config files.

Kshitij Sharma · [GitHub](https://github.com/XitizKafley) · [LinkedIn](https://www.linkedin.com/in/kshitij-s-7025041a6)
