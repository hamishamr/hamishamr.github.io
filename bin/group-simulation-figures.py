#!/usr/bin/env python3
"""Keep each case in one SVG figure without redrawing the original panels."""
from pathlib import Path
import base64
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images/hamish"
# Layout entries: original image, left, top, width, height (SVG units).
GROUPS = { 'laminar-channel-results': (1400,
                             900,
                             [('laminar-channel-velocity-profile.png', 0, 0, 850, 900),
                              ('laminar-channel-velocity-field.png', 850, 0, 300, 900),
                              ('laminar-channel-uniform-mesh.png', 1150, 0, 125, 900),
                              ('laminar-channel-adapted-mesh.png', 1275, 0, 125, 900)]),
 'turbulent-channel-results': (1800,
                               1500,
                               [('turbulent-channel-flow.png', 0, 0, 1200, 650),
                                ('turbulent-channel-mesh-zy.png', 1200, 0, 600, 350),
                                ('turbulent-channel-mesh-xy.png', 1200, 350, 600, 300),
                                ('turbulent-channel-mean-velocity.png', 0, 650, 600, 425),
                                ('turbulent-channel-uu.png', 600, 650, 600, 425),
                                ('turbulent-channel-vv.png', 1200, 650, 600, 425),
                                ('turbulent-channel-ww.png', 300, 1075, 600, 425),
                                ('turbulent-channel-uv.png', 900, 1075, 600, 425)]),
 'parallel-performance': (1220,
                          580,
                          [('parallel-speedup-384-cores.png', 0, 0, 610, 580),
                           ('parallel-speedup-1536-cores.png', 610, 0, 610, 580)])}

for name, (width, height, panels) in GROUPS.items():
    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg",
        "viewBox": f"0 0 {width} {height}", "width": str(width), "height": str(height)})
    ET.SubElement(svg, "title").text = name.replace("-", " ")
    ET.SubElement(svg, "rect", {"width": "100%", "height": "100%", "fill": "white"})
    for filename, x, y, w, h in panels:
        # Embed unchanged PNG bytes so the figure remains self-contained.
        data = base64.b64encode((IMAGES / filename).read_bytes()).decode("ascii")
        ET.SubElement(svg, "image", {"x": str(x), "y": str(y), "width": str(w),
            "height": str(h), "preserveAspectRatio": "xMidYMid meet",
            "href": "data:image/png;base64," + data})
    ET.ElementTree(svg).write(IMAGES / (name + ".svg"), encoding="utf-8", xml_declaration=True)
