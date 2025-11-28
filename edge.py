import pydirectinput
import pyautogui
import time
import subprocess
import json

# buka edge
subprocess.Popen([r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"])
time.sleep(2)

query = []
with open("query.json", "r") as f:
    query = json.load(f)

for item in query: 
    pyautogui.hotkey("ctrl", "l")   # fokus ke address bar
    pydirectinput.write("https://www.bing.com/search?q=")
    pydirectinput.write(f"{item}")
    pydirectinput.keyDown("enter")
    time.sleep(1)
    pydirectinput.keyUp("enter")

