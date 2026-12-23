#!/usr/bin/env python3
"""Pre-publish guard: fails if Joe's rectangular name card reverts, a guest
photo drops, or og-image breaks. Run from the repo root before pushing.
See PUBLISHING.md."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text()
checks = {
    "Joe rectangular .g-name-card present": 'class="g-name-card"' in html,
    "Joe name/title inside card": "Joseph D. Smith" in html and "Serial Entrepreneur" in html,
    "fine 17px rings kept": "transparent 0 16px" in html,
    "no circular initials-card image": "initials card" not in html and "data:image/png" not in html,
    "Tana photo present": "Headshot of Dr. Tana M. Session" in html,
    "Greta photo present": "Headshot of Greta Merritt" in html,
    "Tonya photo present": "Tonya Scott, smiling" in html,
    "at least 5 embedded photos": html.count("data:image/jpeg;base64,") >= 5,
    "og:image points at og-image.jpg": "thedialoguebehindthebusiness.com/og-image.jpg" in html,
    "og-image.jpg file present": (root / "og-image.jpg").exists() and (root / "og-image.jpg").stat().st_size > 10000,
}
for name, ok in checks.items():
    print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(checks.values()) else 1)
