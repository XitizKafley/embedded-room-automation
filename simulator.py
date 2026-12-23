"""
Room automation simulator.

At Mystery Rooms I wired Arduino / Raspberry Pi controllers to sensors,
relays and electro-pneumatic valves so a puzzle could open a door, drop a
key, or fire an effect at the right moment. Debugging that on live
hardware at 11 pm is... educational. This simulator models the same
state machine in Python so the logic can be tested before touching a wire.

Model: sensors -> rules -> relays/valves, with safety interlocks
(a valve never fires while its door sensor says the path is blocked).
"""
from dataclasses import dataclass, field


@dataclass
class Relay:
    name: str
    on: bool = False
    def set(self, value):
        if value != self.on:
            self.on = value
            print(f"  relay {self.name}: {'ON' if value else 'OFF'}")


@dataclass
class Room:
    sensors: dict = field(default_factory=lambda: {
        "book_pulled": False, "keypad_ok": False,
        "door_path_clear": True, "weight_plate": False,
    })
    relays: dict = field(default_factory=lambda: {
        name: Relay(name) for name in
        ["secret_door", "pneumatic_key_drop", "uv_light", "alarm"]
    })
    solved: bool = False

    def tick(self):
        s, r = self.sensors, self.relays
        r["uv_light"].set(s["book_pulled"])
        # Interlock: pneumatic drop only when the path is clear.
        r["pneumatic_key_drop"].set(s["keypad_ok"] and s["door_path_clear"])
        if s["keypad_ok"] and not s["door_path_clear"]:
            print("  interlock: key drop blocked, path not clear")
        r["secret_door"].set(s["weight_plate"] and s["keypad_ok"])
        if r["secret_door"].on and not self.solved:
            self.solved = True
            print("  room solved - secret door open")

    def trigger(self, sensor, value=True):
        print(f"sensor {sensor} -> {value}")
        self.sensors[sensor] = value
        self.tick()


if __name__ == "__main__":
    room = Room()
    room.trigger("book_pulled")
    room.trigger("door_path_clear", False)
    room.trigger("keypad_ok")          # blocked by interlock
    room.trigger("door_path_clear", True)
    room.trigger("weight_plate")
    assert room.solved
