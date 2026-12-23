---
title: "Fluxes and Source Terms \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/fluxes-and-source-terms/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/spatial-discretisation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/time-stepping/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 4. Fluxes and Source Terms
{: #fluxes-and-source-terms}

* Contents
{:toc}

## 4.1. High–order reconstruction
{: #highorder-reconstruction}

The solution within each cubic cell is reconstructed in three dimensions using a
polynomial of degree $$p$$ in the form
[[26]({{ '/documentation/user-guide/references/' | relative_url }}#reference-26), [27]({{ '/documentation/user-guide/references/' | relative_url }}#reference-27)]

$$
u(x,y,z) = \bar{u}_{0} + \sum_{k=1}^{K} a_{k}^{(u)} \phi_{k}(x,y,z)
\tag{125}
$$
{: #equation-125}

where $$u$$ is a solution variable, $$\bar{u}_{0}$$ is the cell--averaged value of that
variable in the central cell, $$a_{k}^{(u)}$$ is the $$k$$-th coefficient of the
polynomial for the solution variable $$u$$ and the basis function $$\phi$$ is given by

$$
\phi_{k} = \psi_{k} -
\int_{-1/2}^{1/2} \int_{-1/2}^{1/2} \int_{-1/2}^{1/2} \psi_{k} dxdydz
\tag{126}
$$
{: #equation-126}

where $$\psi_{k}$$ is the $$k$$--th monomial. Note that scaled local coordinates are
used, treating the central cell as a unit cube of side $$h_{0}$$ centred at the point
($$\hat{x}_{0}$$,$$\hat{y}_{0}$$,$$\hat{z}_{0}$$) expressed in global (domain)
coordinates. Hence the scaled coordinate $$x = (\hat{x} - \hat{x}_{0})/h_{0}$$, and
similarly for $$y$$ and $$z$$. The number of monomials $$K$$ is given by

$$
K = p \hspace{2mm} {\rm (1D);} \hspace{5mm}
K = \frac{1}{2}(p+1)(p+2) - 1\hspace{2mm} {\rm (2D);} \hspace{5mm}
K = \frac{1}{6}(p+1)(p+2)(p+3) - 1\hspace{2mm} {\rm (3D)}
\tag{127}
$$
{: #equation-127}

For a three--dimensional polynomial of degree $$p=3$$, i.e. a fourth order accurate
reconstruction, the number of monomials $$K=19$$. The monomials for such a fourth order
reconstruction are listed in Table 3. The ordering of the monomials is arbitrary, and
has been chosen here to be essentially lexicographical, but modified to facilitiate
reconstruction in one dimension (in $$x$$) or in two dimensions (in $$x$$ and $$y$$) as
well as in three dimensions.

**Table 3. Monomials $$\psi_{k}$$ for a fourth-order reconstruction ($$p=3$$)**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $$x$$ | $$x^{2}$$ | $$x^{3}$$ | $$y$$ | $$yx$$ | $$y^{2}$$ | $$yx^{2}$$ | $$y^{2}x$$ | $$y^{3}$$ | $$z$$ | $$zx$$ | $$zy$$ | $$z^{2}$$ | $$zx^{2}$$ | $$zxy$$ | $$z^{2}x$$ | $$zy^{2}$$ | $$z^{2}y$$ | $$z^{3}$$ |
{: #table-3 .table .table-bordered .table-sm .text-center .d-block .table-responsive }

The basis functions $$\phi_{k}$$ are equal to the monomials $$\psi_{k}$$ for all $$k$$
except for three special cases:

$$
\phi_{2} = x^{2} - \frac{1}{12} \hspace{5mm}
\phi_{6} = y^{2} - \frac{1}{12} \hspace{5mm}
\phi_{13} = z^{2} - \frac{1}{12}
\tag{128}
$$
{: #equation-128}

The coefficients $$a_{k}^{(u)}$$ are obtained using the cell--averaged values $$u_{j}$$
in the central cell $$(j=0)$$ and in $$J$$ other cells which are nearby in physical
space forming a stencil. It is a necessary condition to have $$J\ge K$$, and stencil
must have enough cells in each direction to support the required order of accuracy in
all of them. A stencil which meets this criterion and has $$J=K$$ is said to be a
*poised* stencil. In practice it is desirable to take $$K \le J \le ~2K$$ and for the
stencil to be as isotropic as possible in order to collect data equally from all
directions around the central cell
[[28]({{ '/documentation/user-guide/references/' | relative_url }}#reference-28)].
Inevitably, special measures must be applied in constructing a stencil in the presence
of locally--refined mesh, when close to a boundary, and especially when close to the
edges and corners of the domain. Integration of the polynomial over cell $$j$$ of the
stencil yields

$$
\bar{u}_{j} = \bar{u}_{0} + \sum_{k=1}^{K}a_{k}^{(u)}A_{jk}
\tag{129}
$$
{: #equation-129}

The elements of the non--square matrix $$A_{jk}$$ are given by integrals of the basis
functions as

$$
A_{jk} =
\frac{1}{\hat{h}_{j}}
\int_{z_{j}-\hat{h}_{j}/2}^{z_{j}+\hat{h}_{j}/2}
\int_{y_{j}-\hat{h}_{j}/2}^{y_{j}+\hat{h}_{j}/2}
\int_{x_{j}-\hat{h}_{j}/2}^{x_{j}+\hat{h}_{j}/2}
\phi_{k}(x,y,z) dxdydz
\tag{130}
$$
{: #equation-130}

where $$\hat{h}_{j}=h_{j}/h_{0}$$ is the size of the $$j$$-th cell and
($$x_{j}$$,$$y_{j}$$,$$z_{j}$$) is the location of its centre expressed in the local
scaled coordinates of the central cell. Note that the evaluation of $$A_{jk}$$ is based
purely on geometrical information about the local mesh and requires no information from
the solution. The coefficients $$a_{k}^{(u)}$$ are found by solving the matrix equation

$$
A_{jk}a_{k}^{(u)} = b_{j}^{(u)}
\tag{131}
$$
{: #equation-131}

where $$b_{j}^{(u)} = \bar{u}_{j} - \bar{u}_{0}$$. The solution procedure makes use of
Singular Value Decomposition (SVD) to obtain the Moore--Penrose pseudo--inverse
$$A_{kj}^{+}$$. Since $$A_{jk}$$ contains only geometrical information, the
pseudo--inverse needs to be computed only once for each stencil and is common to all
solution variables. For the same reason, it is desirable to compute and store the
pseudo--inverse for as many standard stencil configurations as possible to avoid
recomputing it during the solution algorithm. Finally, the coefficients for each
solution variable are obtained using matrix-vector multiplication as
$$a_{k}^{(u)}=A_{kj}^{+}b_{j}^{(u)}$$.

## 4.2. TENO reconstruction
{: #SEC:TENO}

In cases where the solution may contain shock waves or other discontinuities it is
desirable to use a reconstruction method based on the TENO (Targeted Essentially Non
Oscillatory) scheme
[[29]({{ '/documentation/user-guide/references/' | relative_url }}#reference-29)] and
its CTENO (Central TENO) variant
[[30]({{ '/documentation/user-guide/references/' | relative_url }}#reference-30)]. The
method follows a series of steps.

Firstly, a fourth order reconstruction (i.e. with polynomial degree $$p=3$$) is carried
out on a central stencil as detailed above to produce a reconstruction polynomial
$$u_{0}(x,y,z)$$, where the subscript $$0$$ denotes the central stencil. A smoothness
indicator for this reconstruction is defined by

$$
I_{0} = \sum_{m=1}^{p}\int_{V}\left(D^{(m)}u_{0}(x,y,z)\right)^{2} dxdydz
\tag{132}
$$
{: #equation-132}

where $$D^{(m)}$$ denotes a differential operator of order $$m$$, and the integral is
taken over the volume of the cubic cell of interest (cf.
[126]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}#equation-126)).
Using the polynomial form
([125]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}#equation-125))
the smoothness indicator becomes

$$
I_{0} = \sum_{q=1}^{K}a_{q}^{(0)}
	\left(\sum_{r=1}^{K}B_{qr}^{(0)}a_{r}^{(0)}\right)
\tag{133}
$$
{: #equation-133}

in which the matrix $$B_{qr}^{(0)}$$ is given by

$$
B_{qr}^{(0)} = \sum_{m=1}^{p}\sum_{i=1}^{m}\sum_{j=1}^{m-i}\int_{V}
\left[
\frac{\partial^{m}\phi_{q}}{\partial x^{i} \partial x^{j} \partial x^{k}}
\frac{\partial^{m}\phi_{r}}{\partial x^{i} \partial x^{j} \partial x^{k}}
\right]
dxdydz
\tag{134}
$$
{: #equation-134}

and the index $$k=m-i-j$$.

Secondly, a sectoral stencil is defined to correspond to each face of the cubic cell.
The six sectoral stencils are numbered $$s = 1, 6$$ in the order West, East, South,
North, Down, Up of the cell faces. A second order reconstruction ($$p=1$$) is carried
out on each of the sectoral stencils to produce a sectoral polynomial $$u_{s}(x,y,x)$$
together with its own smoothness indicator $$I_{s}$$. An optimal reconstruction
polynomial $$u_{\rm opt}(x,y,z)$$ is defined as

$$
u_{\rm opt}(x,y,z) = \sum_{s=0}^{6} \lambda_{s} u_{s}(x,y,z)
\tag{135}
$$
{: #equation-135}

where the optimal weights $$\lambda_{s}$$ are given by

$$
\lambda_{0} = 1 - \frac{1}{\lambda_{0}'}; \hspace{6mm}
\lambda_{s} = \frac{1}{6\lambda_{0}'}
\tag{136}
$$
{: #equation-136}

such that $$\sum_{s=0}^{6}\lambda_{s}=1$$. The quantity $$\lambda_{0}'$$ is a tunable
parameter typically set to $$10^{4}$$ or higher.

Thirdly, the smoothness indicators $$I_{s}$$ (for $$s=0,6$$) are used to obtain a new
set of weights. The procedure starts by computing

$$
\gamma_{s} = \frac{\lambda_{s}}{\left(I_{s} + \epsilon\right)^{b}}
\tag{137}
$$
{: #equation-137}

where $$b$$ is a tunable parameter in the range 4 to 6 and $$\epsilon$$ is a small
number chosen to prevent division by zero. The values $$\gamma_{s}$$ are normalised
according to

$$
\chi_{s} = \frac{\gamma_{s}}{\sum_{0}^{6}\gamma_{s}}
\tag{138}
$$
{: #equation-138}

and rigorous truncation is applied

$$
\delta_{s} = 0 \hspace{2mm} {\rm if} \hspace{2mm} \chi_{s} < C_{T}; \hspace{6mm}
\delta_{s} = 1 \hspace{2mm} {\rm otherwise.}
\tag{139}
$$
{: #equation-139}

Here $$C_{T}$$ is a tunable parameter in the range $$10^{-5}$$ to $$10^{-7}$$.

Finally, if the central stencil is smooth, i.e. $$\delta_{0} = 1$$, then the
reconstruction polynomial $$u_{\rm TENO}(x,y,z)$$ is taken to be equal to the
high--order polynomial $$u_{0}(x,y,z)$$ and the sectoral polynomials are discarded. If
the central stencil is not smooth, i.e. $$\delta_{0} = 0$$, then the central polynomial
is discarded instead. The weights for the sectoral stencils are re--normalised as

$$
w_{s} = \frac{\delta_{s}}{\sum_{1}^{6}\delta_{s}}
\tag{140}
$$
{: #equation-140}

and the reconstruction polynomial is evaluated as

$$
u_{\rm TENO}(x,y,z) = \sum_{s=1}^{6} w_{s}u_{s}(x,y,z).
\tag{141}
$$
{: #equation-141}
## 4.3. Flux Evaluation
{: #flux-evaluation}

The governing equations are integrated over each cell to produce the general form

$$
\frac{\partial \overline{\mathbf U}}{\partial t} =
\overline{\mathbf S}({\mathbf U},t) +
\frac{1}{h}\sum_{k=1}^{6}\overline{\mathbf F}_{k}({\mathbf U})
\tag{142}
$$
{: #equation-142}

where $$\overline{\mathbf U} = \left\{\overline{\rho}, \overline{\rho u}_{i},
\overline{\rho E}, \overline{\rho Y}_{\alpha}\right\}$$ is the vector of cell--averaged
conserved variables,
$$\overline{\mathbf S} = \left\{0,0,0,\overline{w}_{\alpha}\right\}$$ is the vector of
cell--averaged source terms and $$\overline{\mathbf F}_{k}$$ is the vector of the
face--averaged fluxes on face $$k$$ of the cell.

The cell--averaged reaction rates are given by the integral

$$
\overline{w}_{\alpha} =
\int_{-1/2}^{1/2} \int_{-1/2}^{1/2} \int_{-1/2}^{1/2}
w_{\alpha}\left(Y_{\alpha},T\right) dxdydz
\tag{143}
$$
{: #equation-143}

expressed in local scaled coordinates, in which the cell volume is unity. The
integration is done numerically using Gaussian quadrature according to

$$
\overline{w}_{\alpha} =
\sum_{p=1}^{n_{v}} W_{p}^{v}
w_{\alpha}\left(Y_{\alpha}(\underline{x}_{p}),T(\underline{x}_{p})\right)
\tag{144}
$$
{: #equation-144}

For fourth order there are $$n_{v} = 8$$ Gauss points located at
$$\underline{x}_{p} = \left(\pm 1/2\sqrt{3},\pm 1/2\sqrt{3},\pm
1/2\sqrt{3}\right)$$ with weights $$W_{p}^{v} = 1/8$$ for all $$p$$.

The fluxes $$\overline{\mathbf F}_{k}$$ are split into convective and diffusive
contributions according to
$$\overline{\mathbf F}_{k}=\overline{\mathbf D}_{k}-\overline{\mathbf C}_{k}$$ with face
averages defined by

$$
\overline{\mathbf C}_{k} =
\int_{-1/2}^{1/2} \int_{-1/2}^{1/2}
{\mathbf C}_{k} dA_{k};
\hspace{7mm}
\overline{\mathbf D}_{k} =
\int_{-1/2}^{1/2} \int_{-1/2}^{1/2}
{\mathbf D}_{k} dA_{k}
\tag{145}
$$
{: #equation-145}

where $$dA_{k}$$ is the element of area on the cell face $$k$$. The convective and
diffusive contribution are given by

$$
{\mathbf C}_{k} =
\left[
\begin{array}{c}
\rho u_{k}\\[2mm]
\rho u_{k} u_{i} - p\delta_{ki}\\[2mm]
\rho u_{k} E + pu_{k}\\[2mm]
\rho u_{k} Y_{\alpha}
\end{array}
\right]
\hspace{7mm}
{\mathbf D}_{k} =
\left[
\begin{array}{c}
0\\[2mm]
\frac{\partial}{\partial x_{k}}\tau_{ki}\\[2mm]
-\frac{\partial}{\partial x_{k}} q_{k} +
\frac{\partial}{\partial x_{k}} \tau_{km}u_{m}\\[2mm]
-\frac{\partial}{\partial x_{k}}\rho V_{\alpha,k} Y_{\alpha}
\end{array}
\right]
\tag{146}
$$
{: #equation-146}

Again the integration is done numerically using Gaussian quadrature:

$$
\overline{\mathbf C}_{k} =
\sum_{p=1}^{n_{f}} W_{p}^{f}
{\mathbf C}_{k}\left(\underline{x}_{p}\right)
\tag{147}
$$
{: #equation-147}

where for fourth order there are $$n_{f} = 4$$ Gauss points all with weights
$$W_{p}^{f} = 1/4$$. For the cell face normal to the positive $$x$$--direction the Gauss
points are located at $$\underline{x}_{p} = \left(1/2,\pm 1/2\sqrt{3},\pm
1/2\sqrt{3}\right)$$ in scaled local coordinates, with the locations for other faces
following by simple transformation. Cases of $$h$$--$$2h$$ transition are handled by
subdividing the face of the larger cell into four sub--faces, and evaluating the flux
separately for each sub--face.

The Gaussian integration procedure requires values of the relevant physical quantities
at each Gauss point. For the conserved quantities these point values are obtained
directly by evaluating the reconstructed polynomials. Primitive variables are evaluated
locally from the conserved quantities at each Gauss point in order to preserve the full
order of accuracy of the spatial reconstruction scheme. This includes the temperature
which is found by solving
eqn.([30]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-30))
using the Newton--Raphson method. Point values of the derivatives as required by the
diffusive fluxes are obtained by differentiating the reconstructed polynomials for the
conserved quantities, and extracting the derivatives of primitive quantites at each
point using algebraic expressions:

$$
\begin{aligned}
\frac{\partial}{\partial x_{j}} u_{i} &= 
\frac{1}{\rho}\left[
\frac{\partial}{\partial x_{j}}\rho u_{i} -
u_{i}\frac{\partial}{\partial x_{j}}\rho
\right]
\end{aligned}
\tag{148}
$$
{: #equation-148}

$$
\begin{aligned}
\frac{\partial}{\partial x_{j}} Y_{\alpha} &= 
\frac{1}{\rho}\left[
\frac{\partial}{\partial x_{j}}\rho Y_{\alpha} -
Y_{\alpha}\frac{\partial}{\partial x_{j}}\rho
\right]
\end{aligned}
\tag{149}
$$
{: #equation-149}

$$
\begin{aligned}
\frac{\partial}{\partial x_{j}} T &= 
\frac{1}{\rho C_{v}}\left[
\frac{\partial}{\partial x_{j}}\rho E -
\sum_{\alpha = 1}^{N}
\left(h_{\alpha} - \frac{R^{0}}{W_{\alpha}}T\right)
\frac{\partial}{\partial x_{j}}\rho Y_{\alpha} -
u_{k}\frac{\partial}{\partial x_{j}}\rho u_{k} +
\frac{1}{2}u_{k}u_{k}\frac{\partial}{\partial x_{j}}\rho
\right]
\end{aligned}
\tag{150}
$$
{: #equation-150}

The fluxes for each cell face are computed from reconstructed values obtained in the
cells on both sides of the face. These left (L) and right (R) values for each Gauss
point are not equal to each other in general and must be reconciled. For the diffusive
fluxes, the L and R values of the flux are computed separately at each Gauss point and
are simply averaged. For the convective fluxes, the implied discontinuity between the L
and R thermochemical states across the cell face is treated using a Riemann solver at
each Gauss point location.

## 4.4. Flux limiter
{: #flux-limiter}

When TENO reconstruction is in use (section
[4.2]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}#SEC:TENO)),
it may be necessary to apply a flux limiter to ensure monotonicity of the solution. The
approach taken follows that of Barth and Jespersen (see
[[31]({{ '/documentation/user-guide/references/' | relative_url }}#reference-31)]). In
the case of a non--smooth central stencil the second order reconstruction polynomial
$$u_{\rm TENO}(x,y,z)$$ given by
([141]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}#equation-141))
is in use. The polynomial can be expressed in local coordinates as

$$
u_{TENO}(x,y,z) = u_{0} + \sum_{k=1}^{3}a_{k}\phi_{k}
\tag{151}
$$
{: #equation-151}

in which the monomials are $$\phi_{1} = x$$, $$\phi_{2} = y$$ and $$\phi_{3} = z$$. The
polynomial coefficients $$a_{k}$$ may be replaced by modified values $$\hat{a}_{k}$$
defined as

$$
\hat{a}_{k} = \Psi_{k}a_{k}
\tag{152}
$$
{: #equation-152}

where $$\Psi_{k}$$ is a flux limiter with $$0 \le \Psi_{k} \le 1$$. The value of the
flux limiter is found by applying the principle that the process of interpolation at the
cell face should produce no new maxima or minima between the cell of interest and its
face neighbours. In local coordinates the locations of the cell face centres are given
by $$(\pm 1/2,0,0)$$, $$(0,\pm 1/2,0)$$ and $$(0,0,\pm 1/2)$$, while the cell face
values of $$u$$ in each coordinate direction $$i$$ become

$$
u_{Fi} = u_{0} \pm \frac{1}{2}\Psi_{i}a_{i}.
\tag{153}
$$
{: #equation-153}

This results in a set of constraints

$$
\Psi_{i} =
\begin{array}{c}
\Phi\left[\frac{2}{a_{i}}\left(\max{(u_{Ni},u_{0})}-u_{0}\right)\right];
\hspace{5mm} u_{Fi} > u_{C}\\
\Phi\left[\frac{2}{a_{i}}\left(u_{0}-\max{(u_{Ni},u_{0})}\right)\right];
\hspace{5mm} u_{Fi} < u_{C}\\
1 ; \hspace{45mm} u_{Fi} = u_{C} \\
\end{array}
\tag{154}
$$
{: #equation-154}

where $$u_{Ni}$$ denotes the value at the centre of the neighbouring cell on the other
side of the face in direction $$i$$, and the function $$\Phi(x) = \max(x,1)$$. If
required this function may be replaced by the differentable function suggested by
Venkatakrishnan
[[31]({{ '/documentation/user-guide/references/' | relative_url }}#reference-31)]:

$$
\Phi(x) = \frac{x^{2} + 2x + (Kh)^{3}}{x^{2} + x + 2 + (Kh)^{3}}
\tag{155}
$$
{: #equation-155}

where $$h$$ is the size of the cell and $$K$$ is a tunable parameter.

## 4.5. Riemann solver
{: #riemann-solver}

The gasdynamic discontinuity between the L and R states defines a Riemann problem which
must be solved at each Gauss point before the quadrature for the flux is done. The
initial discontinuity in the pressure and normal velocity component at $$x=0$$ and
$$t=0$$ gives rise to three waves, called LR for left--running, RR for right--running
and C for contact surface. The LR and RR waves can be either expansion or compression
waves, and indeed the initial discontinuity may be strong enough for these to be
expansion fans and shock waves respectively. These waves move at the local sound speed
or shock speed as appropriate. The space between the LR and RR waves is called the
starred region. The contact surface C lies between the LR and RR waves, and marks the
interface between the L and R gasdynamic states which may have different transverse
velocity components and different chemical compositions as well as different densities
and temperatures. The contact surface moves at the same speed as the local gas, and
there is negligible diffusion across it on the timescale of the Riemann problem.

The initial conditions are set by evaluating the polynomial on the L and R sides to
obtain the conserved variables and from these also to obtain the relevant primitive
variables. The solution of the Riemann problem will provide the values of the physical
variables in the starred region, and hence the corersponding values on the cell face
($$x=0$$) at times $$t > 0$$. Using these values it is possible to construct the vector
$$C_{k}$$ which forms the integrand for the flux integral.

There are many ways to solve such a Riemann problem and there is a rich literature on
the topic, summarised in the book by Toro
[[32]({{ '/documentation/user-guide/references/' | relative_url }}#reference-32)]. In
cases where the Mach number is expected to be low, the inter--cell discontinuities are
expected to be fairly small in magnitude and hence it is sufficient to solve a
linearised Riemann problem
[[32]({{ '/documentation/user-guide/references/' | relative_url }}#reference-32)]. In
this case the LR and RR waves are assumed to be isentropic compression or expansion
(acoustic) waves moving at the local speeds of sound $$a_{L}$$ and $$a_{R}$$.

The linearised Riemann problem is defined in terms of the set of primitive variables
$$\left\{\rho, u_{1}, u_{2}, u_{3}, p, Y_{\alpha}\right\}$$ evaluated on the L and R
sides of a Gauss point on a cell face whose normal is in the $$i$$--direction. Since the
LR and RR waves are both isentropic, it follows from characteristic relations across
these waves that

$$
p_{L} + \left(\rho a\right)_{L}u_{i,L} =
p_{*} + \left(\rho a\right)_{L}u_{i,*};\hspace{7mm}
p_{R} - \left(\rho a\right)_{R}u_{i,R} =
p_{*} - \left(\rho a\right)_{R}u_{i,*}
\tag{156}
$$
{: #equation-156}

Hence the pressure and normal velocity in the starred region are given by

$$
\begin{aligned}
p_{*} &=  \frac{
\left(\rho a\right)_{R}p_{L}+\left(\rho a\right)_{L}p_{R} + 
\left(\rho a\right)_{L}\left(\rho a\right)_{R}\left(u_{L}-u_{R}\right)
}
{\left(\rho a\right)_{L}+\left(\rho a\right)_{R}}
\end{aligned}
\tag{157}
$$
{: #equation-157}

$$
\begin{aligned}
u_{i,*} &=  \frac{
\left(\rho a\right)_{L}u_{L}+\left(\rho a\right)_{R}u_{R} + 
\left(p_{L}-p_{R}\right)
}
{\left(\rho a\right)_{L}+\left(\rho a\right)_{R}}
\end{aligned}
\tag{158}
$$
{: #equation-158}

Note that both $$p_{*}$$ and i$$u_{i,*}$$ are both uniform throughout the starred
region, even across the contact surface. For the density, the relevant characteristic
relations across the LR and RR waves are

$$
p_{L} - \rho_{L} a_{L}^{2} =
p_{*} - \rho_{*L} a_{L}^{2}
;\hspace{7mm}
p_{R} - \rho_{R} a_{R}^{2} =
p_{*} - \rho_{*R} a_{R}^{2}
\tag{159}
$$
{: #equation-159}

from which the two different values of the density in the starred region on either side
of the contact surface follow as

$$
\rho_{*L} = \rho_{L} + \frac{p_{*}-p_{L}}{a_{L}^{2}}
;\hspace{7mm}
\rho_{*R} = \rho_{R} + \frac{p_{*}-p_{R}}{a_{R}^{2}}
\tag{160}
$$
{: #equation-160}

Note that the species mass fractions also have different values on either side of the
contact surface. Assuming chemically--frozen flow within the starred region, the mass
fractions are given by $$Y_{\alpha,*L} = Y_{\alpha,L}$$ and
$$Y_{\alpha,*R} = Y_{\alpha,R}$$. Assuming also that there is no shear across the
contact surface, the two transverse velocity components are given by
$$u_{j,*L} = u_{j,L}$$ and $$u_{j,R*} = u_{j,R}$$ for directions $$j\neq i$$. Since the
contact surface is moving with velocity $$u_{i,*}$$, the values of the mass fractions
and transverse velocity components on the cell face are given by a simple upwinding
procedure. Then the cell face values of all the primitive variables are given by

$$
\left[
\begin{array}{c}
\rho_{f} \\
u_{i,f} \\
u_{j,f} \\
p_{f} \\
Y_{\alpha,f}
\end{array}
\right] =
\left[
\begin{array}{c}
\rho_{*L} \\
u_{i,*} \\
u_{j,*L} \\
p_{*} \\
Y_{\alpha,*L}
\end{array}
\right]{\rm for}\hspace{1mm}u_{i,*}\ge 0;\hspace{2mm}
\left[
\begin{array}{c}
\rho_{f} \\
u_{i,f} \\
u_{j,f} \\
p_{f} \\
Y_{\alpha,f}
\end{array}
\right] =
\left[
\begin{array}{c}
\rho_{*R} \\
u_{i,*} \\
u_{j,*R} \\
p_{*} \\
Y_{\alpha,*R}
\end{array}
\right]{\rm for}\hspace{1mm}u_{i,*}<0
\tag{161}
$$
{: #equation-161}

When shock waves are present a more capable Riemann solver is required, such as the
classical exact Riemann solver of Gottlieb and Groth
[[33]({{ '/documentation/user-guide/references/' | relative_url }}#reference-33)].


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/spatial-discretisation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/time-stepping/' | relative_url }})
