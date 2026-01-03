import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import cv2
import numpy as np

from app.config import Config
from app.macros import MacroProfile
from app.providers import capture, detector
from app.providers.clicker import Clicker


@dataclass
class RunStats:
    total_clicks: int = 0
    started_at: float = 0.0
    ended_at: float = 0.0

    @property
    def elapsed(self) -> float:
        return self.ended_at - self.started_at


class MacroRunner:
    def __init__(
        self,
        cfg: Config,
        profile: MacroProfile,
        stop_event: threading.Event,
        on_log: Callable[[str], None] | None = None,
        on_click: Callable[[str], None] | None = None,
    ):
        self._cfg = cfg
        self._profile = profile
        self._stop_event = stop_event
        self._on_log = on_log
        self._on_click = on_click

    def _log(self, message: str) -> None:
        if self._on_log:
            self._on_log(message)
        else:
            print(message)

    def _notify_click(self) -> None:
        if self._on_click:
            self._on_click(self._profile.name)

    def _wait(self, seconds: float) -> bool:
        return self._stop_event.wait(seconds)

    @staticmethod
    def _load_templates(paths: list[Path]) -> list[detector.Template]:
        return [detector.load_template(str(path)) for path in paths]

    @staticmethod
    def _best_match(
        screen_bgr: np.ndarray,
        templates: list[detector.Template],
    ) -> tuple[detector.Match, detector.Template] | None:
        best: tuple[detector.Match, detector.Template] | None = None
        for template in templates:
            match = detector.detect(screen_bgr, template)
            if best is None or match.confidence > best[0].confidence:
                best = (match, template)
        return best

    def run(self) -> RunStats:
        step_templates = [
            self._load_templates(step.template_paths) for step in self._profile.steps
        ]
        click = Clicker()
        last_click = 0.0
        if len(self._profile.steps) > 1:
            step_sleep = max(self._profile.loop_sleep / 3, 0.05)
        else:
            step_sleep = self._profile.loop_sleep
        step_index = 0
        retries = 0
        stats = RunStats(started_at=time.time())
        step_started_at = stats.started_at

        try:
            with capture.ScreenCapture(self._cfg.monitor_index) as cap:
                monitor = cap.monitor

                while not self._stop_event.is_set():
                    step = self._profile.steps[step_index]
                    shot = cap.grab_bgra()
                    screen_bgr = cv2.cvtColor(shot, cv2.COLOR_BGRA2BGR)

                    result = self._best_match(screen_bgr, step_templates[step_index])
                    now = time.time()
                    if result is None or result[0].confidence < self._profile.threshold:
                        timeout_seconds = step.timeout_seconds
                        if (
                            timeout_seconds is None
                            or (now - step_started_at) >= timeout_seconds
                        ):
                            retries += 1
                            step_started_at = now
                            if retries >= self._profile.max_retries:
                                if len(self._profile.steps) > 1 and step_index > 0:
                                    self._log(
                                        "Resetting after "
                                        f"{retries} retries on step '{step.name}'"
                                    )
                                    step_index = 0
                                    step_started_at = now
                                retries = 0
                        if self._wait(self._profile.loop_sleep):
                            break
                        continue

                    match, template = result
                    if (now - last_click) >= self._profile.click_cooldown:
                        x = match.x + template.width // 2 + monitor["left"]
                        y = match.y + template.height // 2 + monitor["top"]

                        click.click(x, y)
                        stats.total_clicks += 1
                        last_click = now
                        retries = 0
                        step_index += 1
                        if step_index >= len(self._profile.steps):
                            step_index = 0
                        step_started_at = now
                        self._notify_click()
                        self._log(
                            f"Step '{step.name}' clicked at {(x, y)} "
                            f"conf={match.confidence:.3f}"
                        )

                    if self._wait(step_sleep):
                        break
        except KeyboardInterrupt:
            self._stop_event.set()
            self._log("Stopping... (Ctrl+C)")
        except Exception as exc:
            self._stop_event.set()
            self._log(f"[ERROR] {type(exc).__name__}: {exc}")
        finally:
            stats.ended_at = time.time()

        return stats
