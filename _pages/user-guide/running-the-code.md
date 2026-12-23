---
title: "Running the Code \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/running-the-code/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/stencil-generation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/pre-processors/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 7. Running the Code
{: #running-the-code}

* Contents
{:toc}

Setting up a DNS run using `HAMISH` requires several steps. First the size of the
computational domain and the size parameters for the thermochemical problem must be set
by editing the header file. Then the control parameters for the run must be set using
the control data file, and the relevant chemical data must be provided using the
chemical data file.

## 7.1. Size Parameters
{: #size-parameters}

The global data for `HAMISH` is contained in the header file `com_hamish.F90`. This file
must be edited in order to set the maximum size of the local computational domain, the
maximum number of chemical species and reaction steps, and the maximum number of
processors.\
The section `SIZES TO SET` is the first major section of the file `com_hamish.F90` and
an example is shown below:

    ! SIZES TO SET-----------------------------------------------------------------

    ! MAX SIZE OF LOCAL ARRAYS
    ! SAME AS MAX NUMBER OF CELLS: INTERIOR PLUS HALO
    INTEGER :: nsizmx
    PARAMETER(nsizmx = 256000)

    ! MAX NO OF SPECIES
    INTEGER :: nspcmx
    PARAMETER(nspcmx = 16)

    ! MAX NO OF REACTION STEPS
    INTEGER :: nstpmx
    PARAMETER(nstpmx = 35)

    ! MAX NUMBER OF PROCESSORS
    INTEGER :: npromx
    PARAMETER(npromx = 12288)

    ! SIZES TO SET-----------------------------------------------------------------

The parameter `nsizmx` must be set to define the maximum number of cells per processor,
including interior cells and halo cells. This implies that the global maximum number of
cells is given by `nsizmx`$$\times$$`npromx` (see below). Since thes mesh is adaptive,
the actual number of cells in the mesh at any time is likely to be considerably less
than the maximum specified here.

The parameter `nspcmx` must be set of define the maximum number of species in the
reacting mixture.

The parameter `nstpmx` must be set to specify the maximum number of steps in the
reaction mechanism. The minimum value 1, and it is expected that both `NSPCMX` and
`NSTPMX` will be set equal to the corresponding values in the chemical data file (see
below). This is checked automatically during startup. A legitimate exception occurs for
non-reacting flow, when `NSTPMX=1` and the number of reaction steps is actually equal to
zero.

The parameter `npromx` must be set to define the maximum number of processors that can
be used for the run. The actual number of processors in use is specified in the command
line when the code is started.\
The section `INTERNAL SIZES` of the file `com_hamish.F90` contains further maximum sizes
These are intended to be fixed values, but some may have to be changed to suit the
requirements of specific problems.


    ! INTERNAL SIZES---------------------------------------------------------------

    ! MAX SIZE OF STENCILS
    ! MAX AVERAGE STENCIL SIZE
    INTEGER :: navsmx
    PARAMETER(navsmx = 50)
    ! MAX STENCIL SIZE IN THE SOLVER
    INTEGER :: ncstmx
    PARAMETER(ncstmx = 200)
    ! MAX STENCIL SIZE DURING CONSTRUCTION
    INTEGER :: ntstmx
    PARAMETER(ntstmx = 500)

    ! MAX NUMBER OF COEFFICIENTS FOR POLYNOMIAL RECONSTRUCTION
    INTEGER :: npcfmx
    PARAMETER(npcfmx = 19)

    ! MAX NUMBER OF STORED INVERSE MATRICES
    INTEGER :: ninvmx,nstrmx,nampmx
    PARAMETER(ninvmx = 317, nstrmx = 16256, nampmx = 308865)

    ! MAX NUMBER OF STORED DYNAMIC STENCILS
    INTEGER :: ndynmx
    PARAMETER(ndynmx = 1)

    ! MAX NUMBER OF LEVELS IN OCTREE
    INTEGER :: nlevmx
    PARAMETER(nlevmx = 18)

    ! MAX SIZE OF CELL INDEX CODES
    INTEGER :: niocmx
    PARAMETER(niocmx = 20)

    ! MAX NUMBER OF DIMENSIONS, OCTANTS, VELOCITY COMPONENTS, FACES
    INTEGER :: ndimax,nocsmx,ncmpmx,nfacmx
    PARAMETER(ndimax = 3, nocsmx = 8, ncmpmx = 3, nfacmx = 6)

    ! MAX NO OF GAUSS POINTS
    INTEGER :: ng3dmx,ng2dmx,ngpfmx
    PARAMETER(ng3dmx = 8, ng2dmx = 4, ngpfmx = 16)

    ! INTERNAL SIZES---------------------------------------------------------------

The parameter `navsmx` specifies the maximum average size of each stencil, while
`ncstmx` specifies the maximum size of any one stencil. A larger size `ntstmx` is
specified on a temporary basis during stencil construction.

The number of coefficients in the reconstruction polynomial is specified by `npcfmx`.
The default value is for fourth order reconstruction.

The parameter `ninvmx` specifies the maximum number of pre--stored Moore--Penrose
pseudo--inverses. The corresponding maximum total size of the stored stencil information
is `nstrmx`, while the maximum total size of the stored inverses is `nampmx`.

The parameter `ndynmx` specifies the number of stencils to store dynamically. A value of
1 serves to turn off this option, which is not currently implemented.

The parameter `nlevmx` specifies the maximum number of levels in the octree.

The size of the cell index (Morton) codes is specified by `niocmx` in terms of the
number of octants that can be stored.

The parameters `ndimax`, `nocsmx`, `ncmpmx` and `nfacmx` specify the maximum number of
physical dimensions, the number of octants in a cubic cell, the maximum number of
velocity components and the number of faces on a cubic cell.

The number of points required for Gaussian quadrature is specified by `ng3dmx` for
volume integration, `ng2dmx` for area (cell face) integration, and `ngpfmx` for area
integration on a subdivided cell face. These values are consistent with fourth order
reconstruction.\
The section `CHEMIC` of the file `com_hamish.F90` contains the thermochemical data and
is shown below:

    ! CHEMIC-----------------------------------------------------------------------
    ! PARAMETERS
    ! ==========
    ! THERMODYNAMIC DATA
    ! MAX NO OF TEMPERATURE INTERVALS, THERMO POLYNOMIAL COEFFICIENTS
    INTEGER :: ntinmx,ncofmx
    PARAMETER(ntinmx = 2, ncofmx = 11)
    ! MAX NO OF TEMPERATURE COEFFICIENTS, DITTO MINUS ONE
    INTEGER :: nctmax,nctmm1
    PARAMETER(nctmax = 9, nctmm1 = nctmax-1)

    ! CHEMICAL RATE DATA
    ! MAX NO OF THIRD BODIES
    INTEGER :: nbdymx
    PARAMETER(nbdymx = 10)
    ! MAX SIZE OF STEP SPECIES-LIST, STEP REACTANT-LIST
    INTEGER :: nssmax,nrsmax
    PARAMETER(nssmax = 10, nrsmax = 10)
    ! MAX NO OF LINDEMANN STEPS
    INTEGER :: nllmax
    PARAMETER(nllmax = 10)

    ! TRANSPORT COEFFICIENTS
    DOUBLE PRECISION :: alamdc,rlamda,tlamda
    PARAMETER(alamdc = 2.58D-5, rlamda = 7.0D-1, tlamda = 2.98D2)
    DOUBLE PRECISION :: prantl
    PARAMETER(prantl = 7.0D-1)

    ! UNIVERSAL GAS CONSTANT
    DOUBLE PRECISION :: rguniv
    PARAMETER(rguniv = 8.3142D3)
          .
          .
          .

The parameters `ntinmx`, `ncofmx` and `nctmax` specify the maximum sizes required to
store the thermodynamic data for each species expressed in polynomial form
([17]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-17)).
The parameter `ntinmx` sets the maximum number of temperature intervals required for any
species while `ncofmx` sets the maximum number of coefficients required in each
interval. The parameter `nctmax` sets the maximum number of coefficients required in the
polynomial for temperature
([30]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-30)).

