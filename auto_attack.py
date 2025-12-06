
import pyautogui
from time import sleep
import keyboard
while True:
    if keyboard.is_pressed("k"):
        while True:
            pyautogui.click()
            sleep(1)
            #keyboard.press("w")

            if keyboard.is_pressed("k"):
                quit()
