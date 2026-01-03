import threading

from app.config import Config
from app.core.runner import MacroRunner
from app.macros import build_profiles, select_profile
from app.utils.formatting import format_duration


def run(macro_name: str):
    cfg = Config()
    profile = select_profile(build_profiles(cfg), macro_name)
    runner = MacroRunner(cfg, profile, stop_event=threading.Event())
    stats = runner.run()
    duration = format_duration(stats.elapsed)
    print(f"Session summary: {stats.total_clicks} click(s) in {duration}")


if __name__ == "__main__":
    run(macro_name="handshake")