Size parameters for the chemical rate data must also be set. The parameter `nbdymx` must
be set greater than or equal to the maximum number of distinct third bodies. The
parameter `nssmax` must be set greater than or equal to the maximum number of species
involved in any single reaction step. Similarly, the parameter `nrsmax` must be set
greater than or equal to the maximum number of reactant species involved in any single
reaction step. The parameter `nllmax` must be set greater than or equal to the maximum
number of reaction steps requiring Lindemann rate data. Note that these parameters are
used only to set array sizes, and actual values for these quantities are set in the
chemical data file.

The values of the parameters used to evaluate the transport coefficients are set
according to
([31]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-31)),
with `alamda` and `rlamda` representing the multiplicative coefficient and temperature
exponent respectively while `tlamda` is the reference temperature. The mixture Prandtl
number in
([32]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-32))
is set using the parameter `prantl`.

Finally the value of the universal gas constant is set (in J/kmol K) using the parameter
`rguniv`.

When the editing of `com_hamish.F90` is complete, all Fortran source files for `HAMISH`
must be recompiled in order to incorporate the changes into the code.

## 7.2. Control Data
{: #control-data}

The control data file `cont.dat` must be edited to set up the control parameters for the
run. The file format is as shown:

    *************************************************
    **                                             **
    **       HAMISH: Run control data file         **
    **                                             **
    *************************************************

    Global domain size (x,y,z) in metres
     1.0D-2    0.0D0    0.0D0

    Global cells (nx) initial, base/max level, AMR (0/1=fix/adapt), R/TENO (0/1=R/T)
       2048     5    18     0     0

    Time step; start step, no of steps, step switch (0/1=fix/adapt)
     1.0D-12    1   100000   1

    Steps between dumps, reports, stats, results, t-hist; dump flag, results flag
     100000    1000   100000    100000    100000    1    1

    Cold start switch (0=cold start, 1=restart), dump i/p flag (0/1=un/formatted)
     1    1

    Initial turbulence generator
    switch (0=off, 1=new, 2=inlet); random seed; turbulence parameters Rij, L
     0      -1      1.0D0  1.0D0  1.0D0  0.0D0  0.0D0  0.0D0  5.0D-4

    Initial mesh adaption switch, flame generator switch (0=off, 1=on) 
     0      0

    Default initial conditions
    pressure, temperature, velocity components u,v,w, level set
     1.0D5   3.0D2   3.9D-1  0.0D0  0.0D0  0.0D0
    species mass fractions
     16
     1    5.5045872D-2
     2    2.20183486D-1
     3    0.0D0
     .
     .
     .
     15   0.0D0
     16   7.24770642D-1

    Global outer boundary condition types
    one per line: x-left; x-right; y-left; y-right; z-left; z-right
    (1=periodic; 1a=inlet; 2b=outlet; 3c=wall; a,b,c denotes BC subtype)
    (four integer and four real parameters allowed for each)
    13    1    0    0    0    0     3.9D-1   0.0D0    0.0D0    0.0D0    0.0D0
    24    0    0    0    0    0     1.0D5    2.87D-1  1.0D-3   0.0D0    0.0D0
    1     0    0    0    0    0     0.0D0    0.0D0    0.0D0    0.0D0    0.0D0
    1     0    0    0    0    0     0.0D0    0.0D0    0.0D0    0.0D0    0.0D0
    1     0    0    0    0    0     0.0D0    0.0D0    0.0D0    0.0D0    0.0D0
    1     0    0    0    0    0     0.0D0    0.0D0    0.0D0    0.0D0    0.0D0

    Mesh ref/deref criteria, min/max ref levels, interval, interval min/max consts
     1.0D-1   2.5D-2         5    18              10       1.0D-5   1.0D-4

    Mesh refinement scaling factors
    density, temperature, velocity components u,v,w, level set
     1.0D-1   1.0D-1   1.0D-1  1.0D-1  1.0D-1  1.0D-1
    species mass fractions
     1    5.0D-1
     2    5.0D-1
     3    5.0D-1
     .
     .
     .
     15   5.0D-1
     16   5.0D-1

    Molecular transport control data
    switches: mix.av; Soret, Dufour; TDR max.mol.mass
    0     1    1    5.0D0

    Radiation control data
    switch, reference temperature
    1     3.0D2

    End of file

The first five lines are treated as a header and are read but ignored by the `HAMISH`
code. The various data items are then listed in groups, and the format of the control
file is fixed to the extent that the number of lines in each group and the number of
data items per line must be preserved.\
The global size of the domain in the $$x$$, $$y$$ and $$z$$ directions must be specified
in metres. If the value specified in the $$z$$--direction is zero, then the domain is
taken to be two--dimensional in $$x$$ and $$y$$. If the value specified in the
$$y$$--direction is also zero, then the domain is taken to be one--dimensional in $$x$$
only.\
The number of cells required for the initial mesh is specified for the $$x$$--direction
only. The specified global domain size in the $$x$$--direction is divided by the
specified number of cells to yield a value for the mesh spacing $$h$$. This spacing is
used to deduce the number of cells required in each of the other two directions. This
information is used to construct the initial mesh and the corresponding octree, which
are both distributed automatically across the available processors. The root of the
octree is taken as level 0. This corresponds to the Big Cube which is just large enough
to encompass the whole computational domain. The base mesh level specifies the coarsest
mesh to be used initially for the present problem, i.e. no derefinement will take place
at this level. The maximum level specifies the finest mesh, at which no further
refinement will take place. A switch is provided to turn the spatial adaption off
(switch =`0`) for a fixed mesh, or on (switch =`1`) for adaptive mesh. A switch is also
provided to select the spatial dircretisation method as either RENO (switch = `0`) or
TENO (switch = `1`).\
The initial time step must be set (in seconds), together with the index of the first
time step and the required number of time steps for the run. A switch must be set to
control whether a fixed time step (switch=`0`) or adaptive time-stepping (switch=`1`) is
required. The number of time steps between dumps must be set. A restart file is written
for each processor at the start of a run, and a further restart file is dumped for each
processor after the specified number of time steps throughout the remainder of the run.
In order to help guard against loss of data, two restart files are kept for each
processor and the older file of the two is overwritten at each dump. The restart file
names conform to the pattern `dmpiXXXXXXY.dat` where `XXXXXX` is the rank index of the
corresponding processor (starting from `000000`) and `Y` is the restart file index which
is either `0` or `1`. The latest dump may be contained in either restart file and
alternates between the two throughout the run. The number of time steps between updates
to the report file, the statistics file, the results files and the time step history
file must also be set. A single report file, a single statistics file and a single time
step history file are each created at the start of the run by the lowest-ranked
processor. A results file is created for every processor. The report file has the fixed
name `rept.res`, the statistics file has the fixed name `stat.res` and the time step
history file has the fixed name `time.res`. The results file names have the format
`resoXXXXXXYYYY.res` where `XXXXXX` is the processor rank index and `YYYY` is a sequence
number starting from `0000` that is updated each time a set of results file is written.
In all cases, the file is updated after the specified number of time steps. Switches
must be set to specify the format of the dump files and the results files. In each case
the switch must be set to `0` to specify unformatted files and to `1` to specify
formatted files.\
Note that an option exists to use `HDF5` for file handling in parallel. When `HDF5` is
in operation, a single restart file is written for all processors at the start of a run
and a further restart file is written after the specified number of time steps
throughout the run. Two restart files are kept and the older file is overwritten in the
manner described above. The file name has the form `dmpiY.h5` where `Y` is either `0` or
`1`. Similarly, a single results file is created for all processors after the specified
number of time steps. The file name has the form `resoYYYY.h5` where `YYYY` is the
sequence number as described above. The format switch is ignored for dump files and
results files.\
Initial conditions for the run must be set. The cold start switch must be set to `0` for
a cold start, in which the run is initialised from scratch using specified initial data.
Alternatively, the cold start switch must be set to `1` for a restart, using data from a
previous dump. A restart file must exist for each processor, and the restart file names
must conform to the pattern `dmpiXXXXXXY.dat` where `XXXXXX` is the rank index of the
corresponding processor and `Y` is the restart file index. It is expected that `Y` will
be set to `0` for a restart. is updated after the specified number of time steps. A
switch must be set to specify the format of the dump file on a restart, with `0` to
specify an unformatted dump file and `1` to specify a formatted dump file.\
The initial turbulence generator switch must be set to `1` if an initial turbulent field
is to be generated, or set to `0` if not. If the switch is set to `1` then the random
seed must also be set in order to initialise the random number generator. If the
(integer) value of the random seed is set to be non--negative, the value set is added to
the rank of each processor in order to produce a different random seed for each
processor. This ensures that there is no repetition of the same random sequence on each
processor. Conversely, if the value of the random seed is set to be a negative integer,
the value is used globally in order to ensure that the same global initial turbulent
field is generated for a given global grid size irrespective of the number of processors
in use. Seven parameters must be set in order to control the properties of the initial
turbulence. These are the six independent components of the Reynolds stress tensor
together with the required turbulence length scale. Note that only isotropic turbulence
may be generated at present.\
The initial mesh adaption switch must be set to `1` if the mesh is to be adapted
statically before the start of the run, or set to `0` if not. If initial mesh adaption
is required, the criteria for adaption must be specified using the subroutine `REFDIN`.\
The initial flame generator switch must be set to `1` if an initial scalar field is to
be specified, or set to `0` if not. This switch controls whether or not the subroutine
`FLAMIN` is called within `HAMISH`. This subroutine is designed to allow for the
specification of an initial scalar field of arbitrary complexity.\
Default initial conditions must be set for each variable. Pressure, temperature and the
three velocity components must be set using SI units, and there is an option also to
specify a general dimensionless level--set variable. The total number of species must be
set and must correspond to the number of species specified in `com_hamish.F90`. This is
checked by `HAMISH` during startup. For each species an index number and a value for its
initial mass fraction must be set. Each index number must correspond to the species
number specified in the chemical data file `chem.dat` as described below. The total of
all mass fractions must be equal to unity, and this is checked by `HAMISH` during
startup.\
Boundary condition types must be specified for the global domain. This is done using an
indexing system, and up to five integer and five real parameters may be set for each
boundary condition subtype.\
Periodic boundary conditions are specified using an index value of `1`. Both of the
corresponding periodic faces of the domain must have this index value and this is
checked during startup. All parameter values are set to zero.\
Inlet boundaries are specified using an index value of the form `1a`, where `a` denotes
the inlet boundary condition subtype:\
`11` NSCBC subsonic non-relecting inflow\
The first real parameter must be set to the value of the required inlet velocity
component normal to the boundary. By default the inlet temperature is set to the same
value as specified for the default initial temperature. A different value for the inlet
temperature may be specified using the fifth real parameter. For this boundary condition
type, a second line of data is required. The second line contains five real parameter
values. The first parameter value specifies the constant $$\eta_{5}$$ for a left
boundary or $$\eta_{1}$$ for a right boundary. The next three parameter values specify
the constants $$\eta_{2}$$, $$\eta_{3} (= \eta_{4})$$ and $$\eta_{Y}$$. The fifth
parameter value specifies the representative inlet boundary Mach number. An example of
the data format for this boundary condition is given below:

    11    1    0    0    0    0     3.9D-1   0.0D0    0.0D0    0.0D0    0.0D0
                                    1.28D0  -1.28D0   1.28D0   1.28D0   1.0D-3

`12` Subsonic reflecting inflow with specified temperature\
By default the inlet temperature is set to the same value as specified for the default
initial temperature. A different value for the inlet temperature may be specified using
the fifth real parameter.\
`13` Subsonic reflecting inflow with specified density\
By default the inlet density is set to the same value as the initial density as computed
from the values specified for the default initial pressure, temperature and species mass
fractions. A different value for the inlet density may be specified using the fifth real
parameter.\
By default, for all inlet boundary condition types, the inlet species mass fractions are
set to the same values as specified for the default initial species mass fractions. A
different value for any number of the inlet species mass fractions may be specified by
setting the fifth integer parameter to the required number of new inlet species mass
fraction values. An extra line of data must be provided for each new value, containing
one integer parameter and one real parameter. The integer parameter must be set to the
species index and the real parameter must be set to the value of the required species
mass fraction. An example of this data format is given below:

    11    1    0    0   0   3    3.9D-1   0.0D0    0.0D0    0.0D0    3.0D2
                                 1.28D0  -1.28D0   1.28D0   1.28D0   1.0D-3
                            1    4.9815498D-2
                            2    2.21402214D-1
                           16    7.28782288D-1

For all of the inlet boundary condition types, the value of the first integer parameter
determines the nature of the inlet velocity field. A value of `1` specifies a laminar
inflow with constant velocity, whereupon the first real parameter is taken to specify
the inflow velocity component normal to the boundary. By default the two transverse
velocity components are set to the same values as specified for the default initial
conditions. A different value for each transverse velocity component may be specified
using second and third real parameters. A first integer parameter value of `2` specifies
a laminar inflow with normal velocity varying sinusoidally in time. In this case the
first real parameter specifies the constant mean velocity while the remaining three real
parameters specify the amplitude, period and phase of the oscillation.\
For all of the inlet boundary condition types, it is possible to specify a turbulent
inflow using the inlet forcing method described in sec.2.5.2. The first integer
parameter must be set to a value of `3`. The second and third integer parameters specify
the minimum and maximum of the range of wavenumbers to be forced, while the fourth
integer parameter specifies the random seed for the Gaussian random number generator.
The first three real parameters specify the constant mean velocity, the standard
deviation of the Gaussian random number distribution and the correlation time for the
random process. The standard deviation parameter may be used to control the amplitude of
the turbulent velocity fluctuations. Note that for inlet boundary condition subtype `11`
the turbulence fluctuation amplitude should be set with caution to prevent the inlet
velocity from falling below zero in the direction normal to the inlet boundary. Other
inlet boundary condition subtypes are not subject to this restriction. The turbulent
inflow boundary condition requires some data to be saved for use during a subsequent
warm start. If the turbulent inflow condition is active, a single extra dump file is
produced alongside the standard dump files. This file is named `bcio000000.dat`, and is
either formatted or unformatted in accordance with the setting of the format switch for
the standard dump files.\
Outflow boundaries are specified using an index of the form `2b`, where `b` denotes the
outflow boundary condition subtype.\
`21` Subsonic non-reflecting outflow\
This condition requires three real parameters to be set. In order, these specify the
pressure at infinity, the relaxation parameter and the square of the representative
boundary Mach number.\
`22` Subsonic reflecting outflow\
This condition requires one real parameter to be set, to specify the constant pressure
at the outlet.\
`23` Subsonic reflecting outflow with velocity tracking\
This condition requires three real parameters to be set. In order, these specify the
pressure at infinity, the relaxation parameter and the representative boundary Mach
number.\
`24` Subsonic reflecting outflow using the NSCBC gradient formulation\
A basic form of this boundary condition can be selected by setting the first integer
parameter to `0`, and by also setting the first three real parameters. In order, these
specify the distant pressure $$p_{\infty}$$, the relaxation parameter $$\sigma$$ and the
square of the representative boundary Mach number $$M_{b}^{2}$$. Alternatively, a more
comprehensive form of this boundary condition can be selected by setting the first
integer parameter to `1`. In this case all five real parameters must be set to specify
the values of the distant pressure $$p_{\infty}$$, the combined parameter
$$\sigma(1-M_{b}^{2})$$, and the three factors $$(1-\beta_{t})$$, $$(1-\beta_{d})$$ and
$$(1-\beta_{s})$$ which control the required amplitude of the transverse, molecular
transport and source terms respectively. Examples of both forms are given below:

    24    0    0    0   0   0    1.0D5    2.87D-1   1.0D-3    0.0D0    0.0D0
    24    1    0    0   0   0    1.0D5    2.867D-1  9.0D-1    1.0D0    1.0D0

Wall boundaries are also specified using an index of the form `2b`, where `b` denotes
the wall boundary condition subtype. The list of boundary condition types as implemented
in the code is given below:\
`25` Adiabatic no-slip wall\
This condition requires no additional parameters to be set.\
`26` Isothermal no-slip wall\
This condition requires a single real parameter to be set in order to specify the wall
temperature.\
`27` Adiabatic slip wall\
This condition requires no additional parameters to be set.\
A set of mesh refinement criteria must be set to control the spatial adaption. The first
real number is the maximum value of the normalised local spatial error at which
refinement will take place, while the second real number is the minimum value of the
same quantity at which derefinement will take place. The next two integers specify the
minimum and maximum refinement levels. Note that these two values override the initial
values set above. The next integer is the interval in time steps between
refinement/derefinement steps. If this value is zero or negative then the interval
between refinement/derefinement steps is set automatically using a global measure of the
normalised spatial error. In thiss case, the magnitude of the integer is taken as the
default number of time steps between refinement/derefinement steps, while the last two
real numbers are constants controlling the minimum threshold for derefinement and the
maximum threshold for refinement.\
The next block of data provides scaling factors for the estimation of the normalised
local spatial error for the refinement/derefinement procedure. A scaling factor can be
set for each variable named. At present the scaling factors are not used.\
The treatment of molecular transport must be specified. There are three integer
switches. The molecular transport control switch must be set to `0` to select constant
Lewis number transport, or set to `1` to select mixture--averaged transport. If constant
Lewis number transport is selected then the rest of the molecular transport control data
is ignored, the species Lewis numbers are taken from the chemical data file and there is
no need to provide a molecular diffusion data file. If mixture--averaged transport is
selected then the remaining molecular transport control data must be specified and a
molecular transport data file must be provided.

The other two integer switches control whether the Soret and Dufour effects are included
in the treatment of molecular transport. Each effect can be excluded by setting the
corresponding switch to `0`. If both switches are set to `0` then the thermal diffusion
ratio $$\theta_{\alpha}^{(T)}$$ is not required and is not computed. The Soret switch
must be set to `1` to activate the Soret effect term in
([36]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-36)),
while the Dufour switch must be set to `1` to activate the Dufour effect term in
([39]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-39)).
If either of the Soret or Dufour switches is set to `1` then the molar mass limit must
be specified, giving the maximum molar mass of species $$\alpha$$ for which the binary
thermal diffusion factor $$\hat{\theta}_{\alpha\beta}^{(T)}$$ is computed according to
([41]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-41)).\
Radiation heat transfer is controlled using an integer switch and a real--valued
reference temperature. If the switch is set to `0` then thermal radiation is ignored. If
the switch is set to `1` then the radiation heat transfer formulation described in
section
[2.4]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#SEC:RADCAL)
is activated. In this case, the reference temperature must be set and a radiation data
file must be provided.\
The file ends with an end--of--file line.

