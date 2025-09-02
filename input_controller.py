import pydirectinput
import time

# Updated key mapping for Tekken
KEY_MAP = {
    "left": "left",       # Move back
    "right": "right",     # Move forward
    "up": "up",           # Jump
    "down": "down",       # Crouch
    "punch": "a",         # Punch
    "kick": "s",          # Kick
    "block": "z",         # Block
    "combo1": ["up", "a"] # Jump + Punch
}

def press_key(action, hold_time=0.1):
    """Press a single action or a combo."""
    if action not in KEY_MAP:
        print(f"[WARN] Unknown action: {action}")
        return
    
    key = KEY_MAP[action]

    if isinstance(key, list):  
        # Press combo keys
        for k in key:
            pydirectinput.keyDown(k)
        time.sleep(hold_time)
        for k in key:
            pydirectinput.keyUp(k)
    else:
        # Press single key
        pydirectinput.keyDown(key)
        time.sleep(hold_time)
        pydirectinput.keyUp(key)

def hold_key(action):
    """Hold a key down without releasing."""
    if action in KEY_MAP:
        key = KEY_MAP[action]
        if isinstance(key, list):
            for k in key:
                pydirectinput.keyDown(k)
        else:
            pydirectinput.keyDown(key)

def release_key(action):
    """Release a held key."""
    if action in KEY_MAP:
        key = KEY_MAP[action]
        if isinstance(key, list):
            for k in key:
                pydirectinput.keyUp(k)
        else:
            pydirectinput.keyUp(key)

# Quick test
if __name__ == "__main__":
    print("Testing Tekken controls...")
    time.sleep(2)  # Give time to switch to the game window
    press_key("left")
    press_key("right")
    press_key("punch")
    press_key("kick")
    press_key("combo1")





    