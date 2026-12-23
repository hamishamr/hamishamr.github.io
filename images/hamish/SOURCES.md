# Figure sources

The first two files below are crops of figures in the PDFs supplied for this website.
The full source PDFs have not been added to the website directory.

| Image | Source | Extraction |
| --- | --- | --- |
| `cant-2022-turbulent-flame.png` | Cant et al., JCP 468 (2022), 111480, Figure 13, PDF page 14 | Rendered with Poppler at a 2,400-pixel page height; cropped to x=460, y=190, width=880, height=1,465. All three panels and their scales are retained. |
| `ahmed-cant-2025-hydrogen-flame.png` | Ahmed and Cant, ENG-TR.046 (2025), Figure 13, PDF page 24 (printed page 23) | Rendered with Poppler at a 3,000-pixel page height; cropped to x=790, y=455, width=735, height=910. Both panels, axes and temperature scale are retained. |

The Cant et al. paper is distributed under CC BY 4.0. Attribution: R. S. Cant et al., JCP 468 (2022), 111480,
https://doi.org/10.1016/j.jcp.2022.111480. Licence: CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). The stencil figure comes
from the author-supplied report; no independent open licence is asserted for it.

Both crops were visually checked against the rendered source pages.

## UKTC presentation benchmarks

Source: `Presentation_UKTC_Dec_2026.pptx`, supplied by Umair Ahmed.
The images below were extracted directly from the PPTX package. Axes,
legends and colour scales are retained. Fourteen files preserve the embedded
image bytes. Two reproduce the placement transforms recorded in the slides:
`turbulent-channel-mesh-zy.png` is rotated 90 degrees anticlockwise, and
`laminar-channel-uniform-mesh.png` is flipped horizontally. These are lossless
pixel rearrangements; the unmodified embedded images remain in source material.

| Website image | Slide | Embedded asset | Content |
| --- | --- | --- | --- |
| `tgv-kinetic-energy.png` | 24 | `ppt/media/image81.png` | Volume-averaged kinetic energy |
| `tgv-enstrophy.png` | 24 | `ppt/media/image78.png` | Volume-averaged enstrophy |
| `tgv-flow-view-1.png` | 24 | `ppt/media/image83.png` | First flow visualisation |
| `tgv-flow-view-2.png` | 24 | `ppt/media/image82.png` | Second flow visualisation |
| `laminar-channel-velocity-profile.png` | 27 | `ppt/media/image102.png` | Velocity profile comparison |
| `laminar-channel-velocity-field.png` | 27 | `ppt/media/image99.png` | Velocity field and colour scale |
| `laminar-channel-uniform-mesh.png` | 27 | `ppt/media/image101.png` | Initial uniform mesh |
| `laminar-channel-adapted-mesh.png` | 27 | `ppt/media/image100.png` | Adapted mesh |
| `turbulent-channel-flow.png` | 34 | `ppt/media/image136.png` | Three-dimensional flow and mesh visualisation |
| `turbulent-channel-mesh-zy.png` | 34 | `ppt/media/image137.png` | Mesh in the spanwise and wall-normal plane |
| `turbulent-channel-mesh-xy.png` | 34 | `ppt/media/image138.png` | Mesh in the streamwise and wall-normal plane |
| `turbulent-channel-mean-velocity.png` | 35 | `ppt/media/image143.png` | Mean streamwise velocity |
| `turbulent-channel-uu.png` | 35 | `ppt/media/image139.png` | Streamwise velocity variance |
| `turbulent-channel-vv.png` | 35 | `ppt/media/image140.png` | Wall-normal velocity variance |
| `turbulent-channel-ww.png` | 35 | `ppt/media/image141.png` | Spanwise velocity variance |
| `turbulent-channel-uv.png` | 35 | `ppt/media/image142.png` | Reynolds shear stress |

## Combined case figures

`bin/group-simulation-figures.py` groups unchanged PNG panels into SVG files.
TGV, laminar channel, turbulent channel and parallel scaling each have one
figure. The two scaling panels are crops of Cant et al. (2022), Figure 14.

`videos/heat-release-comparison.mp4` combines the three slide-32 movies at
their PPTX positions, retaining all case labels. All start together at their
original playback speed; shorter clips hold their last frame.

## Mesh data structures

- `morton-z-curve.png`: slide 21, embedded asset `ppt/media/image69.png`.
- `octree-hierarchy.png`: slide 21, embedded asset `ppt/media/image70.png`.

Both PNGs retain the exact bytes from the supplied UKTC presentation.
On the Methods page, `morton-z-curve.svg` displays the original PNG through
the viewport specified by slide 21's picture crop. This keeps the coordinate
axes outside the frame and preserves the complete grid and red curve.
The illustration is two-dimensional and therefore shows a quadtree; the
Methods caption distinguishes it from the three-dimensional octree.

## Higher-resolution TGV figure

`tgv-results.jpg` is the original 1637 x 535 JPEG embedded in Figure 12
of the supplied Cant et al. (2022) paper, PDF page 13. Extracted directly
with pdfimages, without resampling or recompression. It replaces the
low-resolution slide montage on Simulations. The original slide images
remain available locally.

## Lean hydrogen flame: full domain and close-ups

`lean-hydrogen-flame.svg` groups the original images embedded in Figures
13 and 14 of the supplied stencil report (PDF pages 24 and 25). The top
row contains the full-domain temperature and mesh; the two rows below
contain magnified temperature, mesh, H₂, O₂, H₂O and OH mass fractions.
All original axes and colour scales are retained. PNG data are embedded
without resampling or recompression; labels are separate SVG text.

Reproduce with `python3 bin/prepare-lean-flame.py /path/to/stencils_report.pdf`.
The original report is read in place and is not copied into the site.


## 3D turbulent planar flame

`turbulent-planar-flame.svg` replaces the older paper figure on Simulations.
It contains only the two pictures from slide 16 of the supplied
`UKTC_HAMISH_presentation_final_24th_March2025.pptx`:

- Mesh, above: `ppt/media/image60.png`.
- Flame isosurface, below: `ppt/media/image61.png`.

Both PNGs retain their original 1920 × 1080 pixels and exact embedded bytes.
The vertical order matches the previous website figure. The progress-variable
contour and the slide's title and text are not included.

Reproduce with `python3 bin/prepare-turbulent-flame.py /path/to/presentation.pptx`.
The presentation is read in place and is not copied into the website.
