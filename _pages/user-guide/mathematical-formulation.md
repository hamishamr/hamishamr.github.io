---
title: "Mathematical Formulation \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/mathematical-formulation/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/introduction/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/spatial-discretisation/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 2. Mathematical Formulation
{: #mathematical-formulation}

* Contents
{:toc}

## 2.1. Governing Equations
{: #governing-equations}

The governing equations to be solved using DNS are the partial differential equations
for compressible reacting flow, consisting of the continuity equation

$$
\frac{\partial}{\partial t}\rho +
\frac{\partial}{\partial x_{k}}\rho u_{k} = 0,
\tag{1}
$$
{: #equation-1}

the Navier--Stokes momentum equations

$$
\frac{\partial}{\partial t}\rho u_{i} +
\frac{\partial}{\partial x_{k}}\rho u_{k} u_{i} =
-\frac{\partial}{\partial x_{i}}p +
\frac{\partial}{\partial x_{k}} \tau_{ki},
\tag{2}
$$
{: #equation-2}

and the internal energy equation

$$
\frac{\partial}{\partial t}\rho E +
\frac{\partial}{\partial x_{k}}\rho u_{k} E =
-\frac{\partial}{\partial x_{k}}p u_{k} -
\frac{\partial}{\partial x_{k}} q_{k} +
\frac{\partial}{\partial x_{k}} \tau_{km}u_{m},
\tag{3}
$$
{: #equation-3}

supplemented by an equation for the mass fraction of each of the $$N$$ chemical species
present in the reacting gas mixture

$$
\frac{\partial}{\partial t}\rho Y_{\alpha} +
\frac{\partial}{\partial x_{k}}\rho u_{k} Y_{\alpha} =
w_{\alpha} -
\frac{\partial}{\partial x_{k}}\rho V_{\alpha,k} Y_{\alpha}.
\tag{4}
$$
{: #equation-4}

The thermal equation of state for the mixture is

$$
p = \rho R^{0} T \sum_{\alpha=1}^{N} \frac{Y_{\alpha}}{W_{\alpha}}
\tag{5}
$$
{: #equation-5}

while the caloric equation of state provides the definition of the stagnation internal
energy as

$$
E = \sum_{\alpha=1}^{N} Y_{\alpha} h_{\alpha} - \frac{P}{\rho} +
\frac{1}{2}u_{k}u_{k}
\tag{6}
$$
{: #equation-6}

where the enthalpy of species $$\alpha$$ is defined as

$$
h_{\alpha} = \int_{T_{0}}^{T} C_{p\alpha} dT + h_{\alpha}^{0},
\tag{7}
$$
{: #equation-7}

in which $$C_{p\alpha}$$ is the mass--based specific heat capacity of species $$\alpha$$
and $$h_{\alpha}^{0}$$ is the species enthalpy at the reference temperature $$T_{0}$$.
The viscous stress tensor is given by

$$
\tau_{ki} = \mu\left(\frac{\partial u_{k}}{\partial x_{i}} +
\frac{\partial u_{i}}{\partial x_{k}}\right) -
\frac{2}{3}\mu\frac{\partial u_{m}}{\partial x_{m}}\delta_{ki},
\tag{8}
$$
{: #equation-8}

and the heat flux vector by

$$
q_{k} = -\lambda\frac{\partial T}{\partial x_{k}} +
\sum_{\alpha=1}^{N}\rho V_{\alpha,k} Y_{\alpha} h_{\alpha}
\tag{9}
$$
{: #equation-9}

The species mass fractions are subject to the compatibility condition

$$
\sum_{\alpha=1}^{N}Y_{\alpha} = 1
\tag{10}
$$
{: #equation-10}

while the diffusion velocities must satisfy the compatibility condition

$$
\sum_{\alpha=1}^{N}V_{\alpha,k}Y_{\alpha} = 0.
\tag{11}
$$
{: #equation-11}

For a reaction mechanism involving $$M$$ steps of the form

$$
\sum_{\alpha=1}^{N}\nu_{\alpha,m}'{\cal M}_{\alpha} \rightarrow
\sum_{\alpha=1}^{N}\nu_{\alpha,m}''{\cal M}_{\alpha},\hspace{3mm} m=1,\ldots,M
\tag{12}
$$
{: #equation-12}

the chemical production rate $$w_{\alpha}$$ for species $$\alpha$$ is expressed as

$$
w_{\alpha} = W_{\alpha}
\sum_{m=1}^{M}\left(\nu_{\alpha,m}''-\nu_{\alpha,m}'\right)k_{m}(T)
\prod_{\beta=1}^{N}c_{\beta}^{\nu_{\beta,m}'}.
\tag{13}
$$
{: #equation-13}

where the specific reaction rate coefficient $$k_{m}(T)$$ is given by the Arrhenius
expression

$$
k_{m}(T) = A_{m}T^{n_{m}}\exp{\left(-\frac{E_{m}}{R^{0}T}\right)}
\tag{14}
$$
{: #equation-14}

and the concentration $$c_{\beta}$$ of species $$\beta$$ is related to mass fraction by

$$
c_{\beta} = \frac{\rho Y_{\beta}}{W_{\beta}}.
\tag{15}
$$
{: #equation-15}

For the reaction rates the compatibility condition is

$$
\sum_{\alpha=1}^{N}w_{\alpha} = 0.
\tag{16}
$$
{: #equation-16}
## 2.2. Thermodynamic Quantities
{: #thermodynamic-quantities}

For a semi--perfect gas, the molar specific heat capacity at constant pressure
$$\bar{C}_{p\alpha}$$ is known to depend on temperature, and for present purposes the
dependence is represented in an approximate manner using a polynomial of the form

$$
\frac{\bar{C}_{p\alpha}}{R^{0}}
= \sum_{j=1}^{J} \bar{a}_{\alpha,j}^{(l)}T^{j-1}
\tag{17}
$$
{: #equation-17}

where the degree $$J-1$$ of the polynomial is typically taken to be 4 or 5. The
polynomial coefficients $$\bar{a}_{\alpha,j}^{(l)}$$ may take different values for each
species $$\alpha$$ in different intervals $$l$$ of temperature. For example, the popular
CHEMKIN database
[[4]({{ '/documentation/user-guide/references/' | relative_url }}#reference-4)] uses
polynomials of degree 5 with two temperature intervals: for most species the intervals
are $$0 < T < 1000{\rm K}$$ ($$l$$ = 1) and $$1000{\rm K} \le T < 3000{\rm K}$$ ($$l$$ =
2). The molar enthalpy for each species is given by integrating over $$L$$ successive
temperature intervals $$l=1,\ldots,L$$ to yield the recursive formula

$$
\begin{aligned}
\bar{h}_{\alpha}
&=  R^{0}\int_{T_{L-1}}^{T} \sum_{j=1}^{J} \bar{a}_{\alpha,j}^{(L)}T^{j-1}dT
+ R^{0}\sum_{l=1}^{L-1}\left[
\int_{T_{l-1}}^{T_{l}}\sum_{j=1}^{J}\bar{a}_{\alpha,j}^{(l)}T^{j-1}dT
\right]
+ \bar{h}_{\alpha}^{0} \\
&=  R^{0}\sum_{j=1}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j}T^{j} -
R^{0}\sum_{j=1}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j}T_{L-1}^{j} +
\bar{h}_{\alpha}^{(L-1)}.
\end{aligned}
\tag{18}
$$
{: #equation-18}

where the reference temperature $$T_{0}$$ has been taken at 0K, and
$$h_{\alpha}^{(L-1)}$$ denotes the enthalpy at the lower end of the current ($$L$$th)
temperature interval. The last two terms may be combined to form a single coefficient
$$\bar{a}_{\alpha,J+1}^{(L)}$$, and the final form for the molar enthalpy becomes

$$
\bar{h}_{\alpha} = R^{0}\left[
\sum_{j=1}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j}T^{j}
+ \bar{a}_{\alpha,J+1}^{(L)}
\right]
\tag{19}
$$
{: #equation-19}

Similarly, the molar entropy for each species may be found using the definition

$$
\bar{s}_{\alpha} = \int_{T_{0}}^{T} \frac{\bar{C}_{p\alpha}}{T} dT
+ \bar{s}_{\alpha}^{0},
\tag{20}
$$
{: #equation-20}

substituting for $$\bar{C}_{p\alpha}$$ and integrating over successive temperature
intervals to give

$$
\begin{aligned}
\bar{s}_{\alpha}
&=  R^{0}\left[
\bar{a}_{\alpha,1}^{(L)}\ln{T}
+ \sum_{j=2}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j-1}T^{j-1}
\right] \\
&-  R^{0}\left[
\bar{a}_{\alpha,1}^{(L)}\ln{T_{L-1}} +
\sum_{j=2}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j-1}T_{L-1}^{j-1}\right] +
\bar{s}_{\alpha}^{(L-1)}
\end{aligned}
\tag{21}
$$
{: #equation-21}

where once again the formula may be applied recursively, and $$s_{\alpha}^{(L-1)}$$ is
the entropy at the lower end of the current temperature interval. Combining the last
three terms to form a single coefficient $$\bar{a}_{\alpha,J+2}^{(L)}$$, the final form
for the molar entropy is

$$
\bar{s}_{\alpha} = R^{0}\left[
\bar{a}_{\alpha,1}^{(L)}\ln{T} +
\sum_{j=2}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j-1}T^{j-1}
+ \bar{a}_{\alpha,J+2}^{(L)}
\right]
\tag{22}
$$
{: #equation-22}

The mass-based specific heat capacity $$C_{p\alpha}$$ is given by

$$
C_{p\alpha}
= \frac{R^{0}}{W_{\alpha}}\sum_{j=1}^{J} \bar{a}_{\alpha,j}^{(l)}T^{j-1}
= \sum_{j=1}^{J} a_{\alpha,j}^{(l)}T^{j-1}
\tag{23}
$$
{: #equation-23}

where the mass-based polynomial coefficients are defined as

$$
a_{\alpha,j}^{(l)} = \frac{R^{0}}{W_{\alpha}} \bar{a}_{\alpha,j}^{(l)}.
\tag{24}
$$
{: #equation-24}

Then the mass-based specific enthalpy for each species is

$$
h_{\alpha} = 
\sum_{j=1}^{J} \frac{a_{\alpha,j}^{(L)}}{j}T^{j}
+ a_{\alpha,J+1}^{(L)}
\tag{25}
$$
{: #equation-25}

and the mass-based specific entropy for each species is

$$
s_{\alpha} =
a_{\alpha,1}^{(L)}\ln{T} +
\sum_{j=2}^{J} \frac{a_{\alpha,j}^{(L)}}{j-1}T^{j-1}
+ a_{\alpha,J+2}^{(L)}.
\tag{26}
$$
{: #equation-26}
### 2.2.1. Temperature
{: #temperature}

The temperature may be obtained using the caloric equation of state
([6]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-6))
in the form

$$
E = \sum_{\alpha=1}^{N} Y_{\alpha} h_{\alpha} - R_{m}T +
\frac{1}{2}u_{k}u_{k}
\tag{27}
$$
{: #equation-27}

where the specific gas constant for the mixture is

$$
R_{m} = \sum_{\alpha=1}^{N} Y_{\alpha} R_{\alpha}.
\tag{28}
$$
{: #equation-28}

Substituting the polynomial form of the species enthalpy $$h_{\alpha}$$ from
([25]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-25))
gives

$$
E = \sum_{\alpha=1}^{N} Y_{\alpha}\left[
\sum_{j=1}^{J} \frac{a_{\alpha,j}^{(l)}}{j}T^{j} + a_{\alpha,J+1}^{(l)}
\right] - R_{m}T + \frac{1}{2}u_{k}u_{k}
\tag{29}
$$
{: #equation-29}

and gathering terms in successive powers of $$T$$ produces the non--linear algebraic
equation

$$
\begin{aligned}
f(T) &=  \left[
\left(\frac{1}{2}u_{k}u_{k} - E\right)
+ \sum_{\alpha=1}^{N} Y_{\alpha}a_{\alpha,J+1}^{(l)}
\right] \\
&+  \left[
\sum_{\alpha=1}^{N} Y_{\alpha}\left(a_{\alpha,1}^{(l)}-R_{\alpha}\right)
\right]T
+\sum_{j=2}^{J}\left[
\sum_{\alpha=1}^{N} Y_{\alpha}\frac{a_{\alpha,j}^{(l)}}{j}
\right]T^{j} = 0
\end{aligned}
\tag{30}
$$
{: #equation-30}

whose solution determines the temperature.

## 2.3. Molecular Transport
{: #SEC:MOLTRANS}
### 2.3.1. Constant Lewis Numbers
{: #constant-lewis-numbers}

By default, the molecular transport coefficients are represented using the relationship
[[5]({{ '/documentation/user-guide/references/' | relative_url }}#reference-5)]

$$
\frac{\lambda}{C_{p}} = A_{\lambda}\left(\frac{T}{T_{0}}\right)^{r}
\tag{31}
$$
{: #equation-31}

for the mixture thermal conductivity $$\lambda$$, where $$C_{p}$$ is the mixture value
of the specific heat capacity at constant pressure, and $$A_{\lambda}$$, $$r$$ and
$$T_{0}$$ are constants. Then the mixture dynamic viscosity $$\mu$$ is given by

$$
\mu = \frac{\lambda}{C_{p}}{\rm Pr}
\tag{32}
$$
{: #equation-32}

where $${\rm Pr}$$ is the mixture Prandtl number which is taken as a constant.\
The diffusive mass flux for species $$\alpha$$ may be represented using Fick's law as:

$$
\rho V_{\alpha,k} Y_{\alpha} =
-\rho D_{\alpha} \frac{\partial Y_{\alpha}}{\partial x_{k}}.
\tag{33}
$$
{: #equation-33}

in which the diffusion coefficient $$D_{\alpha}$$ for each species is given by

$$
D_{\alpha} = \frac{\lambda}{\rho C_{p}{Le}_{\alpha}}
\tag{34}
$$
{: #equation-34}

where $$Le_{\alpha}$$ is the Lewis number. The standard approach assumes that
$$Le_{\alpha}$$ is constant for each species.\
In this approximation the heat flux vector is given by

$$
q_{k} = -\lambda\frac{\partial T}{\partial x_{k}} +
\sum_{\alpha=1}^{N}\rho V_{\alpha,k} Y_{\alpha} h_{\alpha}
\tag{35}
$$
{: #equation-35}
### 2.3.2. Mixture Averaged Transport
{: #mixture-averaged-transport}

As an alternative, the molecular transport coefficients for the mixture are assembled
from molecular transport data for each individual species. This approach is more
accurate, and also allows for greater generality in the treatment of molecular transport
phenomena. For the diffusive mass flux, Fick's Law is replaced by

$$
\rho V_{\alpha,k} Y_{\alpha} =
- \hat{d}_{\alpha,k}
- \rho Y_{\alpha} D_{\alpha}
\theta_{\alpha}^{(T)}\frac{1}{T}\frac{\partial T}{\partial x_{k}}
\tag{36}
$$
{: #equation-36}

where $$D_{\alpha}$$ is now the mixture--averaged diffusion coefficient for species
$$\alpha$$, The quantity $$\hat{d}_{\alpha,k}$$ is given by

$$
\hat{d}_{\alpha,k} =
 \rho D_{\alpha}\frac{\partial Y_{\alpha}}{\partial x_{k}}
+\rho D_{\alpha}Y_{\alpha}\frac{1}{W_{m}}\frac{\partial W_{m}}{\partial x_{k}}
+\rho D_{\alpha}Y_{\alpha}\left(1-\frac{W_{\alpha}}{W_{m}}\right)
\frac{1}{P}\frac{\partial P}{\partial x_{k}}
\tag{37}
$$
{: #equation-37}

where $$W_{m}$$ is the effective molar mass for the mixture given by

$$
\frac{1}{W_{m}} = \sum_{\alpha=1}^{N}\frac{Y_{\alpha}}{W_{\alpha}}
\tag{38}
$$
{: #equation-38}

The second term on the right--hand side of
([36]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-36))
represents the thermal diffusion flux or Soret effect. The quantity
$$\theta_{\alpha}^{(T)}$$ is the mixture--averaged thermal diffusion ratio for species
$$\alpha$$. The heat flux vector is written as

$$
q_{k} = -\lambda\frac{\partial T}{\partial x_{k}} +
\sum_{\alpha=1}^{N}\rho V_{\alpha,k} Y_{\alpha} h_{\alpha}
	-\sum_{\alpha=1}^{N}\frac{R^{0}T}{W_{\alpha}}
	 \theta_{\alpha}^{(T)}\hat{d}_{\alpha,k}
\tag{39}
$$
{: #equation-39}

where $$\lambda$$ is now the mixture--averaged thermal conductivity. The final term
represents the diffusion thermal flux or Dufour effect. For completeness it should be
noted that the viscosity (see
eq.[8]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-8))
is also now a mixture--averaged quantity.

Values of the viscosity $$\mu_{\alpha}$$ and thermal conductivity $$\lambda_{\alpha}$$
for each species, together with values of the binary diffusion coefficients
$$D_{\alpha\beta}$$, are obtained using a set of polynomial fits to molecular data. The
polynomials take the form
[[6]({{ '/documentation/user-guide/references/' | relative_url }}#reference-6)]

$$
\begin{aligned}
\ln{\left(\frac{\mu_{\alpha}}{\mu_{0\alpha}}\right)} &= 
\sum_{j=1}^{J}a_{\alpha,j}\left[\ln{\left(\frac{T}{T_{0}}\right)}\right]^{j-1} \\
\ln{\left(\frac{\lambda_{\alpha}}{\lambda_{0\alpha}}\right)} &= 
\sum_{j=1}^{J}b_{\alpha,j}\left[\ln{\left(\frac{T}{T_{0}}\right)}\right]^{j-1} \\
\ln{\left(\frac{D_{\alpha\beta}^{(p_{0})}}{D_{0\alpha\beta}^{(p_{0})}}\right)}
&= 
\sum_{j=1}^{J}d_{\alpha\beta,j}
\left[\ln{\left(\frac{T}{T_{0}}\right)}\right]^{j-1}
\end{aligned}
\tag{40}
$$
{: #equation-40}

The binary thermal diffusion ratio is expressed as $$\theta_{\alpha\beta}^{(T)} =
\hat{\theta}_{\alpha\beta}^{(T)}X_{\alpha}X_{\beta}$$ where
$$X_{\alpha}=Y_{\alpha}W_{m}/W_{\alpha}$$ is the mole fraction of species $$\alpha$$.
The polynomial fit used for the binary thermal diffusion factor
$$\hat{\theta}_{\alpha\beta}^{(T)}$$ is in a slightly different form due to its weaker
dependence on temperature:

$$
\frac{\hat{\theta}_{\alpha\beta}^{(T)}}{\hat{\theta}_{0\alpha\beta}^{(T)}} =
\sum_{j=1}^{J}c_{\alpha\beta,j}\left(\frac{T}{T_{0}}\right)^{j-1}
\tag{41}
$$
{: #equation-41}

The polynomial coefficients $$a_{\alpha,j}$$,$$b_{\alpha,j}$$, $$c_{\alpha\beta,j}$$ and
$$d_{\alpha\beta,j}$$ are constant, and are precomputed and stored. Note that all of the
polynomial fits are evaluated relative to a reference temperature $$T_{0}$$ and for the
binary diffusion coefficients, also relative to a reference pressure $$p_{0}$$. For
pressures other than the reference pressure, the binary diffusion coefficients are given
by

$$
D_{\alpha\beta} = D_{\alpha\beta}^{(p_{0})}\frac{p_{0}}{p}
\tag{42}
$$
{: #equation-42}

A set of combination rules is used to obtain the mixture--averaged transport
coefficients from their species or species--pair values. For the viscosity, the
combination rule is
[[7]({{ '/documentation/user-guide/references/' | relative_url }}#reference-7)]

$$
\mu = \sum_{\alpha=1}^{N} \frac{X_{\alpha}\mu_{\alpha}}
{\sum_{\beta=1}^{N} X_{\beta}\Phi_{\alpha\beta}}
\tag{43}
$$
{: #equation-43}

where

$$
\Phi_{\alpha\beta} =
\frac{1}{\sqrt{8}}\left(1+\frac{W_{\alpha}}{W_{\beta}}\right)^{-1/2}
\left[1+\left(\frac{\mu_{\alpha}}{\mu_{\beta}}\right)^{1/2}
\left(\frac{W_{\beta}}{W_{\alpha}}\right)^{1/4}\right]^{2}
\tag{44}
$$
{: #equation-44}

For the thermal conductivity, the combination rule is
[[8]({{ '/documentation/user-guide/references/' | relative_url }}#reference-8)]

$$
\lambda = \frac{1}{2}\left[\sum_{\alpha=1}^{N} X_{\alpha}\lambda_{\alpha}
        + \frac{1}{\sum_{\alpha=1}^{N} X_{\alpha}/\lambda_{\alpha}}\right]
\tag{45}
$$
{: #equation-45}

and for the species diffusion coefficients, the combination rule is
[[9]({{ '/documentation/user-guide/references/' | relative_url }}#reference-9)]

$$
D_{\alpha} = \frac{\sum_{\beta\neq\alpha=1}^{N} X_{\beta}W_{\beta}}
{W_{m}\sum_{\beta\neq\alpha=1}^{N} X_{\beta}/D_{\alpha\beta}}
\tag{46}
$$
{: #equation-46}

Finally, the combination rule for the thermal diffusion ratio is
[[10]({{ '/documentation/user-guide/references/' | relative_url }}#reference-10)]

$$
\theta_{\alpha}^{(T)} =
\frac{\hat{\theta}_{\alpha}^{(T)}}{X_{\alpha}} =
\sum_{\beta\neq\alpha=1}^{N}
\hat{\theta}_{\alpha\beta}^{(T)}X_{\beta}
\tag{47}
$$
{: #equation-47}

This rule is applied for species $$\alpha$$ for which for which $$W_{\alpha}$$ is less
than a specified limiting value, typically taken to be 5kg/kmol. For all other species,
$$\theta_{\alpha}^{T}$$ is set equal to zero.

The logarithmic form of the polynomials
([40]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-40))
can be computationally expensive for large numbers of species $$N$$. There are $$N$$
species viscosities and $$N$$ species thermal conductivities, while the number of
independent binary diffusion coefficients is equal to $$\frac{1}{2} N(N+1)$$ and hence
scales as $$N^{2}$$. Noting that the combination rule for the species diffusion
coefficients
([46]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-46))
involves a reciprocal sum, it is convenient to refit the logarithmic data according to

$$
\begin{aligned}
\frac{\mu_{\alpha}}{\mu_{0\alpha}} &= 
\sum_{j=1}^{\hat{J}}\hat{a}_{\alpha,j}\left(\frac{T}{T_{0}}\right)^{j-1} \\
\frac{\lambda_{\alpha}}{\lambda_{0\alpha}} &= 
\sum_{j=1}^{\hat{J}}\hat{b}_{\alpha,j}\left(\frac{T}{T_{0}}\right)^{j-1} \\
\frac{D_{0\alpha\beta}^{(p_{0})}}{D_{\alpha\beta}^{(p_{0})}}
&= 
\left(\frac{T}{T_{0}}\right)^{-2}
\sum_{j=1}^{\hat{J}}\hat{d}_{\alpha\beta,j}\left(\frac{T}{T_{0}}\right)^{j-1}
\end{aligned}
\tag{48}
$$
{: #equation-48}

Note that the ratio of binary diffusion coefficients has been inverted, and that the
leading inverse square temperature dependence has been factored out from the polynomial.
Again, the polynomial coefficients $$\hat{a}_{\alpha,j}$$,$$\hat{b}_{\alpha,j}$$, and
$$\hat{d}_{\alpha\beta,j}$$ are precomputed and stored. Note that the original
polynomial for the thermal diffusion factor
([41]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-41))
is retained without refitting.

### 2.3.3. Diffusion Correction Velocity
{: #diffusion-correction-velocity}

Using either constant Lewis numbers or mixture--averaged transport does not guarantee
that the continuity equation will be recovered when all $$N$$ of the species mass
fraction equations
([4]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-4))
are summed. Instead, this procedure yields

$$
\frac{\partial}{\partial t}\rho +
\frac{\partial}{\partial x_{k}}\rho u_{k} =
-\sum_{\alpha=1}^{N} \frac{\partial}{\partial x_{k}}
\rho \hat{V}_{\alpha,k} Y_{\alpha}
\tag{49}
$$
{: #equation-49}

where the compatibility conditions
([10]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-10))
and
([16]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-16))
have been applied to the mass fractions and reaction rates respectively. The quantity
$$\hat{V}_{\alpha,k}$$ is not the true diffusion velocity but instead is an approximate
value resulting from the use of either constant Lewis numbers or mixture--averaged
transport. In general, the approximate value $$\hat{V}_{\alpha,k}$$ does not not satisfy
the compatibility condition
([11]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-11)).
Hence, by comparison with the continuity equation
([1]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-1)),
it is clear that the quantity on the right-hand side of
([49]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-49))is
an error term. This term can be removed by making a correction to the approximate
diffusion velocity according to
[[11]({{ '/documentation/user-guide/references/' | relative_url }}#reference-11)]:

$$
\rho V_{\alpha,k} = \rho \hat{V}_{\alpha,k} + \rho V^{(c)}_{k}
\tag{50}
$$
{: #equation-50}

where the diffusion correction velocity $$V^{(c)}_{k}$$ is given by the expression

$$
\rho V^{(c)}_{k} =
-\sum_{\alpha=1}^{N} \rho \hat{V}_{\alpha,k} Y_{\alpha}
\tag{51}
$$
{: #equation-51}

Applying the compatibility condition
([11]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-11)),
the modified form
([50]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-50))
ensures that the continuity equation
([1]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-1))
is recovered as required.

## 2.4. Radiation Heat Transfer
{: #SEC:RADCAL}

A simple approach to radiation heat transfer is implemented using the assumption that
the reacting mixture is optically thin. It is also assumed that most of the thermal
radiation interaction arises from a small subset of the species in the mixture. The rate
of radiation heat transfer is given by
[[12]({{ '/documentation/user-guide/references/' | relative_url }}#reference-12)] as

$$
\dot{q}_{R} = -4\sigma_{SB} K_{R}\left(T^{4} - T_{\infty}^{4}\right)
\tag{52}
$$
{: #equation-52}

where $$\sigma_{SB}$$ is the Stefan--Boltzmann constant, $$T_{\infty}$$ is the reference
temperature and $$K_{R}$$ is the Planck mean absorption coefficient for the mixture. The
Planck mean absorption coefficients for individual species are obtained from a
polynomial expression:

$$
K_{R\alpha} = \sum_{j=1}^{J}A_{\alpha,j}T^{j-1}
\tag{53}
$$
{: #equation-53}

where the coefficients $$A_{\alpha,j}$$ are constant. For the data provided in
[[12]({{ '/documentation/user-guide/references/' | relative_url }}#reference-12)] the
number of coefficients $$J$$ = 6 for each participating species (taken as
$${\rm CH}_{4}$$, $${\rm CO}$$, $${\rm CO}_{2}$$ and $${\rm H}_{2}{\rm O})$$. For all
other species $$K_{R\alpha}$$ = 0. The combination rule for the Planck mean absorption
coefficients is

$$
K_{R} = \sum_{\alpha=1}^{N}K_{R\alpha}p_{\alpha}
\tag{54}
$$
{: #equation-54}

where $$p_{\alpha}$$ is the partial pressure of species $$\alpha$$ in the mixture.

## 2.5. Reaction Rate
{: #reaction-rate}

Evaluation of the chemical production rate $$w_{\alpha}$$ for species mass fraction
makes use of the general formulation expressed by
([13]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-13))-([15]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-15)).
There is a summation over all steps in the reaction mechanism

$$
w_{\alpha} = W_{\alpha} \sum_{m=1}^{M} \bar{w}_{\alpha,m}
\tag{55}
$$
{: #equation-55}

where $$\bar{w}_{\alpha,m}$$ is the molar production rate of species $$\alpha$$ in the
step. Each step in the reaction mechanism may involve one of several possible special
cases.

### 2.5.1. Forward Reaction Rate
{: #forward-reaction-rate}

For a forward reaction step as expressed by

$$
\sum_{\alpha=1}^{N}\nu_{\alpha,m}'{\cal M}_{\alpha} \rightarrow
\sum_{\alpha=1}^{N}\nu_{\alpha,m}''{\cal M}_{\alpha}
\tag{56}
$$
{: #equation-56}

the molar production rate $$\bar{w}_{\alpha,m}$$ is given by

$$
\bar{w}_{\alpha,m} = 
\left(\nu_{\alpha,m}''-\nu_{\alpha,m}'\right)k_{m}(T)
\prod_{\beta=1}^{N}c_{\beta}^{\nu_{\beta,m}'}.
\tag{57}
$$
{: #equation-57}

with $$k_{m}(T)$$ given by
([14]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-14))
and $$c_{\beta}$$ by
([15]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-15)).
This is the simplest and most common type of reaction step.

### 2.5.2. Backward Reaction Rate: Gibbs Function
{: #backward-reaction-rate-gibbs-function}

In cases where a reaction step $$m$$ is specified using the equilibrium notation

$$
\sum_{\alpha=1}^{N}\nu_{\alpha,m}'{\cal M}_{\alpha} \rightleftharpoons
\sum_{\alpha=1}^{N}\nu_{\alpha,m}''{\cal M}_{\alpha}
\tag{58}
$$
{: #equation-58}

the molar production rate for a single species is given by

$$
\bar{w}_{\alpha,m} = 
\left(\nu_{\alpha,m}''-\nu_{\alpha,m}'\right)
\left[
 k_{f,m}(T) \prod_{\beta=1}^{N}c_{\beta}^{\nu_{\beta,m}'}
-k_{b,m}(T) \prod_{\beta=1}^{N}c_{\beta}^{\nu_{\beta,m}''}
\right].
\tag{59}
$$
{: #equation-59}

Often, only the data for the forward rate coefficient $$k_{f,m}(T)$$ are supplied, and
it becomes necessary to evaluate the backward rate coefficient $$k_{b,m}(T)$$ using the
equilibrium constant for concentrations

$$
K_{c,m} =
\prod_{\alpha=1}^{N}c_{\alpha}^{(\nu_{\alpha,m}''-\nu_{\alpha,m}')}
= \frac{k_{f,m}}{k_{b,m}}
\tag{60}
$$
{: #equation-60}

The relation between $$K_{c,m}$$ and the equilibrium constant for partial pressures
$$K_{p,m}^{0}$$ is given by

$$
K_{c,m} = K_{p,m}^{0}\left(\frac{p_{0}}{R^{0}T}\right)^{\Delta \nu_{m}}
\tag{61}
$$
{: #equation-61}

where $$p_{0}$$ is a reference pressure used to make $$K_{p,m}^{0}$$ dimensionless, and
$$\Delta \nu_{m} = \sum_{\alpha=1}^{N}(\nu_{\alpha,m}''-\nu_{\alpha,m}')$$ is the
difference in the total number of moles between reactants and products. In turn,
$$K_{p,m}^{0}$$ is related to the change in the molar Gibbs function according to

$$
-R^{0}T\ln{K_{p,m}^{0}} = \Delta\hat{G}_{m} =
\sum_{\alpha=1}^{N}\bar{g}_{\alpha}(\nu_{\alpha,m}''-\nu_{\alpha,m}')
\tag{62}
$$
{: #equation-62}

where $$\bar{g}_{\alpha}=\bar{h}_{\alpha}-T\bar{s}_{\alpha}$$ is the molar Gibbs
function for species $$\alpha$$. Using
([19]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-19))
and
([22]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-22)),
$$\bar{g}_{\alpha}$$ can be expressed conveniently as

$$
\frac{\bar{g}_{\alpha}}{R^{0}T} = \frac{\bar{a}_{\alpha,J+1}^{(L)}}{T}
- \bar{a}_{\alpha,1}^{(L)}\ln{T} 
+ (\bar{a}_{\alpha,1}^{(L)} - \bar{a}_{\alpha,J+2}^{(L)})
- \sum_{j=2}^{J} \frac{\bar{a}_{\alpha,j}^{(L)}}{j(j-1)}T^{j-1}
\tag{63}
$$
{: #equation-63}

Writing $$k_{f,m}$$ and $$k_{b,m}$$ in Arrhenius form according to
([14]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-14)),
and using
([60]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-60))
together with
([61]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-61))
and
([63]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-63))
yields a set of expressions for the parameters of the backwards reaction rate
coefficient

$$
\begin{aligned}
\ln{A_{b,m}} &=  \ln{A_{f,m}} \\
&+  \sum_{\alpha=1}^{N}(\nu_{\alpha,m}''-\nu_{\alpha,m}')
\left[
\bar{a}_{\alpha,1}^{(L)}-\bar{a}_{\alpha,J+2}^{(L)}
-\ln{\left(\frac{P_{0}}{R^{0}}\right)}
\right] \\
&-  \ln{A_{b,m}^{\Sigma}}(T)
\end{aligned}
\tag{64}
$$
{: #equation-64}

$$
\begin{aligned}
n_{b,m} &=  n_{f,m} 
-\sum_{\alpha=1}^{N}(\nu_{\alpha,m}''-\nu_{\alpha,m}')
\left[
\bar{a}_{\alpha,1}^{(L)}+1
\right]
\end{aligned}
\tag{65}
$$
{: #equation-65}

$$
\begin{aligned}
\frac{E_{b,m}}{R^{0}} &= 
\frac{E_{f,m}}{R^{0}} +
\sum_{\alpha=1}^{N}(\nu_{\alpha,m}''-\nu_{\alpha,m}')
\left[
	\bar{a}_{\alpha,J+1}^{(L)}
\right]
\end{aligned}
\tag{66}
$$
{: #equation-66}

Note that there is a non-Arrhenius contribution to
([64]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-64))
denoted by $$\ln{A_{b,m}^{\Sigma}}(T)$$. This term arises from the temperature
dependence of $$C_{p\alpha}$$, and is given by

$$
\ln{A_{b,m}^{\Sigma}}(T) = 
\sum_{\alpha=1}^{N}(\nu_{\alpha,m}''-\nu_{\alpha,m}')
\sum_{j=2}^{J}\frac{\bar{a}_{\alpha,j}^{(L)}T^{j}}{j(j-1)}.
\tag{67}
$$
{: #equation-67}

Due to this term the backward rate coefficient $$k_{b,m}$$ has a temperature dependence
over and above that indicated by the Arrhenius form. This means that the contribution
$$\ln{A_{b,m}^{\Sigma}}(T)$$ cannot be computed in advance and hence $$k_{b,m}$$ must be
evaluated "on the fly" during a simulation. This may be done by combining
([60]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-60))-([63]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-63))
to yield

$$
\ln{k_{b,m}} = \ln{k_{f,m}}
+\sum_{\alpha=1}^{N}(\nu_{\alpha,m}''-\nu_{\alpha,m}')
\left(\frac{\bar{g}_{\alpha}}{R^{0}T}-\ln\frac{p_{0}}{R^{0}}+\ln{T}\right)
\tag{68}
$$
{: #equation-68}
### 2.5.3. Third Bodies
{: #third-bodies}

In cases where a reaction step $$m$$ is of the form

$$
\sum_{\alpha=1}^{N}\nu_{\alpha,m}'{\cal M}_{\alpha} + M \rightarrow
\sum_{\alpha=1}^{N}\nu_{\alpha,m}''{\cal M}_{\alpha} + M
\tag{69}
$$
{: #equation-69}

the molar production rate for a species $$\alpha$$ is given by

$$
\bar{w}_{\alpha,m} = 
\left(\nu_{\alpha,m}''-\nu_{\alpha,m}'\right)k_{m}(T)
c_{M}\prod_{\beta=1}^{N}c_{\beta}^{\nu_{\beta,m}'}.
\tag{70}
$$
{: #equation-70}

where the concentration $$c_{M}$$ of the "third body" $$M$$ is given by

$$
c_{M} = \sum_{\alpha=1}^{N}\eta_{\alpha,M}c_{\alpha}
\tag{71}
$$
{: #equation-71}

in which the coefficients $$\eta_{\alpha,M}$$ are the third-body efficiencies for $$M$$.

### 2.5.4. Lindemann Forms
{: #LINDSTEP}

Some three--body reaction steps may have a specific reaction rate coefficient $$k$$
which depends on pressure as well as temperature. The simplest representation is the
Lindemann form
[[13]({{ '/documentation/user-guide/references/' | relative_url }}#reference-13)]:

$$
k_{L,m} = k_{\infty,m}\left(\frac{P_{r}}{1+P_{r}}\right)F_{m}
\tag{72}
$$
{: #equation-72}

where $$k_{\infty,m}$$ is the rate coefficient in the limit of high pressure and
$$F_{m}$$ is a constant normally taken equal to unity although other values may be
specified instead. The quantity $$P_{r}$$ is a "reduced pressure" defined as

$$
P_{r} = \frac{k_{0,m}}{k_{\infty,m}}c_{M}
\tag{73}
$$
{: #equation-73}

where $$k_{0,m}$$ is the rate coefficient in the limit of low pressure and $$c_{M}$$ is
the third--body concentration as defined in
([71]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-71)).
Both $$k_{\infty,m}$$ and $$k_{0,m}$$ have the standard Arrhenius form
([14]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-14)).
A Lindemann reaction step requires the specification of seven values, i.e. the three
parameters $$A$$, $$n$$ and $$E$$ for each of $$k_{\infty,m}$$ and $$k_{0,m}$$, together
with the value of $$F_{m}$$.

### 2.5.5. Troe Forms
{: #TROESTEP}

For some pressure--dependent three--body reaction steps the Lindemann form is found to
be insufficient and the Troe form is preferred
[[14]({{ '/documentation/user-guide/references/' | relative_url }}#reference-14)]. The
Lindemann representation
([72]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-72))
is retained with the reduced pressure $$P_{r}$$ defined as in
([73]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-73)),
but now $$F_{m}$$ is specified as a function

$$
\log F_{m} = \left[
1+\left(
\frac{\log P_{r} + c}{n-d(\log P_{r} + c)}
\right)^{2}
\right]^{-1}\log F_{\rm cent}
\tag{74}
$$
{: #equation-74}

The quantities $$c$$ and $$n$$ are defined as:

$$
c = c_{1} + c_{2}\log F_{\rm cent};\hspace{5mm}
n = n_{1} + n_{2}\log F_{\rm cent}
\tag{75}
$$
{: #equation-75}

where the standard values are $$c_{1} = -0.4$$, $$c_{2} = -0.67$$, $$n_{1} = 0.75$$,
$$n_{2} = -1.27$$ and $$d = 0.14$$. The function $$F_{\rm cent}$$ is given by

$$
F_{\rm cent} = \alpha_{1}\exp\left(-\frac{T}{T^{*}}\right)
                     + \alpha_{2}\exp\left(-\frac{T^{**}}{T}\right)
		     + \alpha_{3}\exp\left(-\frac{T}{T^{***}}\right).
\tag{76}
$$
{: #equation-76}

A total of seventeen values must be specified for a Troe step, consisting of the three
parameters $$A$$, $$n$$ and $$E$$ for each of $$k_{\infty,m}$$ and $$k_{0,m}$$, the
quantities $$\alpha_{1}$$, $$\alpha_{2}$$ and $$\alpha_{3}$$, $$T^{*}$$, $$T^{**}$$ and
$$T^{***}$$, and the constants $$c_{1}$$, $$c_{2}$$, $$n_{1}$$, $$n_{2}$$ and $$d$$.

### 2.5.6. SRI Forms
{: #SRISTEP}

Another form for pressure--dependent three--body reactions is due to SRI International
[[15]({{ '/documentation/user-guide/references/' | relative_url }}#reference-15)]. Again
the Lindemann representation defined by
([72]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-72))
and
([73]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-73))
is retained, but now the function $$F_{m}$$ is defined as

$$
F_{m} = d\left[
a \exp{\left(-\frac{b}{T}\right)}
+\exp{\left(-\frac{T}{c}\right)}
\right]^{X}T^{e}
\tag{77}
$$
{: #equation-77}

where $$d$$ and $$e$$ are normally set to unity, and $$X$$ is given by

$$
X = \frac{1}{1+\log^{2} P_{r}}.
\tag{78}
$$
{: #equation-78}

Each SRI step requires eleven values, which are the three parameters $$A$$, $$n$$ and
$$E$$ for each of $$k_{\infty,m}$$ and $$k_{0,m}$$, together with the five constants
$$a$$, $$b$$, $$c$$, $$d$$ and $$e$$.

### 2.5.7. PLOG Forms
{: #PLOGSTEP}

The PLOG form for for pressure--dependent reactions makes use of logarithmic
interpolation based on the pressure
[[16]({{ '/documentation/user-guide/references/' | relative_url }}#reference-16)]. Note
that the PLOG form is not confined to three--body reactions. The pressure--dependent
reaction rate constant $$k(p,T)$$ is found from the interpolation formula

$$
\ln k(p,T) = \ln k_{1}(T) + \left(\ln k_{2}(T) - \ln k_{1}(T)\right)
\left(\frac{\ln p - \ln p_{1}}{\ln p_{2} - \ln p_{1}}\right)
\tag{79}
$$
{: #equation-79}

where the pressure $$p$$ is assumed to lie between the two pressure levels $$p_{1}$$ and
$$p_{2}$$ (inclusive) with corresponding reaction rate constants $$k_{1}(T)$$ and
$$k_{2}(T)$$ evaluated according to the standard Arrhenius expression
([14]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-14)).
Each PLOG step requires four values for each pressure level, which are the pressure
$$p_{j}$$ together with the parameters $$A_{j}$$, $$n_{j}$$ and $$E_{j}$$ for the
corresponding reaction rate constant $$k_{j}(T)$$. There must be at least one pressure
level, and there can be may be as many pressure levels as are necessary to represent the
pressure dependence.

### 2.5.8. Other Forms
{: #OTHERSTEP}

A generic "Other" form for pressure--dependent three--body reactions follows the
Lindemann representation as given by
([72]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-72))
and
([73]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-73))
but allows the function $$F_{m}$$ to be specified using the subroutine `CHOTHR`. By
default this subroutine returns $$F_{m} = 1.0$$.

## 2.6. Boundary Conditions
{: #boundary-conditions}

The boundary conditions are specified using either the Navier--Stokes Characteristic
Boundary Condition (NSCBC) formulation
[[17]({{ '/documentation/user-guide/references/' | relative_url }}#reference-17)] or by
setting values of the relevant variables directly according to the type of boundary
condition required. It should be noted that the boundaries of the computational domain
correspond to cell faces in the finite--volume discretisation scheme. Hence the boundary
conditions are specified at points on the cell faces, and their effects are manifested
in the cell face fluxes rather than acting directly on the solution values stored at
cell centres.

The governing equations may be stated in conservative form at the boundary as

$$
\frac{\partial {\mathbf U}}{\partial t} +
\frac{\partial {\mathbf F}^{(n)}}{\partial x_{n}} =
{\mathbf T}^{(n)} +
{\mathbf D} + {\mathbf s}
\tag{80}
$$
{: #equation-80}

where the subscript $$n$$ denotes the direction normal to the boundary. Note that no
summation is implied by the repeated subscript. The vector of conserved variables
$${\mathbf U}$$ and the flux vector $${\mathbf F}^{(n)}$$ normal to the boundary are
given by

$$
{\mathbf U} =
\left[
\begin{array}{c}
\rho \\[2mm]
\rho u_{1} \\[2mm]
\rho u_{2} \\[2mm]
\rho u_{3} \\[2mm]
\rho E \\[2mm]
\rho Y_{1} \\[2mm]
\rho Y_{2} \\
\vdots \\
\rho Y_{N}
\end{array}
\right];\hspace{10mm}
{\mathbf F^{(n)}} =
\left[
\begin{array}{c}
\rho u_{n}\\[2mm]
\rho u_{n} u_{1} + p\delta_{1n}\\[2mm]
\rho u_{n} u_{2} + p\delta_{2n}\\[2mm]
\rho u_{n} u_{3} + p\delta_{3n}\\[2mm]
\rho u_{n} E + pu_{n}\\[2mm]
\rho u_{n} Y_{1} \\[2mm]
\rho u_{n} Y_{2} \\
\vdots \\
\rho u_{n} Y_{N}
\end{array}
\right]
\tag{81}
$$
{: #equation-81}

The convective flux gradient terms $${\mathbf T}^{(n)}$$ in the directions $$t_{1}$$ and
$$t_{2}$$ transverse to the boundary direction $$n$$ are expressed as

$$
{\mathbf T}^{(n)} =
\frac{\partial}{\partial x_{t_{1}}}
\left[
\begin{array}{c}
\rho u_{t_{1}}\\[2mm]
\rho u_{t_{1}} u_{1} + p\delta_{1t_{1}}\\[2mm]
\rho u_{t_{1}} u_{2} + p\delta_{2t_{1}}\\[2mm]
\rho u_{t_{1}} u_{3} + p\delta_{3t_{1}}\\[2mm]
\rho u_{t_{1}} E + pu_{t_1}\\[2mm]
\rho u_{t_{1}} Y_{1} \\[2mm]
\rho u_{t_{1}} Y_{2} \\
\vdots \\
\rho u_{t_{1}} Y_{N}
\end{array}
\right] +
\frac{\partial}{\partial x_{t_{2}}}
\left[
\begin{array}{c}
\rho u_{t_{2}}\\[2mm]
\rho u_{t_{2}} u_{1} + p\delta_{1t_{2}}\\[2mm]
\rho u_{t_{2}} u_{2} + p\delta_{2t_{2}}\\[2mm]
\rho u_{t_{2}} u_{3} + p\delta_{3t_{2}}\\[2mm]
\rho u_{t_{2}} E + pu_{t_2}\\[2mm]
\rho u_{t_{2}} Y_{1} \\[2mm]
\rho u_{t_{2}} Y_{2} \\
\vdots \\
\rho u_{t_{2}} Y_{N}
\end{array}
\right]
\tag{82}
$$
{: #equation-82}

The vector of molecular transport terms $${\mathbf D}$$ and the vector of source terms
$${\mathbf s}$$ are stated as

$$
{\mathbf D} =
\frac{\partial}{\partial x_{k}}
\left[
\begin{array}{c}
0 \\[2mm]
\tau_{k1} \\[2mm]
\tau_{k2} \\[2mm]
\tau_{k3} \\[2mm]
u_{m}\tau_{km} - q_{k} \\[2mm]
-\rho V_{1,k}Y_{1} \\[2mm]
-\rho V_{2,k}Y_{2} \\
\vdots \\
-\rho V_{N,k}Y_{N}
\end{array}
\right];\hspace{10mm}
{\mathbf s} =
\left[
\begin{array}{c}
0 \\[2mm]
0 \\[2mm]
0 \\[2mm]
0 \\[2mm]
0 \\[2mm]
w_{1} \\[2mm]
w_{2} \\
\vdots \\
w_{N}
\end{array}
\right]
\tag{83}
$$
{: #equation-83}

The classical NSCBC formalism
[[17]({{ '/documentation/user-guide/references/' | relative_url }}#reference-17)]
operates within the Local One-Dimensional Inviscid (LODI) approximation, in which only
the convective terms normal to the boundary are retained for the purposes of boundary
condition analysis using a characteristic decomposition. The transverse convective
terms, the molecular transport terms and the source terms are all neglected.

The characteristic decomposition begins by restating the governing equations using a set
of primitive variables. The choice of primitive variables is not unique, but it has been
found convenient to choose a set that includes the pressure as one of the variables.

In LODI form the equations expressed in primitive variables become

$$
\frac{\partial {\mathsf U}}{\partial t} + 
{\mathsf A^{(n)}}\frac{\partial {\mathsf U}}{\partial x_{n}} = 0
\tag{84}
$$
{: #equation-84}

(no summation) where the vector of primitive variables $${\mathsf U}$$ and the matrix
$${\mathsf A}^{(n)}$$ are given by

$$
{\mathsf U} =
\left[
\begin{array}{c}
\rho \\[2mm]
u_{1} \\[2mm]
u_{2} \\[2mm]
u_{3} \\[2mm]
p \\[2mm]
Y_{1} \\[2mm]
Y_{2} \\
\vdots \\
Y_{N}
\end{array}
\right];\hspace{10mm}
{\mathsf A}^{(n)} =
\left[
\begin{array}{ccccccccc}
u_{n} & \rho\delta_{1n} & \rho\delta_{2n} & \rho\delta_{3n} & 0 & 0 & 0 &
\ldots & 0 \\[2mm]
0 & u_{n} & 0 & 0 & \delta_{1n}/\rho & 0 & 0 & \ldots & 0 \\[2mm]
0 & 0 & u_{n} & 0 & \delta_{2n}/\rho & 0 & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & u_{n} & \delta_{3n}/\rho & 0 & 0 & \ldots & 0 \\[2mm]
0 & \gamma p\delta_{1n} & \gamma p\delta_{2n} & \gamma p\delta_{3n} &  u_{n} &
0 & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & 0 & 0 & u_{n} & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & 0 & 0 & 0 & u_{n} & \ldots & 0 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \ddots &
\vdots \\
0 & 0 & 0 & 0 & 0 & 0 & 0 & \ldots & u_{n} \\
\end{array}
\right]
\tag{85}
$$
{: #equation-85}

where $$\gamma$$ is the ratio of specific heat capacities for the mixture given by

$$
\gamma = \frac{C_{p}}{C_{v}}
       = \frac{\sum_{\alpha=1}^{N} Y_{\alpha}C_{p\alpha}}
              {\sum_{\alpha=1}^{N} Y_{\alpha}C_{v\alpha}}
\tag{86}
$$
{: #equation-86}

It is helpful to note that the derivatives of the convective and primitive variables are
related using the Jacobian matrix $${\mathbf P}$$ given by

$$
{\mathbf P} = \frac{\partial {\mathbf U}}{\partial {\mathsf U}} =
\left[
\begin{array}{ccccccccc}
1 & 0 & 0 & 0 & 0 & 0 & 0 & \ldots & 0 \\
u & \rho & 0 & 0 & 0 & 0 & 0 & \ldots & 0 \\
v & 0 & \rho & 0 & 0 & 0 & 0 & \ldots & 0 \\
w & 0 & 0 & \rho & 0 & 0 & 0 & \ldots & 0 \\
E-C_{v}T & \rho u & \rho v & \rho w & \frac{1}{\gamma -1} &
\rho \hat{h}_{1} & \rho \hat{h}_{2} & \ldots & \rho \hat{h}_{N} \\
Y_{1} & 0 & 0 & 0 & 0 & \rho & 0 & \ldots & 0 \\
Y_{2} & 0 & 0 & 0 & 0 & 0 & \rho & \ldots & 0 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \ddots &
\vdots \\
Y_{N} & 0 & 0 & 0 & 0 & 0 & 0 & \ldots & \rho \\
\end{array}
\right]
\tag{87}
$$
{: #equation-87}

where $$\hat{h}_{\alpha}$$ is the augmented species enthalpy given by

$$
\hat{h}_{\alpha} = h_{\alpha} - C_{p}T\frac{R_{\alpha}}{R_{m}}.
\tag{88}
$$
{: #equation-88}

The boundary-normal convective fluxes $${\mathbf C^{(n)}}$$ may be related to the
spatial gradients of the primitive variables according to
$${\mathbf C}^{(n)}={\mathbf Q}^{(n)}.\left(\nabla_{(n)}{\mathsf S}\right)$$ where the
matrix $${\mathbf Q}^{(n)} = \partial {\mathbf C}^{(n)}/\partial {\mathsf U} =$$

$$
\left[
\begin{array}{ccccccccc}
u_{n} & \rho\delta_{1n} & \rho\delta_{2n} & \rho\delta_{3n} & 0 & 0 & 0 &
\ldots & 0 \\
u_{1}u_{n} & \rho (u_{n}+u_{1}\delta_{1n}) & \rho u_{1}\delta_{2n} &
\rho u_{1}\delta_{3n} & \delta_{1n} & 0 & 0 & \ldots & 0 \\
u_{2}u_{n} & \rho u_{2}\delta_{1n} & \rho (u_{n} + u_{2}\delta_{2n}) &
\rho u_{2}\delta_{3n} & \delta_{2n} & 0 & 0 & \ldots & 0 \\
u_{3}u_{n} & \rho u_{3}\delta_{1n} & \rho u_{3}\delta_{2n} &
\rho (u_{n} + u_{3}\delta_{3n}) & \delta_{3n} & 0 & 0 & \ldots & 0 \\
u_{n}(E-C_{v}T) & Q_{5,2} & Q_{5,3} & Q_{5,4} & \frac{u_{n}\gamma}{\gamma -1} &
\rho u_{n} \hat{h}_{1} & \rho u_{n} \hat{h}_{2} & \ldots &
\rho u_{n} \hat{h}_{N} \\
u_{n}Y_{1} &
\rho Y_{1}\delta_{1n} & \rho Y_{1}\delta_{2n} & \rho Y_{1}\delta_{3n} & 0 &
\rho u_{n} & 0 & \ldots & 0 \\
u_{n}Y_{2} &
\rho Y_{2}\delta_{1n} & \rho Y_{2}\delta_{2n} & \rho Y_{2}\delta_{3n} & 0 &
0 & \rho u_{n} & \ldots & 0 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \ddots &
\vdots \\
u_{n}Y_{N} &
\rho Y_{N}\delta_{1n} & \rho Y_{N}\delta_{2n} & \rho Y_{N}\delta_{3n} & 0 &
0 & 0 & \ldots & \rho u_{n} \\
\end{array}
\right]
\tag{89}
$$
{: #equation-89}

in which the terms $$Q_{5,i+1} = (\rho E + p)\delta_{ni} + \rho u_{n}u_{i}$$ for
$$i=1,\ldots,3$$.\
A final transformation into characteristic form is achieved through the decomposition
$${\mathsf A}^{(n)} = {\mathsf S}^{(n)}\Lambda^{(n)}
\left({\mathsf S}^{(n)}\right)^{-1}$$ where $$\Lambda^{(n)}$$ is the diagonal matrix of
the eigenvalues of $${\mathsf A}^{(n)}$$. The eigenvalues are listed in order as
$$\lambda_{r}^{(n)} =
{(u_{n}-a),u_{n},u_{n},u_{n},(u_{n}+a),u_{n},\ldots,u_{n}}$$ with $$r=1,\ldots,N+5$$, in
which $$a$$ is the speed of sound for the mixture given by $$a^{2}=\gamma R_{m} T$$. The
columns of the matrix $${\mathsf S}^{(n)}$$ are the right eigenvectors of
$${\mathsf A}^{(n)}$$:

$$
{\mathsf S}^{(n)} = 
\left[
\begin{array}{ccccccccc}
1/a^{2} & \delta_{1n} & \delta_{2n} &
\delta_{3n} & 1/a^{2} & 0 & 0 & \ldots & 0 \\[2mm]
-\delta_{1n}/\rho a & 1-\delta_{1n} & 0 & 0 &
\delta_{1n}/\rho a & 0 & 0 & \ldots & 0 \\[2mm]
-\delta_{2n}/\rho a & 0 & 1-\delta_{2n} & 0 &
\delta_{2n}/\rho a & 0 & 0 & \ldots & 0 \\[2mm]
-\delta_{3n}/\rho a & 0 & 0 & 1-\delta_{3n} &
\delta_{3n}/\rho a & 0 & 0 & \ldots & 0 \\[2mm]
1 & 0 & 0 & 0 & 1 & 0 & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & 0 & 0 & 1 & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & 0 & 0 & 0 & 1 & \ldots & 0 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \ddots &
\vdots \\
0 & 0 & 0 & 0 & 0 & 0 & 0 & \ldots & 1 \\
\end{array}
\right]
\tag{90}
$$
{: #equation-90}

and the corresponding inverse matrix is

$$
\left({\mathsf S}^{(n)}\right)^{-1} = 
\left[
\begin{array}{ccccccccc}
0 & -\delta_{1n}\rho a/2 & -\delta_{2n}\rho a/2 & -\delta_{3n}\rho a/2 &
1/2 & 0 & 0 & \ldots & 0 \\[2mm]
\delta_{1n} & 1-\delta_{1n} & 0 & 0 & -\delta_{1n}/a^{2} &
0 & 0 & \ldots & 0
\\[2mm]
\delta_{2n} & 0 & 1-\delta_{2n} & 0 & -\delta_{2n}/a^{2} &
0 & 0 & \ldots & 0
\\[2mm]
\delta_{3n} & 0 & 0 & 1-\delta_{3n} & -\delta_{3n}/a^{2} &
0 & 0 & \ldots & 0
\\[2mm]
0 & \delta_{1n}\rho a/2 & \delta_{2n}\rho a/2 & \delta_{3n}\rho a/2 &
1/2 & 0 & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & 0 & 0 & 1 & 0 & \ldots & 0 \\[2mm]
0 & 0 & 0 & 0 & 0 & 0 & 1 & \ldots & 0 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \ddots &
\vdots \\
0 & 0 & 0 & 0 & 0 & 0 & 0 & \ldots & 1 \\
\end{array}
\right]
\tag{91}
$$
{: #equation-91}

The LODI characteristic form is obtained by premultiplying
([84]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-84))
by $$\left({\mathsf S}^{(n)}\right)^{-1}$$ to yield

$$
\frac{\partial {\mathcal U}^{(n)}}{\partial t} + 
{\mathcal L}^{(n)} = 0
\tag{92}
$$
{: #equation-92}

where the vectors $$\partial {\mathcal U}^{(n)}/\partial t$$ and $${\mathcal L}^{(n)}$$
are given by

$$
\frac{\partial {\mathcal U}^{(n)}}{\partial t} =
\left[
\begin{array}{c}
\frac{1}{2}\left(\frac{\partial p}{\partial t}
          -\rho a\frac{\partial u_{n}}{\partial t}\right) \\[2mm]
\frac{\partial \rho}{\partial t}
          -\frac{1}{a^{2}}\frac{\partial p}{\partial t} \\[2mm]
\frac{\partial}{\partial t}
\left(u_{1}+(u_{2}-u_{1})\delta_{1n}\right) \\[2mm]
\frac{\partial}{\partial t}
\left(u_{3}+(u_{2}-u_{3})\delta_{3n}\right) \\[2mm]
\frac{1}{2}\left(\frac{\partial p}{\partial t}
          +\rho a\frac{\partial u_{n}}{\partial t}\right) \\[2mm]
\frac{\partial Y_{1}}{\partial t} \\[2mm]
\frac{\partial Y_{2}}{\partial t} \\
\vdots \\
\frac{\partial Y_{N}}{\partial t}
\end{array}
\right];\hspace{2mm}
{\mathcal L}^{(n)} =
\left[
\begin{array}{c}
(u_{n}-a)\frac{1}{2}\left(\frac{\partial p}{\partial x_{n}}
          -\rho a\frac{\partial u_{n}}{\partial x_{n}}\right) \\[2mm]
u_{n}\left(\frac{\partial \rho}{\partial x_{n}}
          -\frac{1}{a^{2}}\frac{\partial p}{\partial x_{n}}\right) \\[2mm]
u_{n}\frac{\partial}{\partial x_{n}}
\left(u_{1}+(u_{2}-u_{1})\delta_{1n}\right) \\[2mm]
u_{n}\frac{\partial}{\partial x_{n}}
\left(u_{3}+(u_{2}-u_{3})\delta_{3n}\right) \\[2mm]
(u_{n}+a)\frac{1}{2}\left(\frac{\partial p}{\partial x_{n}}
          +\rho a\frac{\partial u_{n}}{\partial x_{n}}\right) \\[2mm]
u_{n}\frac{\partial Y_{1}}{\partial x_{n}} \\[2mm]
u_{n}\frac{\partial Y_{2}}{\partial x_{n}} \\
\vdots \\
u_{n}\frac{\partial Y_{N}}{\partial x_{n}}
\end{array}
\right]
\tag{93}
$$
{: #equation-93}

In physical terms the vector $$\partial {\mathcal U}^{(n)}/\partial t$$ describes the
amplitude variations of waves travelling across the boundary at the speeds given by the
eigenvalues $$\lambda_{r}^{n}$$. The vector
$${\mathcal L}^{(n)} = \Lambda^{(n)}\left({\mathsf S}^{(n)}\right)^{-1}
\left(\nabla_{(n)}{\mathsf U}\right)$$ describes the contribution to the amplitude
variations due to spatial gradients of the primitive variables. The elements
$${\mathcal L}_{1}^{(n)}$$ and $${\mathcal L}_{5}^{(n)}$$ describe the left--running and
right--running acoustic waves respectively, while the remaining elements describe the
convective transport of entropy ($${\mathcal L}_{2}^{(n)}$$), the transverse velocity
components ($${\mathcal L}_{3}^{(n)}$$ and $${\mathcal L}_{4}^{(n)}$$), and the species
mass fractions ($${\mathcal L}_{5+\alpha}^{(n)}$$).

The strict LODI approximation
[[17]({{ '/documentation/user-guide/references/' | relative_url }}#reference-17)] may be
relaxed somewhat, for example by retaining the source terms and/or the molecular
transport termss in
([80]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-80))
and throughout the subsequent analysis
[[18]({{ '/documentation/user-guide/references/' | relative_url }}#reference-18)].
Source terms at the primitive and characteristic levels are given by

$$
{\mathsf s} =
\left[
\begin{array}{c}
0 \\[2mm]
0 \\[2mm]
0 \\[2mm]
0 \\[2mm]
{\mathsf s}_{p} \\[2mm]
w_{1}/\rho \\[2mm]
w_{2}/\rho \\
\vdots \\
w_{N}/\rho
\end{array}
\right] \hspace{20mm}
{\mathcal S}^{(n)} =
\left[
\begin{array}{c}
\frac{1}{2}{\mathsf s}_{p} \\[2mm]
-\frac{1}{a^{2}}{\mathsf s}_{p} \\[2mm]
0 \\[2mm]
0 \\[2mm]
\frac{1}{2}{\mathsf s}_{p} \\[2mm]
w_{1}/\rho \\[2mm]
w_{2}/\rho \\
\vdots \\
w_{N}/\rho
\end{array}
\right]
\tag{94}
$$
{: #equation-94}

where $${\mathsf s}_{p} =
-(\gamma-1)\sum_{\alpha=1}^{N}\hat{h}_{\alpha}w_{\alpha}$$ with
$$\hat{h}_{\alpha} = h_{\alpha} - C_{p}TR_{\alpha}/R_{m}$$. The molecular transport
terms at the primitive and characteristic level are

$$
{\mathsf D} =
\left[
\begin{array}{c}
0 \\[2mm]
\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\tau_{1k} \\[2mm]
\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\tau_{2k} \\[2mm]
\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\tau_{3k} \\[2mm]
{\mathsf D}_{p} \\[2mm]
-\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\rho V_{1,k}Y_{1} \\[2mm]
-\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\rho V_{2,k}Y_{2} \\[2mm]
\vdots \\
-\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\rho V_{N,k}Y_{N}
\end{array}
\right] \hspace{10mm}
{\mathcal D}^{(n)} =
\left[
\begin{array}{c}
\frac{1}{2}{\mathsf D}_{p} - 
\frac{a}{2}\left(
\delta_{1n}\frac{\partial}{\partial x_{k}}\tau_{1k} +
\delta_{2n}\frac{\partial}{\partial x_{k}}\tau_{2k} +
\delta_{3n}\frac{\partial}{\partial x_{k}}\tau_{3k}
\right) \\[2mm]
(1-\delta_{1n})\frac{1}{\rho}
\frac{\partial}{\partial x_{k}}\tau_{1k} -
\frac{\delta_{1n}}{a^{2}}{\mathsf D}_{p} \\[2mm]
(1-\delta_{2n})\frac{1}{\rho}
\frac{\partial}{\partial x_{k}}\tau_{2k} -
\frac{\delta_{2n}}{a^{2}}{\mathsf D}_{p} \\[2mm]
(1-\delta_{3n})\frac{1}{\rho}
\frac{\partial}{\partial x_{k}}\tau_{3k} -
\frac{\delta_{3n}}{a^{2}}{\mathsf D}_{p} \\[2mm]
\frac{1}{2}{\mathsf D}_{p} + 
\frac{a}{2}\left(
\delta_{1n}\frac{\partial}{\partial x_{k}}\tau_{1k} +
\delta_{2n}\frac{\partial}{\partial x_{k}}\tau_{2k} +
\delta_{3n}\frac{\partial}{\partial x_{k}}\tau_{3k}
\right) \\[2mm]
-\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\rho V_{1,k}Y_{1} \\[2mm]
-\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\rho V_{2,k}Y_{2} \\[2mm]
\vdots \\
-\frac{1}{\rho}\frac{\partial}{\partial x_{k}}\rho V_{N,k}Y_{N}
\end{array}
\right]
\tag{95}
$$
{: #equation-95}

in which

$$
{\mathsf D}_{p} = (\gamma - 1)
\left[
\tau_{km}\frac{\partial u_{m}}{\partial x_{k}} -
\frac{\partial q_{k}}{\partial x_{k}} +
\sum_{\alpha=1}^{N}\hat{h}_{\alpha}\frac{\partial}{\partial x_{k}}
\rho V_{\alpha,k}Y_{\alpha}
\right]
\tag{96}
$$
{: #equation-96}

Equally, the transverse terms may be retained in
([80]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-80))
and carried through the analysis
[[19]({{ '/documentation/user-guide/references/' | relative_url }}#reference-19)]. The
transverse terms at the primitive level are

$$
{\mathsf T}^{(n)} =
\left[
\begin{array}{c}
-\frac{\partial\rho u_{t_{1}}}{\partial x_{t_{1}}} -
\frac{\partial\rho u_{t_{2}}}{\partial x_{t_{2}}} \\[2mm]
-u_{t_{1}}\frac{\partial u_{1}}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial u_{1}}{\partial x_{t_{2}}} -
\frac{\left(\delta_{1t_{1}}+\delta_{1t_{2}}\right)}{\rho}
\frac{\partial p}{\partial x_{1}} \\[2mm]
-u_{t_{1}}\frac{\partial u_{2}}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial u_{2}}{\partial x_{t_{2}}} -
\frac{\left(\delta_{2t_{1}}+\delta_{2t_{2}}\right)}{\rho}
\frac{\partial p}{\partial x_{2}}\\[2mm]
-u_{t_{1}}\frac{\partial u_{3}}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial u_{3}}{\partial x_{t_{2}}} -
\frac{\left(\delta_{3t_{1}}+\delta_{3t_{2}}\right)}{\rho}
\frac{\partial p}{\partial x_{3}}\\[2mm]
-u_{t_{1}}\frac{\partial p}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial p}{\partial x_{t_{2}}} - 
\gamma p \left(
\frac{\partial u_{t_{1}}}{\partial x_{t_{1}}} +
\frac{\partial u_{t_{2}}}{\partial x_{t_{2}}} \right) \\[2mm]
-u_{t_{1}} \frac{\partial Y_{1}}{\partial x_{t_{1}}} -
u_{t_{2}} \frac{\partial Y_{1}}{\partial x_{t_{2}}} \\[2mm]
-u_{t_{1}} \frac{\partial Y_{2}}{\partial x_{t_{1}}} -
u_{t_{2}} \frac{\partial Y_{2}}{\partial x_{t_{2}}} \\
\vdots \\
-u_{t_{1}} \frac{\partial Y_{N}}{\partial x_{t_{1}}} -
u_{t_{2}} \frac{\partial Y_{N}}{\partial x_{t_{2}}} \\
\end{array}
\right]
\tag{97}
$$
{: #equation-97}

while the transverse terms at the characteristic level are

$$
{\mathcal T}^{(n)} =
\left[
\begin{array}{c}
-\frac{1}{2}\left[
u_{t_{1}}\frac{\partial p}{\partial x_{t_{1}}} +
u_{t_{2}}\frac{\partial p}{\partial x_{t_{2}}} +
\gamma p \left(
\frac{\partial u_{t_{1}}}{\partial x_{t_{1}}} +
\frac{\partial u_{t_{2}}}{\partial x_{t_{2}}}
\right) -
\rho a \left(
u_{t_{1}}\frac{\partial u_{n}}{\partial x_{t_{1}}} +
u_{t_{2}}\frac{\partial u_{n}}{\partial x_{t_{2}}}
\right)
\right] \\[2mm]
-u_{t_{1}}\frac{\partial\rho}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial\rho}{\partial x_{t_{2}}} +
\frac{1}{a^{2}}\left(
u_{t_{1}}\frac{\partial p}{\partial x_{1}} +
u_{t_{2}}\frac{\partial p}{\partial x_{2}}
\right) \\[2mm]
-u_{t_{1}}\frac{\partial u_{t_{1}}}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial u_{t_{1}}}{\partial x_{t_{2}}} -
\frac{1}{\rho}\frac{\partial p}{\partial x_{t_{1}}} \\[2mm]
-u_{t_{1}}\frac{\partial u_{t_{2}}}{\partial x_{t_{1}}} -
u_{t_{2}}\frac{\partial u_{t_{2}}}{\partial x_{t_{2}}} -
\frac{1}{\rho}\frac{\partial p}{\partial x_{t_{2}}} \\[2mm]
-\frac{1}{2}\left[
u_{t_{1}}\frac{\partial p}{\partial x_{t_{1}}} +
u_{t_{2}}\frac{\partial p}{\partial x_{t_{2}}} +
\gamma p \left(
\frac{\partial u_{t_{1}}}{\partial x_{t_{1}}} +
\frac{\partial u_{t_{2}}}{\partial x_{t_{2}}}
\right) +
\rho a \left(
u_{t_{1}}\frac{\partial u_{n}}{\partial x_{t_{1}}} +
u_{t_{2}}\frac{\partial u_{n}}{\partial x_{t_{2}}}
\right)
\right] \\[2mm]
-u_{t_{1}} \frac{\partial Y_{1}}{\partial x_{t_{1}}} -
u_{t_{2}} \frac{\partial Y_{1}}{\partial x_{t_{2}}} \\[2mm]
-u_{t_{1}} \frac{\partial Y_{2}}{\partial x_{t_{1}}} -
u_{t_{2}} \frac{\partial Y_{2}}{\partial x_{t_{2}}} \\
\vdots \\
-u_{t_{1}} \frac{\partial Y_{N}}{\partial x_{t_{1}}} -
u_{t_{2}} \frac{\partial Y_{N}}{\partial x_{t_{2}}} \\
\end{array}
\right]
\tag{98}
$$
{: #equation-98}
### 2.6.1. Outflow Boundary Conditions
{: #outflow-boundary-conditions}

**NSCBC Subsonic Non--reflecting Outflow**\
An acoustically non--reflecting outflow boundary condition may be imposed by allowing
outgoing acoustic waves to leave the domain while setting the amplitude variation of any
incoming acoustic waves to zero. On a left--hand boundary the right--going wave
amplitude variation is $${\mathcal L}_{5}^{(n)}$$, while on a right--hand boundary the
left-going wave amplitude variation is $${\mathcal L}_{1}^{(n)}$$. The non--reflecting
outflow boundary condition is then given by

$$
\begin{aligned}
{\mathcal L}_{5}^{(n)} &=  0\hspace{3mm}{\rm (left);} \\
{\mathcal L}_{1}^{(n)} &=  0\hspace{3mm}{\rm (right)}.
\end{aligned}
\tag{99}
$$
{: #equation-99}

Often it is desirable to impose a partially--reflecting boundary condition in order to
allow the pressure at the boundary to track some required distant value denoted by
$$p_{\infty}$$. This is done using the prescription

$$
\begin{aligned}
{\mathcal L}_{5}^{(n)} &=  
\frac{\sigma}{2L}a(1-M_{b}^{2})(p-p_{\infty})
\hspace{3mm}{\rm (left);} \\
{\mathcal L}_{1}^{(n)} &=  
\frac{\sigma}{2L}a(1-M_{b}^{2})(p-p_{\infty})
\hspace{3mm}{\rm (right)}
\end{aligned}
\tag{100}
$$
{: #equation-100}

where $$\sigma$$ is a constant having the nominal value $$0.287$$, $$L$$ is the length
scale of the domain in the boundary--normal direction and $$M_{b}$$ is a representative
Mach number at the boundary. Inclusion of the transverse terms may be helpful in
situations where the direction of the outflow does not remain normal to the boundary,
and is achieved by setting

$$
\begin{aligned}
{\mathcal L}_{5}^{(n)} &=  
\frac{\sigma}{2L}a(1-M_{b}^{2})(p-p_{\infty}) +
(1-\beta_{t}){\mathcal T}_{5}^{(n)} + \beta_{t}{\mathcal T}_{5,\infty}^{(n)}
\hspace{3mm}{\rm (left);} \\
{\mathcal L}_{1}^{(n)} &=  
\frac{\sigma}{2L}a(1-M_{b}^{2})(p-p_{\infty}) +
(1-\beta_{t}){\mathcal T}_{1}^{(n)} + \beta_{t}{\mathcal T}_{1,\infty}^{(n)}
\hspace{3mm}{\rm (right)}
\end{aligned}
\tag{101}
$$
{: #equation-101}

Here, the quantities $${\mathcal T}_{5,\infty}^{(n)}$$ and
$${\mathcal T}_{1,\infty}^{(n)}$$ denote the required distant value of the corresponding
set of transverse terms, while $$\beta_{t}$$ is a constant. It has been suggested
[[19]({{ '/documentation/user-guide/references/' | relative_url }}#reference-19)] that
distant values of the pressure $$p_{\infty}$$ and the transverse terms
$${\mathcal T}_{5,\infty}^{(n)}$$ and/or $${\mathcal T}_{1,\infty}^{(n)}$$ may be
obtained from a suitable potential flow solution, while the constant $$\beta_{t}$$ may
be chosen with reference to the Mach number $$M_{b}$$
[[20]({{ '/documentation/user-guide/references/' | relative_url }}#reference-20)].

Note that the effects of molecular transport may be included if required by adding the
terms $$(1-\beta_{d}){\mathcal D}_{5}^{n} + \beta_{d}{\mathcal D}_{5,\infty}^{n}$$ to
eqn
([101]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-101))(left)
and adding the terms
$$(1-\beta_{d}){\mathcal D}_{1}^{n} + \beta_{d}{\mathcal D}_{1,\infty}^{n}$$ to eqn
([101]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-101))(right).
Similarly the influence of the source terms may be included by adding the terms
$$(1-\beta_{s}){\mathcal S}_{5}^{n} + \beta_{s}{\mathcal S}_{5,\infty}^{n}$$ to eqn
([101]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-101))(left)
and adding the terms
$$(1-\beta_{s}){\mathcal S}_{1}^{n} + \beta_{s}{\mathcal S}_{1,\infty}^{n}$$ to eqn
([101]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-101))(right).
Here, the quantities $${\mathcal D}_{5,\infty}^{(n)}$$ and
$${\mathcal D}_{1,\infty}^{(n)}$$ are the notional distant values of the corresponding
molecular transport terms, $${\mathcal S}_{5,\infty}^{(n)}$$ and
$${\mathcal S}_{1,\infty}^{(n)}$$ are the notional distant values for the source terms,
and $$\beta_{d}$$ and $$\beta_{s}$$ are suitably chosen constants.

At the boundary, the outgoing wave amplitude variation $${\mathcal L}_{5}^{(n)}$$ or
$${\mathcal L}_{1}^{(n)}$$ is computed using interior data for the relevant primitive
variables and their gradients. The incoming wave amplitude variation is imposed from the
boundary condition. Then the pressure gradient and normal velocity gradient are
calculated from

$$
\frac{\partial p}{\partial x_{n}} =
\frac{ {\mathcal L}_{5}^{(n)}}{u_{n}+a}+
\frac{ {\mathcal L}_{1}^{(n)}}{u_{n}-a};\hspace{10mm}
\frac{\partial u_{n}}{\partial x_{n}} =
\frac{1}{\rho a}\left(\frac{ {\mathcal L}_{5}^{(n)}}{u_{n}+a}-
\frac{ {\mathcal L}_{1}^{(n)}}{u_{n}-a}\right)
\tag{102}
$$
{: #equation-102}

(no summation) and these gradients are used in calculating the convective fluxes at the
boundary points.

Boundary conditions at the outflow are required also for the diffusive fluxes. The
tangential components of the viscous stress tensor are set to zero along with the normal
components of the heat flux vector and the diffusive flux vector:

$$
\tau_{nt_{1}} = \tau_{nt_{2}} = 0; \hspace{4mm}
q_{n} = 0; \hspace{4mm}
\rho V_{\alpha,n}Y_{\alpha} = 0
\tag{103}
$$
{: #equation-103}

and these values are used to update the diffusive fluxes at the boundary points.\
**Subsonic Reflecting Outflow**\
This boundary condition is imposed by setting the pressure at the boundary points
directly using $$p=p_{\infty}$$ where $$p_{\infty}$$ is the required value. The
diffusive boundary conditions are the same as for the NSCBC non--relecting outflow
boundary condition.\
**Linearised Subsonic Non-reflecting Outflow**\
Linearised analysis of the characteristic variables at the boundary
[[21]({{ '/documentation/user-guide/references/' | relative_url }}#reference-21)] allows
for a simpler approach to setting the boundary conditions. Expanding all the relevant
quantities about quasi--steady local base values, the wave amplitude variations for a
boundary with normal direction $$n$$ become

$$
{\mathcal U}^{(n)} =
\left[
\begin{array}{c}
\frac{1}{2}\left(\delta p-\rho_{0}a_{0}\delta u_{n}\right)\\[2mm]
\delta \rho - \frac{\delta p}{a_{0}^{2}}\\[2mm]
\delta u_{1} + \left(\delta u_{2}-\delta u_{1}\right)\delta_{1n}\\[2mm]
\delta u_{3} + \left(\delta u_{2}-\delta u_{3}\right)\delta_{3n}\\[2mm]
\frac{1}{2}\left(\delta p+\rho_{0}a_{0}\delta u_{n}\right)\\[2mm]
\delta Y_{1}\\[2mm]
\delta Y_{2}\\
\vdots\\
\delta Y_{N}
\end{array}
\right]
\tag{104}
$$
{: #equation-104}

where $$\rho_{0}$$ and $$a_{0}$$ denote base values of density and sound speed, while
$$\delta \rho$$, $$\delta u_{i}$$, $$\delta p$$ and $$\delta Y_{\alpha}$$ denote
fluctuations relative to their known base values.

A non--reflecting boundary condition may be imposed directly by setting the incoming
characteristic amplitude to zero:

$$
\begin{aligned}
{\mathcal U}_{5}^{(n)} &=  0\hspace{3mm}{\rm (left);} \\
{\mathcal U}_{1}^{(n)} &=  0\hspace{3mm}{\rm (right)}.
\end{aligned}
\tag{105}
$$
{: #equation-105}

A partially--reflecting boundary condition with tracking of a required pressure
$$p_{\infty}$$ may be imposed according to:

$$
\begin{aligned}
{\mathcal U}_{5}^{(n)} &=  p_{0} - p_{\infty}
\hspace{3mm}{\rm (left);} \\
{\mathcal U}_{1}^{(n)} &=  p_{0} - p_{\infty}
\hspace{3mm}{\rm (right)}
\end{aligned}
\tag{106}
$$
{: #equation-106}

while a partially--reflecting boundary condition with tracking of a specified velocity
$$u_{\infty}$$ requires

$$
\begin{aligned}
{\mathcal U}_{5}^{(n)} &=  \left(p_{0} - p_{\infty}\right) +
\rho_{0}a_{0}\left(u_{0} - u_{\infty}\right)
\hspace{3mm}{\rm (left);} \\
{\mathcal U}_{1}^{(n)} &=  \left(p_{0} - p_{\infty}\right) -
\rho_{0}a_{0}\left(u_{0} - u_{\infty}\right)
\hspace{3mm}{\rm (right)}
\end{aligned}
\tag{107}
$$
{: #equation-107}

The outgoing characteristic amplitudes are evaluated from known interior data. Boundary
values of the primitive variables
$$\left\{\rho, u_{n},u_{t_{1}},u_{t_{2}},P,Y_{\alpha}\right\}$$ are then obtained by
manipulation of the modified characteristics. For example,

$$
\begin{aligned}
\delta p &=  {\mathcal U}_{5}^{(n)} + {\mathcal U}_{1}^{(n)} \\
\delta u_{n} &=  \frac{1}{\rho_{0}a_{0}}
\left({\mathcal U}_{5}^{(n)} - {\mathcal U}_{1}^{(n)}\right)
\end{aligned}
\tag{108}
$$
{: #equation-108}

Boundary conditions on the viscous, thermal conduction and diffusive flux terms are set
according to

$$
\tau_{nt_{1}} = \tau_{nt_{2}} = 0; \hspace{4mm}
q_{n} = 0; \hspace{4mm}
\rho V_{\alpha,n}Y_{\alpha} = 0
\tag{109}
$$
{: #equation-109}
### 2.6.2. Inflow Boundary Conditions
{: #inflow-boundary-conditions}

**NSCBC Subsonic Non-reflecting Inflow**\
An acoustically non--reflecting inflow boundary condition may be imposed using the
amplitude variations for the incoming waves at the inflow boundary. Using this approach
it is possible also to set distant values of temperature $$T_{\infty}$$, all three
velocity components $$u_{n,\infty}$$, $$u_{t_{1},\infty}$$, $$u_{t_{2},\infty}$$ and all
species mass fractions $$Y_{\alpha,\infty}$$. If required, any or all of these variables
may be specified as functions of time. This type of boundary condition is similar in
principle to the NSCBC subsonic non--reflecting outflow boundary condition, and in
practice some level of acoustic reflection must be accepted in order to allow the
distant values to be tracked. The wave amplitude variations at the boundary are set
according to:

$$
\begin{aligned}
{\mathcal L}_{1}^{(n)} &=  
\frac{\eta_{1}}{L}\rho a^{2}(1-M_{b}^{2})(u_{n}-u_{n,\infty}) +
(1-\beta_{t}){\mathcal T}_{1}^{(n)} + \beta_{t}{\mathcal T}_{1,\infty}^{(n)}
\hspace{3mm}{\rm (right);} \\
{\mathcal L}_{2}^{(n)} &= 
\frac{\eta_{2}}{L}\rho aR_{m}\left(T - T_{\infty}\right) +
(1-\beta_{t}){\mathcal T}_{2}^{(n)} + \beta_{t}{\mathcal T}_{2,\infty}^{(n)} \\
{\mathcal L}_{3}^{(n)} &= 
\frac{\eta_{3}}{L}a\left(u_{t_{1}} - u_{t_{1},\infty}\right) +
(1-\beta_{t}){\mathcal T}_{3}^{(n)} + \beta_{t}{\mathcal T}_{3,\infty}^{(n)} \\
{\mathcal L}_{4}^{(n)} &= 
\frac{\eta_{4}}{L}a\left(u_{t_{2}} - u_{t_{2},\infty}\right) +
(1-\beta_{t}){\mathcal T}_{4}^{(n)} + \beta_{t}{\mathcal T}_{4,\infty}^{(n)} \\
{\mathcal L}_{5}^{(n)} &=  
\frac{\eta_{5}}{L}\rho a^{2}(1-M_{b}^{2})(u_{n}-u_{n,\infty}) +
(1-\beta_{t}){\mathcal T}_{5}^{(n)} + \beta_{t}{\mathcal T}_{5,\infty}^{(n)}
\hspace{3mm}{\rm (left);} \\
{\mathcal L}_{5+\alpha}^{(n)} &= 
\frac{\eta_{Y}}{L}a\left(Y_{\alpha} - Y_{\alpha,\infty}\right)
(1-\beta_{t}){\mathcal T}_{5+\alpha}^{(n)} +
\beta_{t}{\mathcal T}_{5+\alpha,\infty}^{(n)}
\end{aligned}
\tag{110}
$$
{: #equation-110}

where the transverse terms have been included. On a left boundary the value of
$${\mathcal L}_{1}^{(n)}$$ is computed from interior data, while the same is true for
$${\mathcal L}_{5}^{(n)}$$ on a right boundary. The constants $$\eta_{1}$$ to
$$\eta_{Y}$$ may be tuned to control the desired level of acoustic reflection. Suggested
values are $$\eta_{1} = -1.28$$, $$\eta_{2} = -1.28$$, $$\eta_{3} = 1.28$$,
$$\eta_{4} = 1.28$$, $$\eta_{5} = 1.28$$, $$\eta_{Y} = 1.28$$. In common with the NSCBC
non--reflecting outflow boundary condition, the value of the constant $$\beta_{t}$$ may
be taken proportional to the boundary Mach number $$M_{b}$$.

**Subsonic Reflecting Inflow With Specified Temperature**\
This condition is set by imposing the values of temperature $$T$$, all three velocity
components $$u_{n}$$, $$u_{t_{1}}$$, $$u_{t_{2}}$$ and all species mass fractions
$$Y_{\alpha}$$ at the boundary. If required, any or all of these variables may be
specified as functions of time.

**Subsonic Reflecting Inflow With Specified Density**\
This condition is set by imposing the values of density $$\rho$$, all three velocity
components $$u_{n}$$, $$u_{t_{1}}$$, $$u_{t_{2}}$$ and all species mass fractions
$$Y_{\alpha}$$ at the boundary. If required, any or all of these of these variables may
be specified as functions of time.

**Turbulent Inflow**\
A turbulent flow condition may be set at the inlet using a method based on random
forcing in Fourier space
[[22]({{ '/documentation/user-guide/references/' | relative_url }}#reference-22)]. The
fluctuating velocity components $$u_{i}$$ on the inlet plane are given by the set of
discrete inverse Fourier transforms

$$
u_{i}(x_{t_{1}},x_{t_{2}},t) = \frac{1}{N}
\sum_{k_{3} = -k_{3,m}}^{k_{3,m}}
\sum_{k_{2} = -k_{2,m}}^{k_{2,m}}
\sum_{k_{1} = -k_{1,m}}^{k_{1,m}}
\hat{u}_{i}(k_{1},k_{2},k_{3},t) 
e^{-2\pi k_{2}x_{t_{1}}/L_{t_{1}}}
e^{-2\pi k_{3}x_{t_{2}}/L_{t_{2}}}
\tag{111}
$$
{: #equation-111}

where $$\hat{u}_{i}$$ are the (complex) velocity components in Fourier space, $$t$$ is
the time, $$x_{t_{1}}$$ and $$x_{t_{2}}$$ are the physical--space coordinates within the
inlet plane, $$L_{t_{1}}$$ and $$L_{t_{2}}$$ are the physical sizes of the domain in the
inlet plane, $$k_{1}$$ is the Fourier--space wavenumber in the direction normal to the
inlet plane while $$k_{2}$$ and $$k_{3}$$ are the wavenumbers within the inlet plane.
The normalising factor $$N$$ is chosen to ensure energy conservation between the Fourier
space and physical space velocity fields. The inlet turbulence is generated by
stochastic forcing over a limited band of Fourier modes defined by
$$k_{\rm min}^{2} \le k_{1}^{2} + k_{2}^{2} + k_{3}^{2} \le k_{\rm max}^{2}$$, where
$$k_{\rm min}$$ and $$k_{\rm max}$$ are the (positive) lower and upper limits of the
forcing band. Within this band, the Fourier--space velocity components are given by
$$\hat{u}_{i} = \hat{b}_{i}$$, where $$\hat{b}_{i}$$ denotes a set of time--correlated
complex stochastic processes with the properties

$$
\begin{aligned}
\langle \hat{b}_{i}(k_{1},k_{2},k_{3},t) \rangle &=  0 \\
\langle \hat{b}_{i}(k_{1},k_{2},k_{3},t)
        \hat{b}_{j}^{*}(k_{1},k_{2},k_{3},t+\tau) \rangle
&= 
2\sigma^{2}\delta_{ij}\exp{\left(-\tau/T_{L}\right)}
\end{aligned}
\tag{112}
$$
{: #equation-112}

where $$T_{L}$$ is the correlation time. This is achieved by setting

$$
\begin{aligned}
\hat{b}_{i}^{\rm (Re)}(t+\tau) &= 
\hat{b}_{i}^{\rm (Re)}(t)\left(1-\tau/T_{L}\right)
+ U_{i}^{\rm (Re)}\sigma\sqrt{2\tau/T_{L}} \\
\hat{b}_{i}^{\rm (Im)}(t+\tau) &= 
\hat{b}_{i}^{\rm (Im)}(t)\left(1-\tau/T_{L}\right)
+ U_{i}^{\rm (Im)}\sigma\sqrt{2\tau/T_{L}}
\end{aligned}
\tag{113}
$$
{: #equation-113}

where $$U_{i}^{\rm (Re)}$$ and $$U_{i}^{\rm (Im)}$$ are independent Uhlenbeck--Ornstein
random processes with zero mean and variance equal to $$\sigma^{2}$$. These may be
produced conveniently using uncorrelated random numbers with a Gaussian distribution.
The parameter $$\sigma$$ may be used to control the required turbulence fluctuation
amplitude.

Since the range of Fourier modes is limited, the discrete transform
([111]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-111))
may be evaluated directly at low computational cost. The cost may be reduced further by
exploiting symmetries in Fourier space, for example

$$
\hat{u}_{i}^{\rm (Re)}(-k_{1},-k_{2},-k_{3},t) =
\hat{u}_{i}^{\rm (Re)}(k_{1},k_{2},k_{3},t);
\hspace{10mm}
\hat{u}_{i}^{\rm (Im)}(-k_{1},-k_{2},-k_{3},t) =
-\hat{u}_{i}^{\rm (Im)}(k_{1},k_{2},k_{3},t)
\tag{114}
$$
{: #equation-114}

which are necessary to ensure real--valued velocity components in physical space. A
divergence--free velocity field in physical space is obtained by applying the projection
operator

$$
\hat{u}_{i}' = \hat{u}_{i} - k_{i}\frac{k_{m}\hat{u}_{m}}{k_{j}k_{j}}
\tag{115}
$$
{: #equation-115}

thus enforcing the condition $$k_{i}\hat{u}_{i}'=0$$.

### 2.6.3. Wall Boundary Conditions
{: #wall-boundary-conditions}

A wall boundary is treated by first setting an impermeability condition, i.e.
$$u_{n} = 0$$ and $$\rho V_{\alpha,n}Y_{\alpha} = 0$$ for $$\alpha=1, N$$. A no--slip
condition is imposed by also setting the tangential velocity components
$$u_{t_{1}} = u_{t_{2}} = 0$$.

**Isothermal Wall**\
For an isothermal wall an additional condition is imposed on the temperature:

$$
T = T_{\rm wall}
\tag{116}
$$
{: #equation-116}

where $$T_{\rm wall}$$ is a prescribed constant value of the temperature at the wall.

**Adiabatic Wall**\
For an adabatic wall the temperature is not prescribed and instead the wall--normal
component of the heat flux vector is set to zero:

$$
q_{n} = 0.
\tag{117}
$$
{: #equation-117}

**Adiabatic Slip Wall**\
For an adabatic wall the wall--normal component of the heat flux vector is set to zero:

$$
q_{n} = 0.
\tag{118}
$$
{: #equation-118}

In this case a no--slip condition is not set.

## 2.7. Initial Conditions
{: #initial-conditions}

Initial conditions are required for all of the conserved variables. Constant and
spatially--uniform values are specified by default at start--up. This may not be
sufficient and more realistic initial velocity and scalar fields may be provided using
subroutines within the code.

### 2.7.1. Turbulent Initial Conditions
{: #turbulent-initial-conditions}

Initial conditions for turbulence are specified by applying diffusion to a field of
initially uncorrelated uniformly--distributed random numbers
[[23]({{ '/documentation/user-guide/references/' | relative_url }}#reference-23)]. A set
of three random numbers, each with zero mean and unit variance, is generated at each
spatial point to represent the initial values of the three fluctuating velocity
components $$u_{i0}'$$. Spatial correlation of this random field is then achieved by
applying an artificial process of diffusion to each velocity component, by solving the
diffusion equation

$$
\frac{\partial u_{i}'}{\partial t} =
\Gamma\frac{\partial^{2} u_{i}'}{\partial x_{k} \partial x_{k}}
\tag{119}
$$
{: #equation-119}

where $$\Gamma$$ is a suitably--chosen diffusion coefficient. The diffusion process can
be shown to be equivalent to introducing a convolution between the initial random field
$$u_{i0}'$$ and a Gaussian filter given by

$$
g(x,t) = \frac{1}{\sqrt{4\pi\Gamma t}}
\exp{\left(-\frac{x^{2}}{4\Gamma t}\right)}
\tag{120}
$$
{: #equation-120}

This results in a normalised velocity autocorrelation function of the form

$$
R(r,t) = \exp{\left(-\frac{r^{2}}{8\Gamma t}\right)}
\tag{121}
$$
{: #equation-121}

with an autocorrelation length scale given by $$L_{t} = \sqrt{2\pi\Gamma t}$$. Hence the
required value of the autocorrelation length scale can be obtained simply by solving the
diffusion equation for the corresponding amount of time, starting from the uncorrelated
random initial condition. The same diffusion process is applied to all three velocity
components. At the end of the process, the resulting correlated fields may be scaled to
match the required turbulence intensity, and added to the the required mean velocity. It
should be noted that the initial turbulent velocity field generated in this manner does
not satisfy the incompressible continuity constraint.

### 2.7.2. Thermochemical Initial Conditions
{: #thermochemical-initial-conditions}

As well as the velocity field it is necessary also to specify the scalar field. This
requires two thermodynamic variables (e.g., $$p$$ and $$T$$), together with a set of
composition variables (e.g., $$Y_{\alpha}$$), to be specified at every point in the
domain.

A common example of an initial thermochemical field is a laminar premixed flame
solution. A straightforward approach to the initialisation of a one--dimensional laminar
premixed flame is to use an error--function profile for an arbitrary reaction progress
variable $$c$$:

$$
c(x;t=0)=\frac{1}{2}\left[1+{\rm erf}\left(\frac{x-x_{0}}{\delta}\right)\right]
\tag{122}
$$
{: #equation-122}

where $$x$$ is the coordinate normal to the flame, $$x_{0}$$ is the location of the
centre of the profile and $$\delta$$ is the thickness. The mass fractions of the major
species may be computed directly from the progress variable using:

$$
Y_{\alpha}(x;t=0)= Y_{\alpha,R}+c(x)\left(Y_{\alpha,P}-Y_{\alpha,R}\right)
\tag{123}
$$
{: #equation-123}

where the subscripts R and P denote the limiting values in the reactants and products
respectively. The initial temperature may be specified using the same approach, and the
initial density follows under the assumption of constant thermochemical pressure. The
initial velocity may be computed by assuming constant mass flux through the flame. If
required, initial profiles of minor species may be specified using a Gaussian function.
The procedure as outlined is often sufficient to allow a laminar flame solution to
develop fairly rapidly, even when employing a detailed chemical reaction mechanism. The
resulting one--dimensional solution may be used subsequently to initialise a two-- or
three--dimensional turbulent flame simulation.


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/introduction/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/spatial-discretisation/' | relative_url }})
