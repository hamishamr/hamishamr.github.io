#!/usr/bin/env python3
"""Prepare the supplied slide animations for the Markdown video gallery."""
import os
import sys
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from video_quality import WIDTH, HEIGHT, render_slide, publish

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".local/source_material/UKTC_Dec_2026"
MEDIA = SOURCE / "media"
OUTPUT = ROOT / "videos"
POSTERS = ROOT / "images/video"
LOGS = ROOT / ".local/video-review"
for directory in (OUTPUT, POSTERS, LOGS):
    directory.mkdir(parents=True, exist_ok=True)
ENV = dict(os.environ, TMPDIR=str(ROOT / ".local/tmp"), TMP=str(ROOT / ".local/tmp"),
           TEMP=str(ROOT / ".local/tmp"))
FFMPEG = shutil.which("ffmpeg")
assert FFMPEG, "FFmpeg is required"

def ffmpeg(arguments, name):
    result = subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
                             *map(str, arguments)], env=ENV, capture_output=True, text=True)
    (LOGS / (name + ".log")).write_text(result.stderr)
    result.check_returncode()

# Keep the three pressure cases together in a single labelled movie.
if "--quenching-only" not in sys.argv:
    subprocess.run([sys.executable, str(ROOT / "bin/compose-slide-32.py")],
                   env=ENV, check=True)

# The quenching strips omit their labels and colour scales. Place them back
# onto the rendered slide using the positions stored in the original PPTX.
namespaces = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
}
with zipfile.ZipFile(next(SOURCE.glob("*.pptx"))) as deck:
    presentation = ET.fromstring(deck.read("ppt/presentation.xml"))
    dimensions = presentation.find("p:sldSz", namespaces).attrib
    slide = ET.fromstring(deck.read("ppt/slides/slide25.xml"))
    relationships = {item.attrib["Id"]: item.attrib["Target"]
                     for item in ET.fromstring(deck.read("ppt/slides/_rels/slide25.xml.rels"))}
    clips = []
    for picture in slide.findall(".//p:pic", namespaces):
        video = picture.find(".//a:videoFile", namespaces)
        if video is None:
            continue
        target = relationships[video.attrib["{" + namespaces["r"] + "}link"]]
        transform = picture.find(".//a:xfrm", namespaces)
        offset = transform.find("a:off", namespaces).attrib
        extent = transform.find("a:ext", namespaces).attrib
        x = round(int(offset["x"]) / int(dimensions["cx"]) * WIDTH)
        y = round(int(offset["y"]) / int(dimensions["cy"]) * HEIGHT)
        width = round(int(extent["cx"]) / int(dimensions["cx"]) * WIDTH)
        height = round(int(extent["cy"]) / int(dimensions["cy"]) * HEIGHT)
        clips.append((MEDIA / Path(target).name, x, y, width, height))

name = "head-on-quenching"
args = ["-loop", "1", "-framerate", "20", "-i",
        render_slide(1, 25)]
for path, *_ in clips:
    args += ["-i", path]
filters = []
previous = "[0:v]"
for index, (_, x, y, width, height) in enumerate(clips, 1):
    filters.append(f"[{index}:v]scale={width}:{height}:flags=lanczos,setsar=1[strip{index}]")
    filters.append(f"{previous}[strip{index}]overlay={x}:{y}:shortest=1[combined{index}]")
    previous = f"[combined{index}]"
# The slide places wall markers and labels over the clips' white margins.
# Restore that foreground strip from the original slide.
filters.append(f"[0:v]crop={round(WIDTH * 0.175)}:{HEIGHT}:0:0[walllabels]")
filters.append(f"{previous}[walllabels]overlay=0:0:shortest=1[labelled]")
previous = "[labelled]"
ffmpeg(args + ["-filter_complex_threads", "1", "-filter_complex", ";".join(filters),
               "-map", previous, "-t", "20.05", "-r", "20", "-c:v", "libx264",
               "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p",
               "-threads", "2", "-movflags", "+faststart", "-an",
               LOGS / (name + "-4k.mp4")], name)
poster = LOGS / (name + "-4k.png")
video = LOGS / (name + "-4k.mp4")
ffmpeg(["-i", video, "-frames:v", "1", poster], name + "-poster")
publish(video, poster, name)
print("Prepared head-on-quenching at 3840 x 2160", flush=True)
