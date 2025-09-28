# 🦖 Chrome Dino Bot – Python Automation Project

This Python project automates the **Chrome Dino game** (`chrome://dino`) by detecting obstacles and simulating keyboard inputs to jump or duck. It includes:

- `main.py`: The bot that plays the game automatically.
- `check_pixel.py`: A helper script to find screen coordinates and pixel colors for calibration.

## 📁 Files Included

| File            | Description                                     |
|-----------------|-------------------------------------------------|
| `main.py`       | Main bot script that plays the Dino game.       |
| `check_pixel.py`| Tool to get pixel position and color for setup. |

## 🚀 Features

- Detects:
  - 🌵 Tall and short cacti
  - 🦅 Flying Pterodactyls
- Simulates key presses to:
  - 🔼 Jump
  - 🔽 Duck
- Automatically adapts to faster game speed
- Press `q` to quit safely (ensures all keys are released)

## 🛠️ Requirements

Install the required packages using pip:

```bash
pip install pyautogui keyboard pywin32
```

> 💡 Only works on **Windows**, as it uses the `win32api` for simulating key events.

## 🖥️ How to Use

### 1. Open the Dino Game

In Chrome, visit:
```
chrome://dino
```

Make sure the Dino game is in focus and unzoomed.

### 2. (Optional) Calibrate With `check_pixel.py`

Run this to check the position and pixel color of obstacles on your screen:

```bash
python check_pixel.py
```

You'll see output like:

```
🖱️ Move your mouse to the obstacle (e.g., cactus or Pterodactyl) in 5 seconds...

📌 Mouse position: (517, 271)
🎨 Pixel color (RGB): (83, 83, 83)
```

Use these coordinates to update the detection values in `main.py` if needed.

### 3. Run the Bot

Start the bot with:

```bash
python main.py
```

It will start detecting obstacles and playing the game after 1 second.

To stop the bot safely, **press the `q` key**.

## ⚙️ Detection Overview (in `main.py`)

| Obstacle       | Position (x, y) | Purpose           |
|----------------|------------------|-------------------|
| Tall Cactus    | `(517, 271)`     | Triggers `jump()` |
| Short Cactus   | `(517, 285)`     | Triggers `jump()` |
| Pterodactyl    | `(517, 460)`     | Triggers `duck()` |
| Speed Boost    | `(510/750, ...)` | Faster detection  |

> These values work on 100% zoom in Chrome and 1920×1080 resolution.

## 🔐 Key Safety

This bot uses low-level keyboard simulation:

- Simulates `↑` (Up arrow) and `↓` (Down arrow) using `win32api`
- Wrapped in a `try/finally` block to **release keys** even if the script crashes or is force-closed

If keys feel stuck after quitting:
- Press and release `Ctrl`, `↑`, `↓` manually
- Or reboot your PC
- Or run this mini script:

```python
import win32api, win32con

win32api.keybd_event(38, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release UP
win32api.keybd_event(40, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release DOWN
```

## 📜 License

MIT License — free to use, modify, and share.

## 🙌 Credits

Made by [coreXmanzoid] using:

- Python 🐍
- PyAutoGUI
- win32api (Windows API)
- keyboard

## 💬 Example Output

```text
Exiting and releasing keys.
```

