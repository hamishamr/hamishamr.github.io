#!/usr/bin/env python3
"""Reconstruct slide 29 with its original animations and slide annotations."""
import os
import cairo
import gi
gi.require_version("Rsvg", "2.0")
from gi.repository import Rsvg
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET
import zipfile
from video_quality import WIDTH, HEIGHT, SLOW_FPS, publish

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".local/source_material/UKTC_Dec_2026"
WORK = ROOT / ".local/video-review"
ENV = dict(os.environ, TMPDIR=str(ROOT / ".local/tmp"), TMP=str(ROOT / ".local/tmp"),
           TEMP=str(ROOT / ".local/tmp"), MAGICK_TEMPORARY_PATH=str(ROOT / ".local/tmp"))
SVG = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", XLINK)

def run(command):
    result = subprocess.run(list(map(str, command)), env=ENV, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stderr[-4000:])

# The selected-slide PDF contains the full PowerPoint drawing order.
# Keep all static objects; remove only the five animation poster images.
svg = WORK / "slide-29-foreground.svg"
run(["pdftocairo", "-f", "4", "-l", "4", "-svg",
     SOURCE / "review/selected-slides/Presentation_UKTC_Dec_2026.pdf", svg])
tree = ET.parse(svg)
root = tree.getroot()
animated_ids = {
    element.attrib["id"] for element in root.iter("{" + SVG + "}image")
    if (element.get("width"), element.get("height")) in
       {("1920", "608"), ("1438", "455")}
}
assert len(animated_ids) == 10  # five images, each with a matching alpha mask
for parent in list(root.iter()):
    for child in list(parent):
        if child.get("id") in animated_ids or child.get("{" + XLINK + "}href", "").lstrip("#") in animated_ids:
            parent.remove(child)
# Remove the slide's white background so its annotations can overlay the movies.
background = next(child for child in root if child.get("clip-path") == "url(#clip-0)")
assert all(child.get("fill") == "rgb(100%, 100%, 100%)" for child in background)
root.remove(background)
tree.write(svg, encoding="utf-8", xml_declaration=True)
foreground = WORK / "slide-29-foreground.png"
# librsvg preserves the PDF's masks and transparent annotation layers.
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
context = cairo.Context(surface)
context.scale(WIDTH / float(root.get("width")), HEIGHT / float(root.get("height")))
Rsvg.Handle.new_from_file(str(svg)).render_cairo(context)
surface.write_to_png(str(foreground))

namespaces = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
}
with zipfile.ZipFile(next(SOURCE.glob("*.pptx"))) as deck:
    dimensions = ET.fromstring(deck.read("ppt/presentation.xml")).find("p:sldSz", namespaces).attrib
    slide = ET.fromstring(deck.read("ppt/slides/slide29.xml"))
    relationships = {item.attrib["Id"]: item.attrib["Target"]
                     for item in ET.fromstring(deck.read("ppt/slides/_rels/slide29.xml.rels"))}
    clips = []
    for picture in slide.findall(".//p:pic", namespaces):
        blip = picture.find(".//a:blip", namespaces)
        target = relationships.get(blip.get("{" + namespaces["r"] + "}embed", ""), "")
        if not target.endswith(".gif"):
            continue
        transform = picture.find(".//a:xfrm", namespaces)
        offset = transform.find("a:off", namespaces).attrib
        extent = transform.find("a:ext", namespaces).attrib
        x = round(int(offset["x"]) / int(dimensions["cx"]) * WIDTH)
        y = round(int(offset["y"]) / int(dimensions["cy"]) * HEIGHT)
        width = round(int(extent["cx"]) / int(dimensions["cx"]) * WIDTH)
        height = round(int(extent["cy"]) / int(dimensions["cy"]) * HEIGHT)
        clips.append((SOURCE / "media" / Path(target).name, x, y, width, height))
assert len(clips) == 5
ffmpeg = shutil.which("ffmpeg")
arguments = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
             "-f", "lavfi", "-i", f"color=c=white:s={WIDTH}x{HEIGHT}:r={SLOW_FPS}"]
for path, *_ in clips:
    arguments += ["-ignore_loop", "1", "-i", path]
arguments += ["-loop", "1", "-framerate", SLOW_FPS, "-i", foreground]
filters, previous = [], "[0:v]"
for i, (_, x, y, width, height) in enumerate(clips, 1):
    if i == 5:
        filters.append(f"{previous}[6:v]overlay=0:0:eof_action=repeat[annotated]")
        previous = "[annotated]"
    filters.append(f"[{i}:v]scale={width}:{height}:flags=lanczos,setsar=1[panel{i}]")
    filters.append(f"{previous}[panel{i}]overlay={x}:{y}:eof_action=repeat[stage{i}]")
    previous = f"[stage{i}]"

output = WORK / "boundary-layer-flame-wall-4k.mp4"
run(arguments + ["-filter_complex_threads", "1", "-filter_complex", ";".join(filters),
                 "-map", previous, "-t", "77.4", "-r", SLOW_FPS,
                 "-c:v", "libx264", "-preset", "medium", "-crf", "12",
                 "-pix_fmt", "yuv420p", "-threads", "2", "-movflags", "+faststart",
                 "-an", output])
poster = WORK / "boundary-layer-flame-wall-4k.png"
run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", output,
     "-frames:v", "1", poster])
publish(output, poster, "boundary-layer-flame-wall")
print("Reconstructed slide 29 at 3840 x 2160 with all annotations.")
