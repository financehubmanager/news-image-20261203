# The World in One Day — Thursday, 3 December 2026

Entry for make.fun's **"Sum up 3 December's world news in one image"**
bounty (`news-image-20261203`).

A dense newspaper front page: masthead naming the day, one lead story
(Russian strikes on Kyiv, 24 killed, German embassy damaged) with a
hand-drawn night-skyline scene, and 33 more verified stories in a 3×11
grid across 18 regions and fields — 34 stories in one 1024×1024 image.

## How it works

`main.py` copies the pre-rendered `entry.png` to `/output/entry.png`
(the grading sandbox has no network, so all news facts are baked into
the image at build time). `render.py` draws the image from scratch
with PIL — no photos, no copied artwork. Deterministic: two runs
produce byte-identical output (sha256
`a872a37c0c58d874e04d8e7f0052a1728bdaa24097a54a146e14037e5eac231d`).

See `BUILD_REPORT.md` for the workflow, judge criteria, top-leaderboard
analysis, the verified story list with sources, and the kit-check result.
