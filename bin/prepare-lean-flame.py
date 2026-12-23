#!/usr/bin/env python3
"""Arrange Figures 13 and 14 from the supplied stencil report for Simulations."""
import base64
import os
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".local/pdf-review"
OUTPUT = ROOT / "images/hamish/lean-hydrogen-flame.svg"
REPORT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/home/umairahmed/Downloads/stencils_report.pdf")

# Extract the embedded images at their original resolution. Odd-numbered
# files are transparency masks; the RGB panels already have white margins.
env = dict(os.environ, TMPDIR=str(ROOT / ".local/tmp"),
           TMP=str(ROOT / ".local/tmp"), TEMP=str(ROOT / ".local/tmp"))
subprocess.run(["pdfimages", "-f", "24", "-l", "25", "-png",
                str(REPORT), str(WORK / "lean-flame-original")], check=True, env=env)

svg = ET.Element("svg", {
    "xmlns": "http://www.w3.org/2000/svg", "viewBox": "0 0 1800 1660",
    "width": "1800", "height": "1660", "role": "img",
    "aria-labelledby": "title description",
})
ET.SubElement(svg, "title", {"id": "title"}).text = "Lean hydrogen flame"
ET.SubElement(svg, "desc", {"id": "description"}).text = (
    "Full-domain temperature and mesh side by side. Below: magnified "
    "temperature, mesh and H2, O2, H2O and OH mass fractions."
)
ET.SubElement(svg, "rect", {"width": "100%", "height": "100%", "fill": "white"})


def panel(number, x, y, width):
    """Embed unchanged PNG bytes; retain every axis, tick and colour scale."""
    path = WORK / f"lean-flame-original-{number:03d}.png"
    with Image.open(path) as image:
        height = width * image.height / image.width
    ET.SubElement(svg, "image", {
        "x": str(x), "y": str(y), "width": str(width), "height": str(height),
        "href": "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii"),
    })


def label(text, x, y):
    ET.SubElement(svg, "text", {
        "x": str(x), "y": str(y), "text-anchor": "middle",
        "font-family": "Arial, sans-serif", "font-size": "34", "fill": "#222",
    }).text = text


# Full-domain plots share a baseline. The separate temperature scale from
# Figure 13 sits above its original temperature panel.
label("Temperature (K)", 440, 46)
label("Pointwise-refined mesh", 1360, 46)
panel(0, 131, 70, 729)
panel(2, 20, 165, 840)
panel(4, 940, 165, 840)

# The six magnified panels form two rows below the full-domain pair.
# The mesh has no colour bar, so its plot is aligned with the other plots.
label("Temperature (K), close-up", 300, 725)
label("Mesh, close-up", 900, 725)
label("H₂ mass fraction", 1500, 725)
panel(8, 20, 755, 560)
panel(6, 620, 816, 560)
panel(10, 1220, 755, 560)

label("O₂ mass fraction", 300, 1205)
label("H₂O mass fraction", 900, 1205)
label("OH mass fraction", 1500, 1205)
panel(12, 20, 1235, 560)
panel(14, 620, 1235, 560)
panel(16, 1220, 1235, 560)

ET.indent(svg)
ET.ElementTree(svg).write(OUTPUT, encoding="utf-8", xml_declaration=True)
print(f"Created {OUTPUT.name}: two full-domain panels and six close-ups.")
