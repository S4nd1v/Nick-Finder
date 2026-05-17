import time
import re
from pathlib import Path
from PIL import Image
import pytesseract
import pyautogui
from pynput import keyboard
import threading

# ================= CONFIG =================

pyautogui.PAUSE = 0  # remove built-in delays

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

SCREENSHOT_DIR = Path(r"C:\Users\jackr\AppData\Roaming\.minecraft\screenshots")

USE_NAME_POS = (1220, 338)
TRY_AGAIN_POS = (1220, 377)

SCREENSHOT_KEY = "f2"
START_KEY = keyboard.KeyCode.from_char("v")
STOP_KEY = keyboard.KeyCode.from_char("b")

CROP_BOX = (1032, 242, 1502, 281)

pattern = re.compile(r'([aeiou])\1{2,3}', re.IGNORECASE)

running = False
last_seen = None
move_forward = True  # toggles W / S after each TRY AGAIN

# ================= LOGIC =================

def is_good(name: str) -> bool:
    return bool(pattern.search(name))

def get_latest_screenshot():
    files = list(SCREENSHOT_DIR.glob("*.png"))
    if not files:
        return None
    return max(files, key=lambda f: f.stat().st_mtime)

def extract_text(path):
    img = Image.open(path)
    crop = img.crop(CROP_BOX)
    crop = crop.convert("L")
    crop = crop.point(lambda x: 0 if x < 150 else 255)
    return pytesseract.image_to_string(crop)

def get_nickname(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for line in lines:
        low = line.lower()
        if any(x in low for x in [
            "page", "generated", "for you",
            "use name", "try again"
        ]):
            continue
        return line
    return None

def hold_movement(seconds=2):
    """
    Hold W or S for 'seconds' and alternate every call.
    Runs in its own thread to not block the main loop.
    """
    global move_forward
    key = "w" if move_forward else "s"
    print(f"🚶 Holding {key.upper()} for {seconds} seconds")
    pyautogui.keyDown(key)
    time.sleep(seconds)
    pyautogui.keyUp(key)
    move_forward = not move_forward

def automation_loop():
    global last_seen, running

    print("\n🟢 Automation started")

    # Initial screenshot
    pyautogui.press(SCREENSHOT_KEY)

    while running:
        latest = get_latest_screenshot()
        if not latest or latest == last_seen:
            time.sleep(0.02)
            continue

        last_seen = latest
        print(f"\n📸 New screenshot: {latest.name}")

        text = extract_text(latest)
        nickname = get_nickname(text)
        print("🔍 Detected nickname:", nickname)

        if not nickname:
            pyautogui.press(SCREENSHOT_KEY)
            continue

        if is_good(nickname):
            print(f"✅ GOOD NAME FOUND → {nickname}")
            pyautogui.click(*USE_NAME_POS)
            running = False
            break
        else:
            print(f"❌ BAD NAME → {nickname}")
            pyautogui.click(*TRY_AGAIN_POS)

            # ================= START MOVEMENT THREAD =================
            threading.Thread(target=hold_movement, args=(2,), daemon=True).start()

            # Press screenshot right away
            pyautogui.press(SCREENSHOT_KEY)

    print("🔴 Automation stopped")

# ================= HOTKEY HANDLER =================

def on_press(key):
    global running
    if key == START_KEY and not running:
        running = True
        threading.Thread(target=automation_loop, daemon=True).start()
    elif key == STOP_KEY:
        running = False

# ================= MAIN =================

print("""
🎮 Minecraft Username Automator
--------------------------------
V = Start
B = Stop
""")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()