---
title: "HAMISH"
layout: page
permalink: /
# Keep the introduction brief. Detailed methods belong on the methods page.
---

# HAMISH

![HAMISH: a red H formed from cells with pointwise mesh refinement.]({{ '/images/branding/hamish-mark.png' | relative_url }}){: width="180" height="180" }

## Direct numerical simulation with pointwise AMR

HAMISH solves the compressible reacting Navier–Stokes equations using a
high-order finite-volume method and pointwise adaptive mesh refinement.
Local refinement follows the resolution requirements of the flow, resolving
flame structures and other steep gradients within a larger domain.

[Public code]({{ site.hamish.public_repository }}) ·
[Development repository]({{ site.hamish.development_repository }}) ·
[Documentation]({{ '/documentation/' | relative_url }})

The development repository is for authorised collaborators.

## Numerical approach

- **Pointwise AMR:** local cell refinement and derefinement, organised through
  an octree and Morton ordering.
- **High-order reconstruction:** conservative polynomial reconstruction with
  stencils constructed for the local mesh geometry.
- **Reacting-flow physics:** species transport, chemical reaction mechanisms,
  thermodynamic properties and molecular transport.
- **Parallel computation:** domain decomposition and dynamic load balancing.

[Read about the methods]({{ '/methods/' | relative_url }})
