---
title: "Time Stepping \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/time-stepping/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/stencil-generation/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 5. Time Stepping
{: #time-stepping}

Time advancement of the solution is carried out using an explicit Total Variation
Bounded (TVB) Runge--Kutta method
[[34]({{ '/documentation/user-guide/references/' | relative_url }}#reference-34)] with
adaptive time step control
[[35]({{ '/documentation/user-guide/references/' | relative_url }}#reference-35)]. The
governing equations
([1]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-1))--([4]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-4))
are written as

$$
\frac{\partial {\mathbf U}}{\partial t}
= {\mathbf R}({\mathbf U},t)
\tag{162}
$$
{: #equation-162}

where $${\mathbf U}$$ is the vector of conserved variables given by
$${\mathbf U} = \{\rho, \rho u, \rho v, \rho w, \rho E, \rho Y_{\alpha}\}^{T}$$ and
$${\mathbf R}$$ is the right--hand side vector containing all other terms in the
equations. Clearly $${\mathbf R}$$ depends on $${\mathbf U}$$ and may also depend
explicitly on time, for example through source terms or boundary conditions. The
third--order three--stage explicit TVB Runge--Kutta scheme may be stated as:

$$
\begin{aligned}
{\mathbf U}^{(1)} &=  {\mathbf U}^{(n)} +
\delta t{\mathbf R}({\mathbf U}^{(n)},t^{(n)}) \\
{\mathbf U}^{(2)} &=  \frac{3}{4}{\mathbf U}^{(n)} +
\frac{1}{4}{\mathbf U}^{(1)} +
\frac{1}{4}\delta t{\mathbf R}({\mathbf U}^{(1)},t^{(1)}) \\
{\mathbf U}^{(3)} &=  \frac{1}{3}{\mathbf U}^{(n)} +
\frac{2}{3}{\mathbf U}^{(2)} +
\frac{2}{3}\delta t{\mathbf R}({\mathbf U}^{(2)},t^{(2)})
\end{aligned}
\tag{163}
$$
{: #equation-163}

The scheme is equivalent to:

$$
\begin{aligned}
{\mathbf U}^{(n+1)} &=  {\mathbf U}^{(n)}
+ \delta t\sum_{j=1}^{s}b_{j}{\mathbf R}({\mathbf U}^{(j)},t^{(j)}) \\
t^{(i)} &=   t^{(n)} + c_{i}\delta t \\
\hat{ {\mathbf U}}^{(n+1)} &=  {\mathbf U}^{(n)}
+ \delta t\sum_{j=1}^{s}\hat{b}_{j}{\mathbf R}({\mathbf U}^{(j)},t^{(j)})
\end{aligned}
\tag{164}
$$
{: #equation-164}

where $$s=3$$ and the last line denotes the lower--order embedded scheme used to provide
the error estimates $$\hat{\mathbf U}$$ for the adaptive time--step controller. The
numerical values of the coefficients are given in Table 5.

**Table 4. Coefficients for the explicit TVB Runge–Kutta method**

| $$i$$ | $$c_i$$ | $$b_i$$ | $$\hat{b}_i$$ |
| --- | --- | --- | --- |
| 1 | 0 | $$\frac{1}{6}$$ | $$\frac{3}{4}$$ |
| 2 | 1 | $$\frac{1}{6}$$ | $$\frac{3}{16}$$ |
| 3 | $$\frac{1}{2}$$ | $$\frac{2}{3}$$ | $$\frac{3}{4}$$ |

The time step is set adaptively using a PI--type controller
[[35]({{ '/documentation/user-guide/references/' | relative_url }}#reference-35)]. The
new time step $$\delta t^{(n+1)}$$ is given by

$$
\delta t^{(n+1)}=\kappa\delta t^{(n)}
\left(\frac{\varepsilon}{||E^{(n+1)}||_{\infty}}\right)^{\alpha}
\left(\frac{||E^{(n)}||_{\infty}}{\varepsilon}\right)^{\beta}
\tag{165}
$$
{: #equation-165}

where $$E$$ is an error estimate obtained by finding the maximum of the normalised
elements of the error vector $$\hat{\mathbf U}$$, $$\varepsilon$$ is a pre--set error
tolerance, $$\alpha$$ and $$\beta$$ are the parameters of the controller and $$\kappa$$
is a safety factor. The controller requires some tuning for optimal performance, but
acceptable results have been obtained with $$\varepsilon = 1.0\times 10^{-4}$$,
$$\kappa=0.8$$, $$\alpha = 0.6/p$$ and $$\beta = 0.2/p$$ where $$p=2$$ is the order of
the embedded scheme. The time step is limited by the maximum set by either the acoustic
Courant condition or the diffusive stability condition, i.e.
$$\delta t^{(n+1)} \le \max{(\delta t_{C},\delta t_{D})}$$, where

$$
\delta t_{C}  = \left(\frac{h}{(|u| + a)n_{d}}\right)_{m};\hspace{10mm}
\delta t_{D}  = \left(\frac{h^{2}}{2D_{\rm max}}\right)_{m}
\tag{166}
$$
{: #equation-166}

Here the subscript $$m$$ denotes the maximum value of the ratio in any cell, $$h$$ is
the corresponding cell size, $$|u|$$ is the magnitude of the velocity vector, $$a$$ is
the speed of sound, $$n_{d}$$ is the number of spatial dimensions, and $$D_{\rm max}$$
is the largest value of the viscosity, thermal conductivity or mass diffusvity of any
species. An anti--windup function of the form

$$
\left(\frac{\delta t^{(n+1)}}{\delta t^{(n)}}\right)_{w} =
1 + c_{w}
\tan^{-1}{\left[\frac{1}{c_{w}}
\left(\frac{\delta t^{(n+1)}}{\delta t^{(n)}} - 1\right)\right]}
\tag{167}
$$
{: #equation-167}

is implemented
[[36]({{ '/documentation/user-guide/references/' | relative_url }}#reference-36)] to
limit the maximum increase in the time step. The constant $$c_{w}$$ is taken equal to
unity. If the error estimate $$||E^{(n+1)}||_{\infty}$$ is too large, such that the time
step $$\delta t^{(n+1)} < \delta t^{(n)}$$, then the entire solution step is rejected
and the solution is restored to time level $$t^{(n)}$$ before trying again with a time
step set to $$a_{t}\delta t^{(n)}$$ where $$a_{t}<1$$ is a constant.


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/stencil-generation/' | relative_url }})
