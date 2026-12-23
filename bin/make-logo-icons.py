#!/usr/bin/env python3
"""Resize the approved logo for the website. Requires ImageMagick."""
import base64
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BRANDING = ROOT / "images" / "branding"
SCRATCH = ROOT / ".local" / "tmp"
SCRATCH.mkdir(parents=True, exist_ok=True)
environment = dict(os.environ, TMPDIR=str(SCRATCH), TMP=str(SCRATCH),
                   TEMP=str(SCRATCH), MAGICK_TEMPORARY_PATH=str(SCRATCH))

def convert(*arguments):
    subprocess.run(["convert", *map(str, arguments)], check=True, env=environment)

# Remove outer white space and fit the unchanged artwork inside a square.
mark = BRANDING / "hamish-mark.png"
convert(BRANDING / "hamish-logo.png", "-fuzz", "12%", "-trim", "+repage",
        "-resize", "480x480", "-background", "white", "-gravity", "center",
        "-extent", "512x512", mark)
convert(mark, "-resize", "180x180", ROOT / "apple-touch-icon.png")
convert(mark, "-define", "icon:auto-resize=64,48,32,16", ROOT / "favicon.ico")

# The template uses this SVG for the header and favicon. It embeds a PNG;
# it is not a vector tracing. No template markup needs to change.
encoded = base64.b64encode(mark.read_bytes()).decode("ascii")
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">\n'
    '  <title>HAMISH mesh logo</title>\n'
    f'  <image width="512" height="512" href="data:image/png;base64,{encoded}"/>\n'
    '</svg>\n'
)
(ROOT / "favicon.svg").write_text(svg)
print("Created the square logo, browser icons and touch icon.")
