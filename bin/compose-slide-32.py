#!/usr/bin/env python3
"""Combine the three heat-release movies in their original slide positions."""
from pathlib import Path
import os
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from video_quality import WIDTH, HEIGHT, SLOW_FPS, render_slide, publish

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".local/source_material/UKTC_Dec_2026"
FFMPEG = shutil.which("ffmpeg")
ENV = dict(os.environ, TMPDIR=str(ROOT / ".local/tmp"))
NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}

with zipfile.ZipFile(SOURCE / "Presentation_UKTC_Dec_2026.pptx") as deck:
    size = ET.fromstring(deck.read("ppt/presentation.xml")).find("p:sldSz", NS).attrib
    slide = ET.fromstring(deck.read("ppt/slides/slide32.xml"))
    relations = {item.get("Id"): item.get("Target") for item in
                 ET.fromstring(deck.read("ppt/slides/_rels/slide32.xml.rels"))}
    clips = []
    for picture in slide.findall(".//p:pic", NS):
        video = picture.find(".//a:videoFile", NS)
        if video is None:
            continue
        source = Path(relations[video.get("{" + NS["r"] + "}link")]).name
        transform = picture.find(".//a:xfrm", NS)
        offset, extent = transform.find("a:off", NS), transform.find("a:ext", NS)
        x = round(int(offset.get("x")) * WIDTH / int(size["cx"]))
        y = round(int(offset.get("y")) * HEIGHT / int(size["cy"]))
        w = round(int(extent.get("cx")) * WIDTH / int(size["cx"]))
        h = round(int(extent.get("cy")) * HEIGHT / int(size["cy"]))
        clips.append((source, x, y, w, h))
assert len(clips) == 3

# Preserve the slide labels. All movies start together at their original speed;
# a completed shorter movie holds its final frame until the longest finishes.
arguments = [FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
             "-loop", "1", "-framerate", SLOW_FPS, "-i",
             str(render_slide(6, 32))]
filters = []
previous = "[0:v]"
for index, (source, x, y, w, h) in enumerate(clips, 1):
    arguments += ["-i", str(SOURCE / "media" / source)]
    filters.append(f"[{index}:v]setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos,setsar=1[v{index}]")
    filters.append(f"{previous}[v{index}]overlay={x}:{y}:eof_action=repeat[out{index}]")
    previous = f"[out{index}]"
output = ROOT / ".local/video-review/heat-release-comparison-4k.mp4"
arguments += ["-filter_complex_threads", "1", "-filter_complex", ";".join(filters),
              "-map", previous, "-t", "77.4", "-r", SLOW_FPS, "-c:v", "libx264",
              "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p",
              "-threads", "2", "-movflags", "+faststart", "-an", str(output)]
subprocess.run(arguments, env=ENV, check=True)
poster = ROOT / ".local/video-review/heat-release-comparison-4k.png"
subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", str(output),
                "-frames:v", "1", str(poster)], env=ENV, check=True)
publish(output, poster, "heat-release-comparison")
print("Combined heat-release video ready at 3840 x 2160.")
