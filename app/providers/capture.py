import mss
import numpy as np


class ScreenCapture:
    def __init__(self, monitor_index: int):
        self._screenshot = mss.mss()
        self.monitor = self._screenshot.monitors[monitor_index]

    def grab_bgra(self):
        """Capture screen pixels in BGRA order (Blue, Green, Red, Alpha)."""
        return np.array(self._screenshot.grab(self.monitor))

    def close(self) -> None:
        self._screenshot.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()
