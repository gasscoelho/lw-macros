from dataclasses import dataclass
from pathlib import Path

from app.config import Config
from app.utils.paths import resource_path


@dataclass(frozen=True)
class MacroStep:
    name: str
    template_paths: list[Path]
    timeout_seconds: int | None = None


@dataclass(frozen=True)
class MacroProfile:
    name: str
    steps: list[MacroStep]
    threshold: float
    click_cooldown: float
    loop_sleep: float
    max_retries: int


def build_profiles(cfg: Config) -> dict[str, MacroProfile]:
    return {
        "handshake": MacroProfile(
            name="handshake",
            steps=[
                MacroStep(
                    name="handshake",
                    template_paths=[resource_path("assets/images/hand.jpeg")],
                ),
            ],
            threshold=cfg.threshold,
            click_cooldown=cfg.click_cooldown,
            loop_sleep=cfg.loop_sleep,
            max_retries=5,
        ),
        "heal_soldiers": MacroProfile(
            name="heal_soldiers",
            steps=[
                MacroStep(
                    name="hospital",
                    template_paths=[
                        resource_path("assets/images/hospital_1.jpeg"),
                        resource_path("assets/images/hospital_2.jpeg"),
                    ],
                ),
                MacroStep(
                    name="heal_btn",
                    template_paths=[resource_path("assets/images/heal_btn.jpeg")],
                ),
                MacroStep(
                    name="ask_help",
                    template_paths=[
                        resource_path("assets/images/ask_help_1.jpeg"),
                        resource_path("assets/images/ask_help_2.jpeg"),
                        resource_path("assets/images/ask_help_3.jpeg"),
                        resource_path("assets/images/ask_help_4.jpeg"),
                    ],
                ),
                MacroStep(
                    name="get_troops_lvl_8",
                    template_paths=[
                        resource_path("assets/images/get_troops_lvl_8_1.jpeg"),
                        resource_path("assets/images/get_troops_lvl_8_2.jpeg"),
                    ],
                    timeout_seconds=300,
                ),
            ],
            threshold=cfg.threshold,
            click_cooldown=cfg.click_cooldown,
            loop_sleep=cfg.loop_sleep,
            max_retries=5,
        ),
    }


def select_profile(profiles: dict[str, MacroProfile], name: str) -> MacroProfile:
    profile = profiles.get(name)
    if profile is None:
        available = ", ".join(sorted(profiles))
        raise ValueError(f"Unknown macro '{name}'. Available: {available}")
    return profile
