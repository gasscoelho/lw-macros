import threading
from dataclasses import dataclass
from typing import Callable

from app.config import Config
from app.core.runner import MacroRunner
from app.macros import build_profiles, select_profile


@dataclass
class MacroHandle:
    thread: threading.Thread
    stop_event: threading.Event


class MacroManager:
    def __init__(self, cfg: Config | None = None):
        self._cfg = cfg or Config()
        self._handles: dict[str, MacroHandle] = {}

    def set_config(self, cfg: Config) -> None:
        self._cfg = cfg

    def start(
        self,
        macro_name: str,
        on_log: Callable[[str], None] | None = None,
        on_click: Callable[[str], None] | None = None,
    ) -> None:
        if macro_name in self._handles and self._handles[macro_name].thread.is_alive():
            return
        profile = select_profile(build_profiles(self._cfg), macro_name)
        stop_event = threading.Event()
        runner = MacroRunner(
            self._cfg, profile, stop_event, on_log=on_log, on_click=on_click
        )
        thread = threading.Thread(
            target=runner.run,
            name=f"macro-{macro_name}",
            daemon=True,
        )
        self._handles[macro_name] = MacroHandle(thread=thread, stop_event=stop_event)
        thread.start()

    def stop(self, macro_name: str) -> None:
        handle = self._handles.get(macro_name)
        if not handle:
            return
        handle.stop_event.set()
        handle.thread.join(timeout=2)
        if not handle.thread.is_alive():
            self._handles.pop(macro_name, None)

    def stop_all(self) -> None:
        for name in list(self._handles.keys()):
            self.stop(name)

    def running(self) -> list[str]:
        return [
            name for name, handle in self._handles.items() if handle.thread.is_alive()
        ]
