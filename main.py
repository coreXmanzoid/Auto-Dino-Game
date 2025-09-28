from pyautogui import *
import pyautogui
import time
import keyboard
import random
import win32api, win32con

time.sleep(1)
#  Used to count jumps for speed increase
jumps = 0

def jump():
    """Hold jump functionalitites"""
    global jumps
    win32api.keybd_event(38, 0, 0, 0)
    time.sleep(0.01)
    win32api.keybd_event(38, 0, win32con.KEYEVENTF_KEYUP, 0) # Press up key
    jumps += 1


def duck():
    """Hold d3euck functionalities"""
    win32api.keybd_event(40, 0, 0, 0)
    time.sleep(0.4)
    win32api.keybd_event(40, 0, win32con.KEYEVENTF_KEYUP, 0) # press down key


# Press 'q' to stop running
try:
    while not keyboard.is_pressed('q'):
        if pyautogui.pixel(517, 271)[0] == 83:
            jump()
        elif pyautogui.pixel(517, 285)[0] == 83:
            jump()
        if pyautogui.pixel(517, 460)[0] == 83:
            duck()
        if jumps > 3:
            if pyautogui.pixel(510, 271)[0] == 83:
                jump()
            elif pyautogui.pixel(510, 285)[0] == 83:
                jump()
            if pyautogui.pixel(750, 460)[0] == 83:
                duck()
finally:
    # Always release keys just in case
    win32api.keybd_event(38, 0, win32con.KEYEVENTF_KEYUP, 0)
    win32api.keybd_event(40, 0, win32con.KEYEVENTF_KEYUP, 0)
    print("Exiting and releasing keys.")
