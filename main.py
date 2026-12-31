import pyautogui
from pynput import keyboard
import time
import random
import requests
import subprocess

# constants
BROWSER = "Google Chrome"
TYPE_DELAY = 5
CLOSE_HOTKEY = keyboard.Key.f8

# word list
url = "https://www.mit.edu/~ecprice/wordlist.10000"
response = requests.get(url)
words = [line.strip() for line in response.text.splitlines()]

random.shuffle(words)

# set up keyboard listener for closing off program
running = True

def on_press(key):
    global running
    if key == CLOSE_HOTKEY:
        running = False
        print("Stop requested")
        return False

listener = keyboard.Listener(on_press=on_press)
listener.start()

# open up browser
subprocess.Popen(["open", "-a", BROWSER])

time.sleep(3)

pyautogui.hotkey("command", "t")

while running:
    subprocess.run([
        "osascript",
        "-e",
        f'tell application "{BROWSER}" to activate'
    ])

    time.sleep(1)

    # select and clear search bar
    pyautogui.hotkey("command", "l")
    pyautogui.hotkey("command", "a")

    # type in search bar
    message = random.choice(words)
    pyautogui.write(message, interval=0.1)
    pyautogui.press("enter")

    time.sleep(TYPE_DELAY)

# close program when hotkey is pressed
pyautogui.hotkey("command", "l")
pyautogui.hotkey("command", "a")
pyautogui.write("Stopped", interval=0.1)
pyautogui.hotkey("command", "w")