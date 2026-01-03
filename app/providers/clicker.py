import pyautogui


class Clicker:
    def click(self, x: int, y: int):
        pyautogui.click(x, y)
