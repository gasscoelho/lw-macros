from dataclasses import dataclass

import cv2
import numpy as np


@dataclass(frozen=True)
class Template:
    image: np.ndarray
    width: int
    height: int


@dataclass(frozen=True)
class Match:
    confidence: float
    x: int  # top-left
    y: int


def load_template(path: str) -> Template:
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Could not read template: {path}")
    h, w = img.shape[:2]
    return Template(image=img, width=w, height=h)


def detect(screen_bgr: np.ndarray, template: Template) -> Match:
    res = cv2.matchTemplate(
        screen_bgr,
        template.image,
        cv2.TM_CCOEFF_NORMED,
    )
    _, max_val, _, max_loc = cv2.minMaxLoc(res)
    return Match(
        confidence=float(max_val),
        x=int(max_loc[0]),
        y=int(max_loc[1]),
    )
