import pyautogui
import time

print("Move your mouse to the cactus area in 5 seconds...")
# place you cursor over the cactus area in the game
time.sleep(5)

x, y = pyautogui.position()
pixel_color = pyautogui.pixel(x, y)

print(f"Mouse is at ({x}, {y})")
print(f"Pixel color at that point: {pixel_color}")
