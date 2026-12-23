---
title: "Methods"
layout: page
permalink: /methods/
# Summarise the numerical formulation from hamuser.tex and the stencil report.
---

# Numerical methods

HAMISH solves the fully compressible Navier–Stokes equations together with
species transport and chemical reaction terms for direct numerical simulation
of reacting flows. It uses a high-order finite-volume formulation on a
Cartesian mesh with pointwise adaptive mesh refinement.

Polynomial reconstruction within each cell provides the states and gradients
needed to evaluate fluxes across cell faces. Riemann solvers supply the
convective fluxes, while molecular transport determines the diffusive fluxes.
An explicit Runge–Kutta scheme advances the solution in time, with embedded
error estimation for adaptive time-step control. The standard formulation
combines fourth-order spatial accuracy with third-order time integration.

## Pointwise adaptive mesh refinement

HAMISH uses pointwise AMR on an unstructured arrangement of Cartesian cells.
In three dimensions, a cell can be divided into eight smaller cubic cells.
Derefinement combines sibling cells when the local resolution permits it.
Neighbouring cells differ by at most one refinement level.

An octree represents the mesh hierarchy. Morton codes order the cells and
support neighbour searches, parallel domain decomposition and redistribution
of work after mesh adaptation.

| Morton Z-curve | Octree hierarchy: two-dimensional illustration |
| :---: | :---: |
| ![Morton Z-curve through the cells of an adaptively refined mesh.]({{ '/images/hamish/morton-z-curve.svg' | relative_url }}) | ![The corresponding tree hierarchy, showing parent cells, leaf cells and refinement levels.]({{ '/images/hamish/octree-hierarchy.png' | relative_url }}) |

The two-dimensional example shows the Z-ordering of the cells and their
corresponding quadtree. In three dimensions, HAMISH uses an octree with
eight children at each refined node.

## High-order finite-volume reconstruction

The conserved state consists of density, momentum, total energy and species
densities. Cell averages are used to construct a polynomial representation
within each cell. The fourth-order spatial scheme uses cubic reconstruction
polynomials, including mixed terms in multiple dimensions.

Available reconstruction schemes: **RENO (Reacting Essentially Non-Oscillatory)** and
**TENO (Targeted Essentially Non-Oscillatory)**.

Reconstructed states and gradients provide the information needed for the
convective and diffusive fluxes. The method uses the actual neighbouring cells
across refinement transitions.

## Stencil construction

HAMISH builds a reconstruction stencil around each cell and rebuilds it after
mesh refinement or derefinement. The stencil grows through layers of
face-neighbouring cells, accounting for changes in cell size, domain
boundaries and cells held on other processors.

After the first two layers, singular value decomposition (SVD) checks the
reconstruction matrix. Singular values below the prescribed threshold
indicate polynomial coefficients that the stencil cannot adequately
resolve. The associated singular vectors identify those coefficients and
guide the selection of additional cells. Stencil growth stops when the
smallest singular value exceeds the threshold.

## Riemann solvers

- Linearised Riemann solver
- Gottlieb–Groth exact Riemann solver
- HLLC solver
- HLLC with Thornber low-Mach correction
- HLLC with APC low-Mach correction
- HLLC with APC low-Mach correction (p-star variant)

## Time integration

HAMISH advances the solution using a three-stage, third-order explicit
Runge–Kutta scheme. An embedded second-order solution provides the local
error estimate. A proportional–integral (PI) controller adjusts the time
step to meet the specified error tolerance.

## Chemistry

Species production rates are calculated from the reaction mechanism using
mass-action kinetics and temperature-dependent Arrhenius rate coefficients.
HAMISH supports single-step, reduced and detailed reaction mechanisms.
Species thermodynamic properties determine the mixture properties and the
coupling between composition, temperature and energy.

## Molecular transport

Viscosity, heat conduction and species diffusion account for molecular
transport. Two transport models are available: prescribed constant Lewis
numbers for each species, or mixture-averaged coefficients calculated from
species transport data. The mixture-averaged model also supports thermal
diffusion (the Soret effect) and diffusion-induced heat flux (the Dufour
effect), which can be enabled independently.

## Sources

- Cant et al. (2022), *An unstructured adaptive mesh refinement approach for
  computational fluid dynamics of reacting flows*.
  [DOI](https://doi.org/10.1016/j.jcp.2022.111480).
- Ahmed and Cant (2025), *Stencils for high-order Computational Fluid Dynamics
  with Adaptive Mesh Refinement*, technical report ENG-TR.046.
  [DOI](https://doi.org/10.17863/CAM.123031).
- Stewart Cant, *HAMISH User Guide*.
  [Read the guide]({{ '/documentation/' | relative_url }}).
