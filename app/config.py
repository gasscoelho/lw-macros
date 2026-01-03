from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    monitor_index: int = 1

    threshold: float = 0.83

    # Values in second
    click_cooldown: float = 0.4
    loop_sleep: float = 5
