"""Normalize hex colors and split them into RGB channels."""
from __future__ import annotations

import re

_HEX = re.compile(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\Z")


def normalize_hex(text: str) -> str:
    match = _HEX.fullmatch((text or "").strip())
    if not match:
        raise ValueError(f"invalid hex color: {text}")
    body = match.group(1)
    if len(body) == 3:
        body = "".join(ch * 2 for ch in body)
    return "#" + body.upper()


def to_rgb(text: str) -> tuple[int, int, int]:
    body = normalize_hex(text)[1:]
    return tuple(int(body[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def same_color(left: str, right: str) -> bool:
    return normalize_hex(left) == normalize_hex(right)


def channel(text: str, name: str) -> int:
    index = {"r": 0, "g": 1, "b": 2}.get(name)
    if index is None:
        raise ValueError("channel must be r, g, or b")
    return to_rgb(text)[index]


def is_gray(text: str) -> bool:
    red, green, blue = to_rgb(text)
    return red == green == blue


def is_black(text: str) -> bool:
    return to_rgb(text) == (0, 0, 0)


def is_white(text: str) -> bool:
    return to_rgb(text) == (255, 255, 255)


def brightness(text: str) -> int:
    red, green, blue = to_rgb(text)
    return (red + green + blue) // 3


def is_dark(text: str) -> bool:
    return brightness(text) < 128


def is_light(text: str) -> bool:
    return brightness(text) >= 128


def channel_gap(text: str) -> int:
    red, green, blue = to_rgb(text)
    return max(red, green, blue) - min(red, green, blue)


def invert(text: str) -> str:
    red, green, blue = to_rgb(text)
    return from_rgb(255 - red, 255 - green, 255 - blue)


def from_rgb(red: int, green: int, blue: int) -> str:
    for channel in (red, green, blue):
        if channel < 0 or channel > 255:
            raise ValueError("channel value out of range 0..255")
    return f"#{red:02X}{green:02X}{blue:02X}"

def flat_color(text: str) -> bool:
    return channel_gap(text) == 0

def wide_gap(text: str) -> bool:
    return channel_gap(text) >= 128

def is_mid_gray(text: str) -> bool:
    return is_gray(text) and not is_black(text) and not is_white(text)
