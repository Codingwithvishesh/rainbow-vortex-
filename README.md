# Rainbow Vortex

A rainbow vortex coded in pure Python. Two lines and two angles twist into a hypnotic spiral.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **rainbow_vortex.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("rainbow_vortex", every=1)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Each round the turtle walks a longer line, turns 119 degrees, walks half as far and turns back 60 degrees. The color shifts a little on every round, so the lines wind into a rainbow vortex.

## Follow
Instagram: @codingwithvishesh
