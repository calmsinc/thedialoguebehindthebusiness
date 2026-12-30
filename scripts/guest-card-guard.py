#!/usr/bin/env python3
"""Pre-publish guard: fails if a guest photo drops, Joe's headshot reverts
to the JS name card, or og-image breaks. Run from the repo root before
pushing. See PUBLISHING.md."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "index.html").read_text()
checks = {
    "Joe headshot present": "Headshot of Joseph D. Smith" in html,
    "Joe name/title present": "Joseph D. Smith" in html and "Serial Entrepreneur" in html,
    "no JS name-card placeholder": 'Name card for Joseph' not in html and html.count('class="g-name-card"') == 1 and 'Name card for Tonya Starks' in html,
    "Tonya Starks card present": "Tonya Starks" in html and "MBA, University of Phoenix (2014)" in html and "The Purpose Walker Publishing" in html and "https://www.tiktok.com/@myssterytee" in html and "Facebook · Tonya Starks" in html,
    "nine guest photos": html.count('class="guest-photo"') == 9,
    "Takiyah card present": "Takiyah Barnes, MHA" in html and "BarBalloonza" in html and "Luxury Balloon Artistry" in html,
    "Takiyah TikTok link": "https://www.tiktok.com/@aquariusbarnes" in html,
    "Takiyah Facebook Barnes pill": "Facebook · Aquarius Barnes" in html and "Aquarius Bond" not in html,
    "Myka card present": "Myka S. Taylor-McKinnon" in html and "Portrait of Myka S. Taylor-McKinnon" in html and "Healthcare IT Project Manager" in html,
    "Justina card present": "Justina Collins-Powell" in html and "Portrait of Justina Collins-Powell" in html and "Financials &amp; More by Big Jus" in html,
    "Jessica Coe card present": "Jessica Coe, MS, RDCS, RDMS" in html and "Portrait of Jessica Coe" in html and "over 80 countries" in html,
    "Martin photo present": "Martin Taylor II" in html and "Martin Taylor Funeral Home" in html,
    "Martin Photo B no-tie present": "hand on the brim" in html and "sweater and blazer" in html,
    "Martin Facebook oval present": html.count("https://www.facebook.com/MartinTaylorFuneralHome") == 1,
    "Joe approved specialty present": "4th and 1 Mobile Services is a professional mobile service provider in legal, real estate, transportation, and media marketing — home of 4thand1Flow.app." in html,
    "Joe full specialty behind Read more": "provides top tier award winning mobile service" in html,
    "Joe four links present": all(u in html for u in ["https://4thand1flow.app","https://4thand1mobile.com","https://www.instagram.com/4thand1mobileservices","https://www.linkedin.com/in/jdsmith-atlanta"]),
    "Tana photo present": "Headshot of Dr. Tana M. Session" in html,
    "Greta photo present": "Headshot of Greta Merritt" in html,
    "Tonya photo present": "Tonya Scott, smiling" in html,
    "at least 9 embedded photos": html.count("data:image/jpeg;base64,") >= 9,
    "og:image clean og-image.jpg no query": 'content="https://thedialoguebehindthebusiness.com/og-image.jpg"' in html,
    "og-image.jpg file present": (root / "og-image.jpg").exists() and (root / "og-image.jpg").stat().st_size > 10000,
}
for name, ok in checks.items():
    print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(checks.values()) else 1)
