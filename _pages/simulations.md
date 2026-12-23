---
title: Simulations
layout: page
permalink: /simulations/
# One gallery item per case; related panels stay in a single figure or movie.
---

# Simulations

{% gallery %}
### Lean hydrogen flame
![Full-domain temperature and mesh side by side, with magnified temperature, mesh and H₂, O₂, H₂O and OH mass fractions below.]({{ '/images/hamish/lean-hydrogen-flame.svg' | relative_url }}){: .h-auto }

Equivalence ratio 0.4, 1 bar and 300 K. Intrinsic flame instabilities with
ten refinement levels.

---
### Turbulent premixed flame
![Adaptive mesh above the isosurface of a three-dimensional turbulent planar flame.]({{ '/images/hamish/turbulent-planar-flame.svg' | relative_url }})

Premixed flame propagation through homogeneous isotropic decaying turbulence.

---
### Head-on quenching
![Mesh, temperature and species densities during head-on quenching.]({{ '/videos/head-on-quenching.mp4' | relative_url }}){: poster="{{ '/images/video/head-on-quenching.png' | relative_url }}" }

Hydrogen–air at equivalence ratio 0.4 and atmospheric pressure.
Reactants and wall at 300 K.

---
### Boundary-layer flame–wall interaction
![Temperature, AMR level, velocity components and mesh detail.]({{ '/videos/boundary-layer-flame-wall.mp4' | relative_url }}){: poster="{{ '/images/video/boundary-layer-flame-wall.png' | relative_url }}" }

Temperature, pointwise AMR, both velocity components and the enlarged mesh,
shown together with their scales.

---
### Heat release and wall response
![Heat release, wall heat flux and wall shear stress for three pressure cases together.]({{ '/videos/heat-release-comparison.mp4' | relative_url }}){: poster="{{ '/images/video/heat-release-comparison.png' | relative_url }}" }

From left to right: 1 bar at 300 K, 10 bar at 700 K and 20 bar at 700 K.
Reactant and wall temperatures are equal in each case.

---
### Taylor–Green vortex
![Kinetic-energy and enstrophy comparisons for the Taylor–Green vortex.]({{ '/images/hamish/tgv-results.jpg' | relative_url }})

Re = 1600, Ma = 0.1. Uniform meshes from 64³ to 512³ cells, without AMR.

---
### Laminar channel flow
![Velocity comparison, velocity field, initial mesh and adapted mesh together.]({{ '/images/hamish/laminar-channel-results.svg' | relative_url }})

Friction Reynolds number 64. Velocity-based pointwise AMR reduces the mesh
from 8,000 to 3,200 cells.

---
### Turbulent channel flow
![Flow structure, both adapted mesh views, mean velocity and all four Reynolds-stress comparisons.]({{ '/images/hamish/turbulent-channel-results.svg' | relative_url }})

Friction Reynolds number 180, domain 10.69h × 2h × 4h.
Six levels of vorticity-based pointwise AMR. Mean velocity and Reynolds
stresses are compared with the Kim, Moin and Moser DNS.

{% endgallery %}
