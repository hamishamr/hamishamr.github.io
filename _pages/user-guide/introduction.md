---
title: "Introduction \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/introduction/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 1. Introduction
{: #introduction}

Direct Numerical Simulation (DNS) of turbulent flow involves the solution of the
Navier-Stokes equations without modelling of the turbulence. DNS of turbulent combustion
also requires an adequate treatment of the chemistry and the molecular transport of heat
and mass as well as momentum. Ideally the chemistry would be represented using a
detailed chemical reaction mechanism including all of the elementary steps and
intermediate species. Similarly, the many different effects that contribute to molecular
transport would all be represented in detail. In practice, a full treatment of chemistry
and molecular transport remains computationally unaffordable, and some level of
modelling in these areas must be tolerated.

The purpose of the `HAMISH` code
[[1]({{ '/documentation/user-guide/references/' | relative_url }}#reference-1)] is to
facilitate combustion DNS with any desired level of chemistry, from single-step
Arrhenius mechanisms through all classes of reduced reaction mechanisms up to fully
detailed reaction mechanisms. Molecular transport can also be represented using a
Fickian diffusion laws or more complex treatments. The Navier-Stokes momentum equations
are solved in fully compressible form together with the continuity equation and a
conservation equation for the stagnation internal energy, as well as any required number
of balance equations for species mass fractions. Each component of the reacting mixture
is assumed to obey the equations of state for a semi-perfect gas. Boundary conditions
are specified using a characteristic formulation, and available boundary condition types
include inflows, outflows and walls as well as periodic conditions.

The numerical framework makes use of a finite-volume approach for spatial discretisation
together with a Runge-Kutta algorithm for time-stepping. An adaptive Cartesian mesh
based on cubic cells allows for local mesh refinement and derefinement based on the
local and instantaneous resolution requirements of the solution. The spatial
discretisation scheme works by reconstruction of the solution using a polynomial
approximation in each cell. The Taylor--series order of the scheme is set by the degree
of the polynomial, and arbitrarily high order is attainable in principle. In practice,
fourth order offers a good compromise between accuracy and computational cost. For
time-stepping, the Runge-Kutta algorithm may be adjusted to have any number of sub-steps
in order to achieve the required order of accuracy. Adaptive time-stepping is available
with error control using an embedded Runge-Kutta scheme. The standard time-stepping
algorithm is a third--order three--step Runge-Kutta scheme with a second--order embedded
scheme together with a PI--type time step controller. The code is fully parallel using
domain decomposition over an arbitrary processor topology.

The chemical and thermodynamic data required for each simulation is handled in a compact
tabular form in order to maximise computational efficiency during each simulation. A set
of pre--processing codes is available to convert data from a human--readable format into
the required form for `HAMISH`. The set includes pre--processors for chemical reaction
data, thermodynamic data, molcular transport data and thermal radiation data. This
approach is in common with the high--order combustion DNS code `SENGA2`
[[2]({{ '/documentation/user-guide/references/' | relative_url }}#reference-2), [3]({{ '/documentation/user-guide/references/' | relative_url }}#reference-3)].


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }})
