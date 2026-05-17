# Minecraft Username Automator

A Python automation tool that scans generated Minecraft usernames and automatically searches for names containing repeated vowels (ex: `cooool`, `beeeep`, etc.). The script uses OCR and screenshots to detect generated names, automatically clicks **Try Again**, moves the player to refresh generation, and stops when a matching username is found.

## Features

- Automatically captures Minecraft screenshots
- Uses OCR with Tesseract to read usernames
- Filters names using regex patterns
- Detects repeated vowels (`aaa`, `eeee`, etc.)
- Automatically clicks **Try Again**
- Alternates movement (`W` / `S`) between attempts
- Global hotkeys to start and stop automation
- Stops automatically when a matching name is found

## How It Works

1. Press **V** to start automation
2. Script takes a screenshot (`F2`)
3. Crops the username region
4. Uses OCR to read text
5. Checks if the name matches the repeated-vowel pattern
6. If bad:
   - Clicks **Try Again**
   - Moves character briefly
   - Takes another screenshot
7. If good:
   - Clicks **Use Name**
   - Stops automation

## Hotkeys

| Key | Action |
|------|---------|
| V | Start automation |
| B | Stop automation |

## Requirements

Install dependencies:

```bash
pip install pillow pytesseract pyautogui pynput
```

You must also install Tesseract OCR and update the path if needed:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

## Configuration

You may need to adjust coordinates depending on your monitor resolution:

```python
USE_NAME_POS = (1220,338)
TRY_AGAIN_POS = (1220,377)
CROP_BOX = (1032,242,1502,281)
```

Update the screenshot path if necessary:

```python
SCREENSHOT_DIR = Path(
r"C:\Users\yourname\AppData\Roaming\.minecraft\screenshots"
)
```

## Example Output

```text
🟢 Automation started

📸 New screenshot: 2026-05-16_22.png
🔍 Detected nickname: beeeast

✅ GOOD NAME FOUND → beeeast

🔴 Automation stopped
```

## Notes

This project was created for experimentation with automation, OCR, threading, and input control in Minecraft. Coordinates and crop regions are resolution dependent and may require calibration.

## License

MIT
