from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import re


def scene(now):
    hour = now.astimezone(ZoneInfo("Asia/Shanghai")).hour
    if 5 <= hour < 9:
        return "dawn"
    if 9 <= hour < 17:
        return "noon"
    if 17 <= hour < 20:
        return "dusk"
    return "rain"


def update(root, now):
    page = root / "README.md"
    data = page.read_bytes()
    # Only the first line, and only a known local scene.
    match = re.match(rb"\A!\[[^\r\n\]]+\]\(assets/(dawn|noon|dusk|rain|night)\.webp\)\r?(?:\n|$)", data)
    if not match:
        raise ValueError("Unexpected README banner")
    name = scene(now)
    if not (root / "assets" / (name + ".webp")).is_file():
        raise FileNotFoundError(name)
    if match[1] != name.encode():
        page.write_bytes(data[:match.start(1)] + name.encode() + data[match.end(1):])


if __name__ == "__main__":
    update(Path(__file__).resolve().parents[1], datetime.now(ZoneInfo("Asia/Shanghai")))
