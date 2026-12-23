#!/usr/bin/env python3
"""Extract slide 16's mesh and isosurface, keeping the website's vertical order."""
import base64
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DECK = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "/home/umairahmed/Downloads/UKTC_HAMISH_presentation_final_24th_March2025.pptx"
)
OUTPUT = ROOT / "images/hamish/turbulent-planar-flame.svg"

svg = ET.Element("svg", {
    "xmlns": "http://www.w3.org/2000/svg",
    "viewBox": "0 0 1920 2160", "width": "1920", "height": "2160",
    "role": "img", "aria-labelledby": "title description",
})
ET.SubElement(svg, "title", {"id": "title"}).text = "3D turbulent planar flame"
ET.SubElement(svg, "desc", {"id": "description"}).text = (
    "Adaptive mesh above the flame isosurface, both with their original coordinate axes."
)

# These are the two pictures in slide 16. Embed the original 1920 × 1080
# PNG bytes without cropping, resampling or recompression. No slide text is used.
with ZipFile(DECK) as deck:
    for name, y in [("image60.png", 0), ("image61.png", 1080)]:
        data = deck.read("ppt/media/" + name)
        ET.SubElement(svg, "image", {
            "x": "0", "y": str(y), "width": "1920", "height": "1080",
            "href": "data:image/png;base64," + base64.b64encode(data).decode("ascii"),
        })

ET.indent(svg)
ET.ElementTree(svg).write(OUTPUT, encoding="utf-8", xml_declaration=True)
print(f"Created {OUTPUT.name}: mesh above isosurface.")