This completes the description of the control data file.\

## 7.3. Chemical Data
{: #chemical-data}

The chemical data file `chem.dat` must be set up to contain the thermodynamic and
chemical data required for the run. The file may be edited directly or it may be
generated using the chemical pre--processor `PPCHEM` with input from the thermochemical
pre--processors `PPTHRM` and `PPHFIT`. The file format is as shown:

     ******************************
     *                            *
     * chem data file for 25 step *
     *                            *
     ******************************
     Species list:
       16
        1   CH4       
        2   O2        
        3   CO2       
        4   H2O       
        5   H2        
        6   O         
        7   OH        
        8   H         
        9   HO2       
       10   H2O2      
       11   CO        
       12   CH2O      
       13   HCO       
       14   CH3       
       15   CH3O      
       16   N2        
     Species data:
      1.0000E+05
        1  1.6000E+01
      9.7000E-01
        1
      3.0000E+02  3.0000E+03   11
     -4.8359606E-01
      3.1193148E-02
     -8.6702869E-05
      1.5852151E-07
     -1.6335876E-10
      9.7063335E-14
     -3.3142546E-17
      6.0454393E-21
     -4.5655368E-25
     -9.7305615E+03
      1.8566914E+01
            .
            .
            .
       16  2.8000E+01
      1.0000E+00
        1
      3.0000E+02  3.0000E+03   11
      2.9063202E+00
      5.4218160E-03
     -2.0239021E-05
      3.9419891E-08
     -4.0993331E-11
      2.4291129E-14
     -8.2509206E-18
      1.4969804E-21
     -1.1250780E-25
     -9.8969384E+02
      5.4798346E+00
     Step rate data:
       35
        1  2.0000E+11  0.0000E+00  7.0338E+07
            .
            .
            .
       35  2.8600E+10  0.0000E+00  1.3729E+08
     Step species-list:
        1    4
        1    1       2
        1    2       6
        1    3       7
        1    4       8
            .
            .
            .
       35    4
       35    1       4
       35    2       7
       35    3       9
       35    4      10
     Step reactant-list:
        1    2
        1    1       2
        1    2       8
            .
            .
            .
       35    2
       35    1       4
       35    2       9
     Step product-list:
        1    2
        1    1       6
        1    2       7
            .
            .
            .
       35    2
       35    1       7
       35    2      10
     Step reactant coefficient-list:
        1    0
            .
            .
            .
       35    0
     Step product coefficient-list:
        1    0
            .
            .
            .
       35    0
     Species delta-list:
        1    1 -1.0
        1    2  1.0
        1    3  1.0
        1    4 -1.0
            .
            .
            .
       35    1 -1.0
       35    2  1.0
       35    3 -1.0
       35    4  1.0
     Third-body list:
        2
        1   M1        
        2   M2        
     Third-body step list:
        1       0
            .
            .
            .
       35       0
     Third-body efficiencies:
        1    1  1.0000E+00
            .
            .
            .
        1   16  1.0000E+00
        2    1  6.5000E+00
            .
            .
            .
        2   16  4.0000E-01
     Gibbs step-list:
        0
     Lindemann step-list:
        2
        1       0
            .
            .
            .
       35       0
     Lindemann step rate data:
        1  1.0000E+14  0.0000E+00  3.6006E+08  1.0000E+00
        2  8.2500E+08  0.0000E+00 -8.0847E+07  1.0000E+00
     Troe step-list:
        0
     Troe step rate data:
     SRI step-list:
        0
     SRI step rate data:
     PLOG step-list
        0
     PLOG step rate data:
     Other step-list:
        0
     Other step rate data:
     End of file

The example shown is an abbreviated version of the chemical data file for the methane
oxidation mechanism due to Smooke and Giovangigli
[[5]({{ '/documentation/user-guide/references/' | relative_url }}#reference-5)], which
involves 16 species and 25 steps, 10 of which are reversible. In most cases it is
expected that the chemical data file will be generated using the chemical data
pre--processor `PPCHEM` described below, although some manual editing may be required
also.\
The first five lines are treated as a header and are read but ignored by the `HAMISH`
code. The various data items are then listed in groups, where the format of each group
is fixed and is determined by the nature of the data involved. Note that not all groups
are required for all reaction mechanisms, and in this case a one-line header appears as
a placeholder for the group.\
The *species list* associates an integer identifier with each species involved in the
reaction mechanism. After the one-line header, the first line contains an integer $$N$$
specifying the number of species in the list and hence the length of the list. Each
subsequent line contains an integer identifier $$\alpha$$ and a string representing the
species chemical symbol $${\cal M}_{\alpha}$$. Each integer identifier must be unique,
and each species string must contain no spaces. The default maximum length of a species
string is 10 characters.\
The *species data* group contains the thermodynamic data required for each species.
Following the one-line header the first line specifies the reference pressure in Pa.
There follows a series of data blocks with one block per species. For each block the
first line contains the species integer identifier and the molar mass of the species in
kg/kmol, and the second line specifies the Lewis number for the species. The next line
contains an integer which specifies the number of temperature ranges over which the
thermodynamic data is defined. The data for each temperature range is specified in a
sub-block whose first line contains two real numbers specifying the lower and upper
limits of temperature (in Kelvin) and an integer specifying the number of temperature
coefficients for that range. The remainder of the sub-block contains the coefficients
arranged one per line. There are as many sub-blocks as there are temperature ranges for
each species, and as many data blocks as there are species in the species list.\
The *step rate data* group contains the Arrhenius rate parameters for each forward step
in the reaction mechanism. The group consists of a one-line header followed by a line
containing an integer $$M$$ specifying the number of steps in the reaction mechanism.
This is followed in turn by one line for each step containing a unique integer
identifier $$m$$ for the step followed by three real numbers specifying the Arrhenius
rate parameters $$A_{m}$$,$$n_{m}$$ and $$E_{m}$$, in accordance with
eq.([57]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-57)).\
The *step species list* provides a compact list of the species involved in each step of
the reaction mechanism, i.e. a species for which either $$\nu_{\alpha,m}'$$ or
$$\nu_{\alpha,m}''$$ (or possibly both) takes a non-zero value. Note that third bodies
are not included in this list. The group consists of a one-line header followed by a
number of data blocks, one for each step in the mechanism. Each block begins with a line
containing two integer values, the first being the value of $$m$$ that uniquely
identifies the step and the second specifing the number of species involved in that
step. Subsequent lines in each block contain three integer values of which the first is
a repeat of the step identifier $$m$$, the second is an index number applicable only
within the current step, and the third identifies a species using the unique integer
identifier $$\alpha$$ as previously defined in the species list. There are as many lines
in each block as there are species taking part in the step, and there are as many blocks
as there are steps in the mechanism.\
The *step reactant list* provides a compact list of the species involved in each step of
the mechanism as molecular reactant species, i.e. a species for which
$$\nu_{\alpha,m}'$$ takes an integer value greater than zero. Note that third bodies are
not included in the list. The group has the same structure as the step species list,
consisting of a one-line header followed by a number of data blocks, one for each step
in the mechanism. Each block begins with a line containing two integer values, the first
being the value of $$m$$ that uniquely identifies the step and the second specifing the
number of entries in the list for that step. Subsequent lines in each block contain
three integer values of which the first is a repeat of the step identifier $$m$$, the
second is an index number applicable only within the current step, and the third uses
the unique species identifier $$\alpha$$ to identify a reactant species within the
current step. If $$\nu_{\alpha,m}'$$ has an integer value greater than unity then the
entry for species $$\alpha$$ is repeated to appear a total of $$\nu_{\alpha,m}'$$ times,
each with a unique index number but with the same species identifer. There are as many
lines in each block as required for the number of species for each step including
repeats, and there are as many blocks as there are steps in the mechanism.\
The *step product list* provides a compact list of the species involved in each step of
the mechanism as molecular product species, i.e. a species for which
$$\nu_{\alpha,m}''$$ takes an integer value greater than zero. Note that third bodies
are not included. The group has the same structure as the step species list, consisting
of a one-line header followed by a number of data blocks, one for each step in the
mechanism. Each block begins with a line containing two integer values, the first being
the value of $$m$$ that uniquely identifies the step and the second specifing the number
of entries in the list for that step. Subsequent lines in each block contain three
integer values of which the first is a repeat of the step identifier $$m$$, the second
is an index number applicable only within the current step, and the third uses the
unique species identifier $$\alpha$$ to identify a product species within the current
step. If $$\nu_{\alpha,m}''$$ has an integer value greater than unity then the entry for
species $$\alpha$$ is repeated to appear a total of $$\nu_{\alpha,m}''$$ times each with
a unique index number but with the same species identifer. There are as many lines in
each block as required for the number of species in each step including repeats, and
there are as many blocks as there are steps in the mechanism.\
The *step reactant coefficient list* provides a list of the reactant species for which
the value of $$\nu_{\alpha,m}'$$ is non-zero but is not a positive integer. Note that
third bodies are not included. The group has the same structure as the step species
list, consisting of a one-line header followed by a number of data blocks, one for each
step in the mechanism. Each block begins with a line containing two integer values, the
first being the value of $$m$$ that uniquely identifies the step and the second
specifing the number of entries in the list for that step. Subsequent lines in each
block contain three integer values and one real value. The first integer is a repeat of
the step identifier $$m$$, the second is an index number applicable only within the
current step, and the third uses the unique species identifier $$\alpha$$ to identify a
reactant species within the current step. The real value is the value of
$$\nu_{\alpha,m}'$$ for that species within the step. There are as many lines in each
block as required to specify all of the non-zero non-positive-integer values of
$$\nu_{\alpha,m}'$$ for that step, and there are as many blocks as there are steps in
the mechanism.\
The *step product coefficient list* provides a list of the product species for which the
value of $$\nu_{\alpha,m}''$$ is non-zero but is not a positive integer. Note that third
bodies are not included. The group has the same structure as the step species list,
consisting of a one-line header followed by a number of data blocks, one for each step
in the mechanism. Each block begins with a line containing two integer values, the first
being the value of $$m$$ that uniquely identifies the step and the second specifing the
number of entries in the list for that step. Subsequent lines in each block contain
three integer values and one real value. The first integer is a repeat of the step
identifier $$m$$, the second is an index number applicable only within the current step,
and the third uses the unique species identifier $$\alpha$$ to identify a product
species within the current step. The real value is the value of $$\nu_{\alpha,m}''$$ for
that species within the step. There are as many lines in each block as required to
specify all of the non-zero non-positive-integer values of $$\nu_{\alpha,m}''$$ for that
step, and there are as many blocks as there are steps in the mechanism.\
The *step species delta-list* contains the value of the difference of stoichiometric
coefficients $$\left(\nu_{\alpha,m}''-\nu_{\alpha,m}'\right)$$ for each species in each
step in the mechanism. Note that third bodies are not included. The group consists of a
one-line header followed by a number of data blocks, one for each step in the mechanism.
Each line in each block contains two integer values and one real value. The first
integer is a repeat of the step identifier $$m$$ while the second is an index number
applicable only within the current step. The real value is the value of
$$\left(\nu_{\alpha,m}''-\nu_{\alpha,m}'\right)$$ for that species within the step.
There are as many lines in each block as required for the number of species involved in
the step, and there are as many blocks as there are steps in the mechanism.\
The *third body list* associates an integer identifier with each third body involved in
the reaction mechanism. After the one-line header, the first line contains an integer
specifying the number of distinct third bodies required by the mechanism and hence the
length of the list. Each subsequent line contains an integer identifier and a string
representing the generic chemical symbol for the corresponding third body. Each
third-body integer identifier must be unique, and each third-body string must contain no
spaces. The default maximum length of a third-body string is 10 characters.\
The *third-body step-list* indicates which steps in the reaction mechanism involve a
third body. After the one-line header, each line contains two integer values. The first
integer corresponds to the step number $$m$$. If a step does not involve a third body
then the second integer value is set equal to zero. If a step does involve a third body
then the second integer value is the third body identifier for that step, as already
defined in the third body list.\
The *third-body efficiencies* are listed for each third body identified in the third
body list. For every third body there is a data block consisting of a number of lines
equal to the number of species $$N$$. Each line contains two integer values and a real
value. The first integer is the unique identifier for the third body as previously
specified in the third body list. The second integer is the species number $$\alpha$$ as
previously specified in the species list, and the real value is the value of the third
body efficiency $$\eta_{\alpha,M}$$.\
The *Gibbs step-list* indicates which steps in the mechanism need to have the backward
reaction rate evaluated using the Gibbs function. The first line contains a single
integer value specifying the number of Gibbs steps. If this number is non-zero, there
follows a number of lines equal to the number of steps in the reaction mechanism. Each
line contains two integer values, of which the first is the step index number $$m$$ as
previously specified in the step species list. If the step requires evaluation of the
reaction rate using the Gibbs function then the second integer value is equal to $$m$$,
otherwise it is equal to zero.\
The *Lindemann step-list* indicates which steps in the mechanism need to have the
reaction rate evaluated using a Lindemann form. The first line contains a single integer
value specifying the number of Lindemann steps. If this number is non--zero, there
follows a number of lines equal to the number of steps in the reaction mechanism. Each
line contains two integer values, of which the first is the step index number $$m$$ as
previously specified in the step species list. If the step requires evaluation of the
reaction rate using a Lindemann form then the second integer value specifies a unique
integer identifier for the Lindemann step, otherwise it is equal to zero.\
The *Lindemann step rate data* is listed for each Lindemann step. Each entry consists of
an integer identifier for the Lindemann step together with the real--number values of
the parameters for the Lindemann low--pressure rate coefficient $$k_{0,m}$$ for the
step, i.e. $$A_{0,m}$$, $$n_{0,m}$$ and $$E_{0,m}$$, followed by the parameter
$$F_{m}$$. The length of the list is equal to the number of Lindemann steps as already
specified in the Lindemann step list.\
The *Troe step-list* indicates which steps in the mechanism require the use of a Troe
form. The first line contains a single integer value specifying the number of Troe
steps. If this number is non--zero, there follows a number of lines equal to the number
of steps in the reaction mechanism. Each line contains two integer values, of which the
first is the step index number $$m$$ as previously specified in the step species list.
If the step requires evaluation of the reaction rate using a Troe form then the second
integer value specifies a unique integer identifier for the Troe step, otherwise it is
equal to zero.\
The *Troe step rate data* is listed for each Troe step. Each entry consists of two
lines, each line beginning with the integer identifier for the Troe step followed by six
real--number parameter values on the first line and eight real--number parameter values
on the second line.. On the first line the values correspond to the Troe parameters
$$A_{0,m}$$, $$n_{0,m}$$, $$E_{0,m}$$, $$T^{*}$$, $$T^{**}$$ and $$T^{**}$$, while the
second line contains the parameters $$\alpha_{1}$$, $$\alpha_{2}$$, $$\alpha_{3}$$,
$$c_{1}$$, $$c_{2}$$, $$n_{1}$$, $$n_{2}$$ and $$d$$. The length of the list is equal to
the number of Troe steps as already specified in the Troe step list.\
The *SRI step-list* indicates which steps in the mechanism require the use of the SRI
form. The first line contains a single integer value specifying the number of SRI steps.
If this number is non--zero, there follows a number of lines equal to the number of
steps in the reaction mechanism. Each line contains two integer values, of which the
first is the step index number $$m$$ as previously specified in the step species list.
If the step requires evaluation of the reaction rate using a SRI form then the second
integer value specifies a unique integer identifier for the SRI step, otherwise it is
equal to zero.\
The *SRI step rate data* is listed for each SRI step. Each entry consists of two lines,
each beginning with the integer identifier for the SRI step. On the first line there are
three real--number parameter values, corresponding to the SRI parameters $$A_{0,m}$$,
$$n_{0,m}$$, $$E_{0,m}$$. The second line contains the values for the parameters $$a$$,
$$b$$, $$c$$, $$d$$ and $$e$$. The length of the list is equal to the number of SRI
steps as already specified in the SRI step list.\
The *PLOG step-list* indicates which steps in the mechanism require the use of the PLOG
form. The first line contains a single integer value specifying the number of PLOG
steps. If this number is non--zero, there follows a number of lines equal to the number
of steps in the reaction mechanism. Each line contains two integer values, of which the
first is the step index number $$m$$ as previously specified in the step species list.
If the step requires evaluation of the reaction rate using a PLOG form then the second
integer value specifies a unique integer identifier for the PLOG step, otherwise it is
equal to zero.\
The *PLOG step rate data* is listed for each PLOG step. Each entry consists of a number
of lines equal to the number of pressure levels specified for that step. The first line
begins with the integer identifier for the PLOG step followed by the number of pressure
levels for that step. The rest of the first line, and also each subsequent line,
contains the integer number of the pressure level followed by the pressure $$p_{j}$$ and
the three Arrhenius parameters $$A_{j}$$, $$n_{j}$$ and $$E_{j}$$. The length of the
list is equal to the number of PLOG steps as already specified in the PLOG step list.\
The *Other step-list* indicates which steps in the mechanism require the use of the
generic "Other" form for pressure--dependent reaction rates. The first line contains a
single integer value specifying the number of Other steps. If this number is non--zero,
there follows a number of lines equal to the number of steps in the reaction mechanism.
Each line contains two integer values, of which the first is the step index number $$m$$
as previously specified in the step species list. If the step requires evaluation of the
reaction rate using the Other form then the second integer value specifies a unique
integer identifier for the Other step, otherwise it is equal to zero.\
The *Other step rate data* is listed for each Other step. Each entry consists of two
lines, each beginning with the integer identifier for the Other step. On the first line
there are three real--number parameter values, corresponding to the parameters
$$A_{0,m}$$, $$n_{0,m}$$, $$E_{0,m}$$ in the pressure--dependent reaction rate
expression
([73]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-73)).
No further data are provided, and the function $$F_{m}$$ must be specified in subroutine
`CHOTHR`. The length of the list is equal to the number of Other steps as already
specified in the Other step list.

## 7.4. Molecular Transport Data
{: #molecular-transport-data}

The molecular transport data file `diff.dat` must be set up to contain the molecular
transport data required for the run. The file may be edited directly or it may be
generated using the molecular transport pre--processors `PPDIFF` and `PPDFIT` (see
below). The file format is as shown:

     ***********************************
     *                                 *
     * mol trans data file (refitted)  *
     *                                 *
     ***********************************
     Species list:
       16
        1   CH4       
        2   O2        
        3   CO2       
        4   H2O       
        .    .
        .    .
        .    .
       16   N2        
     Molecular transport reference data:
      1.0000E+05  3.0000E+02
     Viscosity
        1    5
      1.2966341E-06  1.1418159E-05 -1.4267490E-06  1.2998504E-07 -4.6395792E-09
        2    5
      3.6949207E-06  1.9024078E-05 -2.3394625E-06  2.1456607E-07 -7.7008875E-09
        .    .
        .    .
        .    .
       16    5
      3.6074817E-06  1.6199721E-05 -1.9606191E-06  1.7893816E-07 -6.4170127E-09
     Thermal conductivity
        1    5
     -1.2831256E-02  4.1542324E-02  6.3739010E-03 -8.6797239E-04  3.2304703E-05
        2    5
      2.0646827E-03  2.6338638E-02 -1.9263777E-03  1.4720594E-04 -4.8613114E-06
        .    .
        .    .
        .    .
       16    5
      4.6350248E-03  2.2603904E-02 -1.2366890E-03  7.5060595E-05 -2.2927656E-06
     Binary diffusion coefficient
        1    5
        1  3.4672820E+04  8.7636400E+03 -5.8103433E+02  2.3180215E+01 -2.9574313E-01
        2    5
        1  3.4261395E+04  1.0377953E+04 -8.9449417E+02  5.3945799E+01 -1.4494840E+00
        2  3.6010755E+04  1.2663573E+04 -1.2868176E+03  9.2027439E+01 -2.8691636E+00
        .    .
        .    .
        .    .
       16    5
        1  3.4154465E+04  1.0903273E+04 -1.0069525E+03  6.6246182E+01 -1.9322361E+00
        2  3.5621735E+04  1.3064776E+04 -1.3706503E+03  1.0021295E+02 -3.1747566E+00
        .    .
        .    .
        .    .
       16  3.5211804E+04  1.3601002E+04 -1.5086867E+03  1.1609619E+02 -3.8087407E+00
     Thermal diffusion factor
        1    4
        2    4
        1 -1.8532285E+00  4.2344844E-02 -5.7477797E-03  2.6446896E-04
        .    .
        .    .
        .    .
       16    4
        1 -1.5134891E+00  3.2827098E-02 -4.1863086E-03  1.7698924E-04
        2  3.6970212E-01 -9.0121664E-03  1.3088089E-03 -6.3189059E-05
        .    .
        .    .
        .    .
       15  2.8259339E-01 -3.9318625E-03  3.4921106E-04 -1.1130591E-05
     End of file

The example shown is an abbreviated version of the molecular transport data file for the
Smooke--Giovangigli mechanism
[[5]({{ '/documentation/user-guide/references/' | relative_url }}#reference-5)].\
The first five lines are treated as a header and are read but ignored by the `HAMISH`
code. The various data items are then listed in groups, where the format of each group
is fixed.\
The *species list* associates an integer identifier with each species involved in the
reaction mechanism. After the one-line header, the first line contains an integer $$N$$
specifying the number of species in the list and hence the length of the list. Each
subsequent line contains an integer identifier $$\alpha$$ and a string representing the
species chemical symbol $${\cal M}_{\alpha}$$. Each integer identifier must be unique,
and each species string must contain no spaces. The default maximum length of a species
string is 10 characters.\
The format of the species list is identical to that used in the chemical data file.\
The *molecular transport reference data* group consists of a one-line header followed by
a line containing two real numbers. These provide the reference pressure (in Pa) and the
reference temperature (in K) for the molecular transport data.\
The *viscosity* group lists the polynomial coefficients for the viscosity
$$\mu_{\alpha}$$ of each species according to the formulation
([48]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-48)).
Following the header line there is a pair of lines for each species. The first line of
each pair contains the species integer identifier together with the number of
coefficients $$\hat{J}$$ for that species. The second line contains real numbers
corresponding to the coefficients $$\hat{a}_{\alpha,j}$$ for $$j=1\ldots \hat{J}$$.\
The *thermal conductivity* group lists the polynomial coefficients for the thermal
conductivity $$\lambda_{\alpha}$$ of each species according to the formulation
([48]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-48)).
Following the header line there is a pair of lines for each species. The first line of
each pair contains the species integer identifier together with the number of
coefficients $$J$$ for that species. The second line contains real numbers corresponding
to the coefficients $$\hat{b}_{\alpha,j}$$ for $$j=1\ldots \hat{J}$$.\
The *binary diffusion coefficient* group lists the polynomial coefficients of the
formulation
([48]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-48))
for the binary diffusion coefficients $$D_{\alpha\beta}^{(p_{0})}$$ for each pair of
species. There is a header line followed by a set of data lines for each species
$$\alpha$$. The first line of each set contains the species integer identifier together
with the number of coefficients $$J$$ for that species. This line is followed by $$K$$
lines where $$K$$ is equal to the value of the integer identifier $$\alpha$$. Each of
these $$K$$ lines begins with the species integer identifier $$\beta$$, followed by the
$$J$$ real numbers corresponding to the coefficients $$\hat{d}_{\alpha\beta,j}$$ for
$$j=1\ldots \hat{J}$$. Note that the last line of each set contains the polynomial
coefficients for the coefficient of self--diffusion $$D_{\alpha\alpha}^{(p_{0})}$$.\
The *thermal diffusion factor* group lists the polynomial coefficients of the
formulation
([41]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-41))
for the binary thermal diffusion factor $$\hat{\theta}_{\alpha\beta}^{(T)}$$ for each
pair of species. There is a header line followed by a set of data lines for each species
$$\alpha$$. The first line of each set contains the species integer identifier together
with the number of coefficients $$J$$ for that species. This line is followed by $$K-1$$
lines where $$K$$ is equal to the value of the integer identifier $$\alpha$$. Each of
these $$K-1$$ lines begins with the species integer identifier $$\beta$$, followed by
the $$J$$ real numbers corresponding to the coefficients $$c_{\alpha\beta,j}$$ for
$$j=1\ldots J$$. Note that the quantity $$\hat{\theta}_{\alpha\alpha}^{(T)}$$ is
identically zero and hence is not included in the data. Note also that the subscripts
$$\alpha$$ and $$\beta$$ are not interchangeable, in view of the relation
$$\hat{\theta}_{\beta\alpha}^{(T)} = -\hat{\theta}_{\alpha\beta}^{(T)}$$ and the
combination rule
([47]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-47)).\
The file ends with an end--of--file line.

## 7.5. Radiation Data
{: #radiation-data}

The radiation data file `radn.dat` must be provided whenever radiation heat transfer is
activated. the file format is as shown:

     *************************
     *                       *
     *  Radiation data file  *
     *                       *
     *************************
     Species list:
     Species list:
       16
        1   CH4       
        2   O2        
        3   CO2       
        4   H2O       
        .    .
        .    .
        .    .
       16   N2        
    Planck mean absorption coefficient data
        4
        1    6
      1.017015D-04  -7.947321D-08   4.342446D-12   1.048611D-14   -2.287861D-18
      0.0D0
        3    6
      3.24420D-04    7.537513D-07  -1.535140D-09   9.487940D-13   -2.509259D-16
      2.447995D-20
        4    6
      6.869480D-04  -1.523490D-06   1.417848D-09  -6.620996D-13    1.524150D-16
     -1.373456D-20
        7    6
      1.565360D-05   1.483914D-07  -2.656035D-10   1.687980D-13   -4.674473D-17
      4.767887D-21
     End of file

The example shown is an abbreviated form of the radiation data file for the
Smooke--Giovangligli mechanism
[[5]({{ '/documentation/user-guide/references/' | relative_url }}#reference-5)]. Note
that there is no pre--processor for radiation data.\
The first five lines are treated as a header and are read but ignored by the `HAMISH`
code.\
The *species list* associates an integer identifier with each species involved in the
reaction mechanism. After the one-line header, the first line contains an integer $$N$$
specifying the number of species in the list and hence the length of the list. Each
subsequent line contains an integer identifier $$\alpha$$ and a string representing the
species chemical symbol $${\cal M}_{\alpha}$$. Each integer identifier must be unique,
and each species string must contain no spaces. The default maximum length of a species
string is 10 characters. The format of the species list is identical to that used in the
chemical data file and the molecular transport data file.\
The *Planck mean absorption coefficient data* group consists of a one-line header
followed by a line containing a single integer value specifying the number of
participating species (see
eq.[54]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-54)).
This is followed in turn by a set of three lines for each participating species. The
first line of the set contains two integer values specifying the integer identifier of
that species (as specified in the species list), together with the number of polynomial
coefficients $$J$$ for that species. The remaining two lines of the set contain real
values (max. of five per line) specifying the polynomial coefficients $$A_{\alpha,j}$$.\
The file ends with an end--of--file line.

## 7.6. Stencil Data
{: #stencil-data}

The stencil data file `sten.dat` contains stored data on the standard stencil
configurations. Each stencil configuration is stored as a list of coordinates for each
cell in the stencil, except for the central cell. The coordinates define the location of
the geometrical centre of each cell, and are expressed in units of the side--length
$$h$$ of the central cell. The origin for each stencil is taken as the geometrical
centre of the central cell. Each stencil configuration is listed in $$x$$--$$y$$--$$z$$
order with $$x$$ varying fastest. The stencil data is read at start--up and is used to
pre--compute and store the corresponding Moore--Penrose pseudo--inverse matrix. The
standard stencil file contains five one--dimensional stencils, 25 two--dimensional
stencils and 317 three--dimensional stencils. More may be added if required, subject to
the maximum number specified in `com_hamish.F90`. The file format is as shown:

    #
    #  stored stencil file
    #
    #
    #
    1D stored stencils
    ------------------
    number of stored stencils 1D
    5

        free cell
        1       4
        1 -2.0  0.0  0.0
        2 -1.0  0.0  0.0
        3  1.0  0.0  0.0
        4  2.0  0.0  0.0
           .
           .
           .

    2D stored stencils
    ------------------
    number of stored stencils 2D
    25

        free cell
        1       12
        1  0.0 -2.0  0.0
        2 -1.0 -1.0  0.0
        3  0.0 -1.0  0.0
        4  1.0 -1.0  0.0
           .
           .
           .


    3D stored stencils
    ------------------
    number of stored stencils 3D
    317

        free cell
        1       32
        1  0.0  0.0 -2.0
        2 -1.0 -1.0 -1.0
        3  0.0 -1.0 -1.0
        4  1.0 -1.0 -1.0
           .
           .
           .

    end of file

There is a five--line header that is read and ignored by the code. This is followed by
three major sections corresponding to the stored stencils for one--dimensional,
two--dimensional and three--dimensional problems. Each major section begins with a
three--line header, followed by a line containing the number of stored stencils in that
section, followed by a blank line. Each section then continues with a set of data
blocks, with one for each stored stencil. Each data block begins with a line containing
the name of the stencil, followed by a line containing the unique number of the stencil
and the number of cells in the stencil, excluding the central cell. The data block has
one line for each cell in the stencil, containing the cell index number within thes
stencil and the three real--valued $$x$$--$$y$$--$$z$$ coordinates for the geometrical
centre of that cell. The block ends with a blank line.

## 7.7. Source–code file options
{: #sourcecode-file-options}

A subdirectory `flamin_options` contains a set of the most commonly--used flame
initialisation subroutines. The required subroutine can be copied into the main
directory as `flamin.F90` and recompiled.

A subdirectory `refdin_options` contains some options for subroutine `REFDIN` which
specifies the criteria for initial mesh adaption. Again, the required subroutine can be
copied into the main directory as `refdin.F90` and recompiled.

A subdirectory `rieman_options` contains Riemann solver subroutines. The required
subroutine can be copied into the main directory as `rieman.F90` and recompiled.

The subdirectory `casefiles` contains copies of the control data, chemical data, common
block files and restart data files for several standard test cases. These files can be
copied into the main directory and/or modified as required. The default test case
included in the distribution represents a one--dimensional laminar stoichiometric
methane--air flame using single--step chemistry.


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/stencil-generation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/pre-processors/' | relative_url }})
