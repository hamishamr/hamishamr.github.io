---
title: "Pre\u2013Processors \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/pre-processors/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/running-the-code/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/acknowledgements/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 8. Pre–Processors
{: #preprocessors}

* Contents
{:toc}

A set of pre--processing programs is provided to allow for the construction of the input
data files required by the `HAMISH` code. The pre--processors are stored in the
subdirectory `ppchem`. Within this subdirectory there are further subdirectories
containing the pre--processor source codes (`codes`), a set of files describing
commonly--used reaction mechanisms (`mechanisms`), and data files containing information
on the thermochemical properties (`thermodata`), molecular transport properties
(`diffdata`) and thermal radiation properties (`radndata`) of many different chemical
species. There is a further subdirectory (`output`) containing the pre--processed output
files for the various commonly--used reaction mechanisms. The pre--processed output
files are ready to use (after renaming) as input files for `HAMISH`.

## 8.1. Chemistry Pre-Processor
{: #secPPCHEM}

The chemical data file is most easily constructed using the chemistry pre--processor
program named `PPCHEM`. This program requires two input files: a reaction mechanism file
and a thermochemical data file. For simplicity, these have the fixed filenames
`mech.mec` and `thrm.thr` respectively. The correct reaction mechanism file and
thermochemical data file must be copied across before `PPCHEM` is run. The output file
from `PPCHEM` has the fixed filename `chem.chm` and can be renamed and stored as
required. This file is in the correct format to be read by `HAMISH` using the fixed
filename `chem.dat`.\
The reaction mechanism file has the following format:

    #
    # Smooke/Giovangigli 25-step methane mechanism 
    #
    # Lecture Notes in Physics 384, Springer 1991
    #
    Species list
    1    CH4    methane
    2    O2     oxygen
    3    CO2    carbon dioxide
          .
          .
          .
    16   N2     nitrogen
    END
    Third body list
    1     M1
    2     M2
    CH4   6.5
    O2    0.4
          .
          .
          .
    N2    0.4
    END
    Mechanism step list
    1    O2     +H              =>OH     +O         2.000E+14  0.0    16800.0
    2    H2     +O              =>OH     +H         1.800E+10  1.0     8826.0
    3    H2     +OH             =>H2O    +H         1.170E+09  1.3     3626.0
          .
          .
          .
    35   H2O    +HO2            =>H2O2   +OH        2.860E+13  0.0    32790.0
    END   
    Conversion factor list (length, moles, time, temp, energy to SI units)
    1.0D-2   1.0D-3   1.0D0   1.0D0   4.186798
    END
    End of file

There is a five--line header which is ignored by `PPCHEM` and which is intended solely
for labelling and comments. This is followed by the species list, the third-body list
and the mechanism step list. Each list begins with a one-line header and is terminated
by a line containing the keyword "`END`" only.

Each line of the species list corresponds to a single species, and contains the species
number, the species symbol and the species name. Each species number must be unique and
consecutive, starting at 1. The species symbol has a maximum length of 16 characters,
must not contain any spaces, and must not end with "`D`" or "`E`". The species name has
a maximum length of 50 characters, and can contain any alphanumeric character including
spaces.

The third body list consists of a series of data blocks. Each data block begins with a
line containing the third body number and the third body symbol. The number must be
consecutive and unique, and the symbol must be unique and follow the same rules as for
species symbols. The remainder of each data block consists of a list, with each line
containing a species symbol as defined in the species list together with a real number
representing the third body efficiency for that species for that third body. There are
as many data blocks as there are distinct third bodies, and if the reaction mechanism
requires no third body there will be no data blocks.

Each line of the mechanism step list corresponds to one step in the chemical reaction
mechanism. The line begins with a step number which must be unique and consecutive,
starting at 1. There follows the list of reactant species symbols for the step,
separated by "`+`" signs and terminated by the symbol "`==`" or "`=>`". This is followed
by the list of product species symbols for the step separated by "`+`" signs. Spaces
within the reactant and product species lists are optional and are ignored. All species
symbols must correspond to species symbols or third body symbols as previously declared.
The line ends with three real numbers separated by spaces, and giving the values of
$$A$$, $$n$$ and $$E$$ for the step.

Reaction steps having a Lindemann form are indicated by the symbol "`L`" at the end of
the line. This line contains the values of $$A$$, $$n$$ and $$E$$ for the high--pressure
rate coefficient $$k_{\infty}$$. For a Lindemann step the following line contains four
real numbers separated by spaces and giving the value of $$F$$ followed by the values of
$$A$$, $$n$$ and $$E$$ for the low--pressure rate coefficient $$k_{0}$$.

Reaction steps of Troe form are indicated by the symbol "`T`" at the end of the line.
This line contains the values of $$A$$, $$n$$ and $$E$$ for the high--pressure rate
coefficient $$k_{\infty}$$. For a Troe step the following line contains six real numbers
separated by spaces, giving the values of $$T^{*}$$, $$T^{**}$$ and $$T^{***}$$ followed
by the values of $$A$$, $$n$$ and $$E$$ for the low--pressure rate coefficient
$$k_{0}$$. This is followed by a further line containing eight real numbers separated by
spaces and giving the values of the constants $$\alpha_{1}$$, $$\alpha_{2}$$,
$$\alpha_{3}$$, $$c_{1}$$, $$c_{2}$$, $$n_{1}$$, $$n_{2}$$ and $$d$$.

Reaction steps of SRI form are indicated by the symbol "`S`" at the end of the line.
This line contains the values of $$A$$, $$n$$ and $$E$$ for the high--pressure rate
coefficient $$k_{\infty}$$. For each SRI step the following line contains three real
numbers separated by spaces and giving the values of $$A$$, $$n$$ and $$E$$ for the
low--pressure rate coefficient $$k_{0}$$. This is followed by a further line containing
five real numbers separated by spaces and giving the values of the constants $$a$$,
$$b$$, $$c$$, $$d$$ and $$e$$.

Reaction steps of PLOG form are indicated by the symbol "`P`" at the end of the line.
This line contains the values of $$A$$, $$n$$ and $$E$$ for the rate coefficient
$$k(T)$$ evaluated at the reference pressure. For each PLOG step the following line
contains two integers and three real numbers all separated by spaces, giving the number
of pressure levels for this PLOG step, the index number of the first pressure level
(equal to 1), the pressure value for this level and the corresponding values of $$A$$,
$$n$$ and $$E$$. At least one pressure level must be specifed, and there may be more
pressure levels up to a maximum of 20. For each pressure level after the first one, the
line contains one integer and three real numbers, all separated by spaces and giving the
index number of the pressure level, the pressure value for this level and the
corresponding values of $$A$$, $$n$$ and $$E$$. The specified pressures must be in
ascending order and in units of bar. If a specified pressure level is equal to the
reference pressure then the specified values of $$A$$, $$n$$ and $$E$$ supersede the
values for the reference pressure.

Reaction steps of Other form are indicated by the symbol "`O`" at the end of the line.
This line contains the values of $$A$$, $$n$$ and $$E$$ for the high--pressure rate
coefficient $$k_{\infty}$$. For each Other step the following line contains three real
numbers separated by spaces and giving the values of $$A$$, $$n$$ and $$E$$ for the
low--pressure rate coefficient $$k_{0}$$.

The format for Lindemann, Troe, SRI, PLOG and Other steps is illustrated by the
following fragment of a (fictitious) mechanism file:

    21   H2O2   +M1             ==OH     +OH    +M1 1.200E+17  0.0    45500.0 L
    21                                          0.5 2.950E+14  0.0    48400.0
    22   H2O2   +OH    +M1      ==H2O    +HO2   +M1 5.800E+14  0.0     9560.0 T
    22                300.0       400.0       500.0 2.950E+14  0.0    48400.0
    22   1.0   0.0   0.5                           -0.4 -0.67 0.75 -1.27 0.14
    23   H2O2   +OH    +M1      ==H2O    +HO2   +M1 5.800E+14  0.0     9560.0 S
    23                                              2.950E+14  0.0    48400.0
    23                                              0.9  0.63  0.85  1.0  1.0
    24   H2O2   +OH    +M1      ==H2O    +HO2   +M1 5.800E+14  0.0     9560.0 P
    24                          2    1  1.0000E+00  2.950E+14  0.0    48400.0
    24                               2  1.0000E+01  3.540E+12  0.0    48637.0
    25   H2O2   +OH    +M1      ==H2O    +HO2   +M1 5.800E+14  0.0     9560.0 O
    25                                              2.950E+14  0.0    48400.0

Following the end of mechanism step list, there is a conversion factor list. This list
specifies the factors required to convert the values of $$A$$, $$n$$ and $$E$$ as given
in the mechanism step list into SI units, i.e. using metres, kmols, seconds, degrees
Kelvin and Joules. This allows for the fact that reaction mechanism parameters are often
specified using non--SI units, In principle, any units may be used within the mechanism
step list, provided only that the same units are used for every step in the mechanism.
The conversion factor list consists of a header line (which is ignored) followed by a
line containing five real numbers separated by spaces and giving the values of the
conversion factors for length, amount of substance, time, temperature and energy. The
file is terminated by a line containing the phrase "`End of file`".\
The thermochemical data file has the following format:

    *****************************
    *                           *
    *  Output file from ppthrm  *
    *                           *
    *****************************
     1.0000E+05
       CH4
         1.6000E+01
         9.7000E-01
       2
       1  300.00 1000.00  7
        7.7874150E-01
        1.7476680E-02
       -2.7834090E-05
        3.0497080E-08
       -1.2239307E-11
       -9.8252290E+03
        1.3722195E+01
       2 1000.00 5000.00  7
        1.6834780E+00
        1.0237236E-02
       -3.8751280E-06
        6.7855850E-10
       -4.5034230E-14
       -1.0080787E+04
        9.6233950E+00
        END
       CO
         2.8000E+01
         1.1000E+00
       2
       1  300.00 1000.00  7
        3.2624510E+00
        .
        .
        .
        4.8488970E+00
       2 1000.00 5000.00  7
        3.0250780E+00
        .
        .
        .
        6.1082170E+00
        END
    END

There is a five--line header which is ignored. This is followed by a value specifying
the reference pressure for the thermodynamic data. There follows a series of data
blocks. There must be exactly one data block for each species as declared in the
mechanism file, but there may be more species and hence more data blocks than are
required by the mechanism. Each data block begins with a line containing only a species
symbol, constructed according to the rules for species symbols. The two subsequent lines
each contain a single real number corresponding respectively to the molar mass and the
Lewis number for that species. The next line contains a single integer corresponding to
the number of temperature intervals for which thermodynamic data is provided for the
species in question. There follows a number of data sub-blocks, one for each temperature
interval. Each sub-block has a first line containing an integer, two real numbers and a
second integer. The first integer gives the number of the sub-block, the two real
numbers provide the lower and upper limits of the temperature range for this interval,
and the second integer gives the number of coefficients to follow. The sub-block is
completed by that number of lines, each containing a real number corresponding to a
thermodynamic data item. The data block is terminated by a line containing the keyword
"`END`", and the file is terminated by an extra line containing the keyword "`END`".

## 8.2. Thermochemical Pre-Processor
{: #thermochemical-pre-processor-ppthrm}

The thermochemical data file may be constructed either manually or by computer using
data from any preferred source. A particularly useful data source is the `CHEMKIN`
database. A further preprocessing program is `PPTHRM` which reads a `CHEMKIN` format
database file together with a species data file in order to generate a thermochemical
data file for `PPCHEM`. The `CHEMKIN` format of the thermochemical database file is
given in relevant publications, e.g.
[[4]({{ '/documentation/user-guide/references/' | relative_url }}#reference-4)].

The species data file has the fixed filename `spec.spc` while the thermochemical
database file is stored in subdirectory `thermodata` with the fixed filename
`thermochem.dat`. The relevant species data file must be copied across before `PPTHRM`
is run. The output from `PPTHRM` is the thermochemical data file with the fixed filename
`thrm.thr`, ready to be used by `PPCHEM`.\
The format of the species data file is:

    #
    # Smooke/Giovangigli 25-step methane mechanism 
    # Molar masses and Lewis numbers
    # Lecture Notes in Physics 384, Springer 1991 
    #
    Species data list
    1    CH4       16.0        0.97
    2    O2        32.0        1.11
    3    CO2       44.0        1.39
         .
         .
         .
    16   N2        28.0        1.00
    END
    End of file

As before, the first five lines are ignored. The rules for the file format and for the
format of the species list are the same as for the species list in the mechanism file,
except that each line contains two real numbers in place of the species name. These
numbers correspond to the molar mass and the Lewis number respectively.

## 8.3. Thermochemical Polynomial Pre–Processor
{: #thermochemical-polynomial-preprocessor-pphfit}

The polynomials representing the temperature dependence of the molar specific heat
capacity $$\bar{C}_{p\alpha}$$ are described in sec.2.2. It is convenient for numerical
reasons to reformulate the polynomial representation over a single temperature interval
spanning the full range of temperatures that are expected to occur during a simulation.
This is done using the pre--processor `PPHFIT`, which re--fits the polynomial for each
species. The new single temperature interval $$L$$ = 1 runs from 300K to 3000K and the
polynomial for $$\bar{C}_{p\alpha}$$ has nine coefficients
$$\bar{a}_{\alpha,j}^{(1)},j=1,J$$ with $$J = 9$$, together with additional coefficients
representing the the molar enthalpy $$\bar{h}_{\alpha} = \bar{a}_{\alpha,J+1}^{(1)}$$
and the molar entropy $$\bar{s}_{\alpha} = \bar{a}_{\alpha,J+2}^{(1)}$$.

The thermochemical polynomial pre--processor `PPHFIT` reads the output file `chem.chm`
already produced by the chemistry pre--processor `PPCHEM`. The output file from `PPHFIT`
has the fixed filename `chhfit.chm`. After renaming as `chem.dat` this file is ready to
be used by the `HAMISH` code.

## 8.4. Molecular Transport Pre-Processor
{: #secPPDIFF}

The molecular transport data file is most easily constructed using a molecular transport
pre--processor program named `PPDIFF`. This program requires four input files: a species
data file, a thermochemical data file, a diffusion database file and a collision
database file.

The species data file is identical to the species data file required by the
thermochemical pre--processor `PPTHRM` and has the same fixed filename `spec.spc`. The
thermochemical data file is identical to the file produced by the thermochemical
pre--processor `PPTHRM` and has the same fixeds filename `thrm.thr`. The species data
file and the thermochemical data file must be compatible with whichever reaction
mechanism is in use. The diffusion and collision database files are both stored in the
subdirectory `diffdata`. The diffusion database file has the default filename
`diffusion.dat` and contains items of fundamental molecular data
[[6]({{ '/documentation/user-guide/references/' | relative_url }}#reference-6)], while
the collision database file has the default filename `collision.dat` and contains
tabulated data describing the collision integrals
[[37]({{ '/documentation/user-guide/references/' | relative_url }}#reference-37)]. Both
the diffusion database file and the collision database file contain data for many
species and are unaffected by the choice of reaction mechanism. The output file from
`PPDIFF` has the fixed filename `diff.dif` and can be renamed and stored as required.
This file is in the correct format to be read by `HAMISH` using the fixed filename
`diff.dat`.\
The diffusion database file has the fixed format:

    #
    #   Diffusion preprocessor PPDIFF
    #
    #   Diffusion data derived from CHEMKIN transport data file "tran.dat"
    #
    #                geom  L-J pot    L-J diam  dip mom   polaris    Zrot  comments
    AR                 0   136.500     3.330     0.000     0.000     0.000
    C                  0    71.400     3.298     0.000     0.000     0.000 
    C2                 1    97.530     3.621     0.000     1.760     4.000
    C2O                1   232.400     3.828     0.000     0.000     1.000
    CN2                1   232.400     3.828     0.000     0.000     1.000
    C2H                1   209.000     4.100     0.000     0.000     2.500
    C2H2               1   209.000     4.100     0.000     0.000     2.500
    C2H2OH             2   224.700     4.162     0.000     0.000     1.000
    C2H3               2   209.000     4.100     0.000     0.000     1.000
    C2H4               2   280.800     3.971     0.000     0.000     1.500
                              .
                              .
                              .
    O                  0    80.000     2.750     0.000     0.000     0.000
    O2                 1   107.400     3.458     0.000     1.600     3.800
    OH                 1    80.000     2.750     0.000     0.000     0.000
    END
    Conversion factors to SI units: deg K, m, (m^{3/2} J^{1/2}), m^{3}
                       1.0D0     1.0D-10   3.16227766017D-25   1.0D-30
    END

There is a five--line header which is read and ignored by `PPDIFF` and which is intended
solely for labelling and comments. The next line gives a brief header for each column of
data, and again this line is read and ignored by `PPCHEM`. The header lines are followed
by a block of data lines. Each data line contains eight items. The first item is the
species symbol and must contain a maximum of 16 characters, must not contain any spaces
and must not end with "`D`" or "`E`". The second item is the geometry index, which is an
integer having the value `0` for a monatomic molecule, `1` for a linear molecule and `2`
for a non--linear molecule. The next five items are real numbers. The first of these,
i.e. the third item in the data line, is the Lennard--Jones potential well depth
$$\varepsilon_{\alpha}/k_{B}$$ in degrees Kelvin, where $$k_{B}$$ is Boltzmann's
constant. The fourth item is the Lennard--Jones collision diameter $$\sigma_{\alpha}$$
in Ångstrom units (10$$^{-10}$$m). The fifth item is the molecular dipole moment
$$\bar{\mu}_{\alpha}$$ in Debye (m$$^{3/2}$$J$$^{1/2}$$). The sixth item is the
polarisability of the molecule $$\alpha_{\alpha}$$ in cubic Ångstrom units
(10$$^{-30}$$m$$^{3}$$). The seventh item is the rotational relaxation collision number
$$Z_{0,\alpha}^{\rm rot}$$ at a reference temperature of 298K and is dimensionless. The
eighth and final item is an optional comment having a maximum of eight characters. The
last data line is followed by a line containing only the keyword "`END`".

After the end of the block of data lines there is a conversion factor list. This
specifies the factors required to convert the values of $$\varepsilon_{\alpha}/k_{B}$$,
$$\sigma_{\alpha}$$, $$\bar{\mu}_{\alpha}$$ and $$\alpha_{\alpha}$$ into SI units. The
conversion factor list consists of a header line (which is ignored) followed by a line
containing four real numbers giving the values of the conversion factors. The file ends
with a line containing only the keyword "`END`".\
The collision database file has the fixed format:

    #
    #  Diffusion preprocessor ppdiff
    #
    #  Collision integral data: Monchick and Mason, J Chem Phys 35, 1676-1697, 1961
    #
    # -----------------------------------------------------------------------------
    #
    #  Omega(1,1)*
    #
            0.0       0.25     0.50     0.75     1.0      1.5      2.0      2.5
     0.1    4.0079    4.002    4.655    5.521    6.454    8.214    9.824   11.31
     0.2    3.13      3.164    3.355    3.721    4.198    5.230    6.255    7.16
     0.3    2.6494    2.657    2.770    3.002    3.319    4.054    4.785    5.483
             .
             .
             .
     75.0   0.54146   0.5415   0.5416   0.5416   0.5418   0.5421   0.5424   0.5429
     100.0  0.51803   0.5181   0.5182   0.5184   0.5184   0.5185   0.5186   0.5187
    #
    #  Omega(2,2)*
    #
            0.0       0.25     0.50     0.75     1.0      1.5      2.0      2.5
     0.1    4.1005    4.266    4.833    5.742    6.729    8.624   10.34    11.89
     0.2    3.2626    3.305    3.516    3.914    4.433    5.570    6.637    7.618
     0.3    2.8399    2.836    2.936    3.168    3.511    4.329    5.126    5.874
             .
             .
             .
     75.0   0.61397   0.6141   0.6143   0.6145   0.6147   0.6148   0.6148   0.6147
     100.0  0.58870   0.5889   0.5894   0.5900   0.5903   0.5901   0.5895   0.5885
    #
    #  A*
    #
             0.0      0.25     0.5      0.75     1.0      1.5      2.0      2.5
     0.0     1.0065   1.084    1.084    1.084    1.084    1.084    1.084    1.084
     0.1     1.0231   1.066    1.038    1.040    1.043    1.050    1.052    1.051
     0.2     1.0424   1.045    1.048    1.052    1.056    1.065    1.066    1.064
     0.3     1.0719   1.067    1.060    1.055    1.058    1.068    1.071    1.071
             .
             .
             .
     75.0    1.1339   1.134    1.134    1.135    1.135    1.134    1.134    1.132
     100.0   1.1364   1.137    1.137    1.138    1.139    1.138    1.137    1.135
     10000.0 1.14187  1.14187  1.14187  1.14187  1.14187  1.14187  1.14187  1.14187
    #
    #  B*
    #
             0.0      0.25     0.5      0.75     1.0      1.5      2.0      2.5
     0.0     1.1852   1.2963   1.2963   1.2963   1.2963   1.2963   1.2963   1.2963
     0.1     1.1960   1.216    1.237    1.269    1.285    1.290    1.297    1.294
     0.2     1.2451   1.257    1.340    1.389    1.366    1.327    1.314    1.278
     0.3     1.2900   1.294    1.272    1.258    1.262    1.282    1.290    1.299
             .
             .
             .
     75.0    1.0947   1.095    1.094    1.094    1.093    1.093    1.094    1.095
     100.0   1.0957   1.095    1.094    1.093    1.092    1.093    1.093    1.094
     10000.0 1.10185  1.10185  1.10185  1.10185  1.10185  1.10185  1.10185  1.10185
    #
    #  C*
    #
            0.0       0.25     0.5      0.75     1.0      1.5      2.0      2.5
     0.0    0.8889    0.77778  0.77778  0.77778  0.77778  0.77778  0.77778  0.77778
     0.1    0.88575   0.8988   0.8378   0.8029   0.7876   0.7805   0.7799   0.7801
     0.2    0.87268   0.8692   0.8647   0.8479   0.8237   0.7975   0.7881   0.7774
     0.3    0.85182   0.8525   0.8386   0.8198   0.8054   0.7903   0.7839   0.7820
             .
             .
             .
     75.0   0.94881   0.9488   0.9459   0.9490   0.9487   0.9482   0.9476   0.9468
     100.0  0.94863   0.9487   0.9489   0.9491   0.9493   0.9491   0.9483   0.9476
     10000.0 0.94444  0.94444  0.94444  0.94444  0.94444  0.94444  0.94444  0.94444
    #
    End of file

The first five lines form a header which is ignored, as is the next line which is a
separator. There are five data tables, containing data for the collision integrals
$$\Omega_{\alpha\beta}^{(1,1)*}$$ and $$\Omega_{\alpha\beta}^{(2,2)*}$$ followed by the
collision integral ratios

$$
A_{\alpha\beta}^{*} = \frac{\Omega_{\alpha\beta}^{(2,2)*}}{\Omega_{\alpha\beta}^{(1,1)*}}
;\hspace{10mm}
B_{\alpha\beta}^{*} =
\frac{5\Omega_{\alpha\beta}^{(1,2)*}-4\Omega_{\alpha\beta}^{(1,3)*}}
{\Omega_{\alpha\beta}^{(1,1)*}}
;\hspace{10mm}
C_{\alpha\beta}^{*} = \frac{\Omega_{\alpha\beta}^{(1,2)*}}{\Omega_{\alpha\beta}^{(1,1)*}}.
\tag{169}
$$
{: #equation-169}

Each of these five quantities is a function of reduced temperature
$$T_{\alpha\beta}^{*}$$ and reduced dipole moment $$\delta_{\alpha\beta}^{*}$$. Each
data table begins with a three--line header which is ignored. The top line of each table
contains the value of $$\delta_{\alpha\beta}^{*}$$ corresponding to each column of data.
For the remainder of the table, the first column contains the value of
$$T_{\alpha\beta}^{*}$$ corresponding to that row, and the rest of the columns contain
the collision integral data values indexed on $$T_{\alpha\beta}^{*}$$ and
$$\delta_{\alpha\beta}^{*}$$. The file ends with a comment line and an end--of--file
line.

### 8.4.1. Molecular transport coefficients
{: #molecular-transport-coefficients}

The viscosity $$\mu_{\alpha}$$, thermal conductivity $$\lambda_{\alpha}$$, binary
diffusion coefficients $$D_{\alpha\beta}$$ and thermal diffusion ratios
$$\hat{\theta}_{\alpha\beta}^{(T)}$$ are evaluated using formulae obtained from rigorous
kinetic theory
[[10]({{ '/documentation/user-guide/references/' | relative_url }}#reference-10), [38]({{ '/documentation/user-guide/references/' | relative_url }}#reference-38)].
The approach involves finding a a solution to the Boltzmann equation for a distribution
of molecular velocity that is perturbed away from equilibrium by macroscopic gradients
of velocity, temperature and species concentration. The solution for the first--order
perturbation may be written as a series in Sonine polynomials, and expressions for the
transport coefficients and the fluxes of mass, momentum and energy may be derived.\
The viscosity for species $$\alpha$$ is given by
[[38]({{ '/documentation/user-guide/references/' | relative_url }}#reference-38)]

$$
\mu_{\alpha} = \frac{5}{16}\frac{\sqrt{\pi m_{\alpha}k_{B}T}}
{\pi\sigma_{\alpha}^{2}\Omega_{\alpha\alpha}^{(2,2)*}}
\tag{170}
$$
{: #equation-170}

where $$m_{\alpha}$$ is the molecular mass of species $$\alpha$$ and is given by
$$m_{\alpha} = W_{\alpha}/{\cal A}$$ where $${\cal A}$$ is Avogadro's number. The
collision integral
$$\Omega_{\alpha\alpha}^{(2,2)*}(T_{\alpha}^{*},\delta_{\alpha}^{*})$$ acts to modify
the collision cross--section $$\pi\sigma_{\alpha}^{2}$$ in order to account for
intermolecular forces, and is a function of reduced temperature and reduced dipole
moment defined as

$$
T_{\alpha}^{*} = \frac{k_{B}T}{\varepsilon_{\alpha}};\hspace{10mm}
\delta_{\alpha}^{*} = \frac{1}{2}\frac{\bar{\mu}_{\alpha}^{2}}
{\varepsilon_{\alpha}\sigma_{\alpha}^{3}}
\tag{171}
$$
{: #equation-171}

Quantities stored in the diffusion data file are used to evaluate
$$\delta_{\alpha}^{*}$$, and for a given temperature also to evaluate
$$T_{\alpha}^{*}$$. The value of $$\Omega_{\alpha\alpha}^{(2,2)*}$$ is then obtained by
cubic interpolation of the corresponding table in the collision data file. The viscosity
is evaluated from
([170]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-170))
over a range of temperatures, and a logarithmic polynomial fit of viscosity as a
function of temperature
([40]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-40))
is obtained using a least--squares approach with singular value decomposition.\
The thermal conductivity for species $$\alpha$$ is related to the viscosity by the
expression
[[39]({{ '/documentation/user-guide/references/' | relative_url }}#reference-39)]

$$
\lambda_{\alpha} = \frac{\mu_{\alpha}}{W_{\alpha}}
\left(
 f^{\rm trans}\bar{C}_{v\alpha}^{\rm trans}
+f^{\rm rot}\bar{C}_{v\alpha}^{\rm rot}
+f^{\rm vib}\bar{C}_{v\alpha}^{\rm vib}
\right)
\tag{172}
$$
{: #equation-172}

where the superscripts indicate the translational, rotational and vibrational
contributions, and

$$
\begin{aligned}
f^{\rm trans} &=  \frac{5}{2}
\left(1-\frac{2}{\pi}\frac{\bar{C}_{v\alpha}^{\rm rot}}
{\bar{C}_{v\alpha}^{\rm trans}}
\frac{A}{B}\right) \\
f^{\rm rot} &=  \frac{\rho D_{\alpha\alpha}}{\mu_{\alpha}}
\left(1+\frac{2}{\pi}\frac{A}{B}\right) \\
f^{\rm vib} &=  \frac{\rho D_{\alpha\alpha}}{\mu_{\alpha}}
\end{aligned}
\tag{173}
$$
{: #equation-173}

with

$$
\begin{aligned}
A &=  \frac{5}{2} - \frac{\rho D_{\alpha\alpha}}{\mu_{\alpha}} \\
B &=  Z_{\alpha}^{\rm rot}
+ \frac{2}{\pi}\left(\frac{5}{3}\frac{\bar{C}_{v\alpha}^{\rm rot}}{R^{0}}
+ \frac{\rho D_{\alpha\alpha}}{\mu_{\alpha}}\right)
\end{aligned}
\tag{174}
$$
{: #equation-174}

The self--diffusion coefficient $$D_{\alpha\alpha}$$ is given by

$$
D_{\alpha\alpha} = \frac{3}{16}\frac{\sqrt{2\pi k_{B}^{3}T^{3}/m_{\alpha}}}
{p\pi\sigma_{\alpha}^{2}\Omega_{\alpha\alpha}^{(1,1)*}}
\tag{175}
$$
{: #equation-175}

and this may be combined with the formula for the viscosity
([170]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-170))
to yield

$$
\frac{\rho D_{\alpha\alpha}}{\mu_{\alpha}} = \frac{3}{5}\sqrt{2}
\frac{\Omega_{\alpha\alpha}^{(2,2)*}}{\Omega_{\alpha\alpha}^{(1,1)*}}
= \frac{3}{5}\sqrt{2}A_{\alpha\beta}^{*}(T_{\alpha}^{*},\delta_{\alpha}^{*})
\tag{176}
$$
{: #equation-176}

The rotational relaxation collision number $$Z_{\alpha}^{\rm rot}$$ is obtained from
[[40]({{ '/documentation/user-guide/references/' | relative_url }}#reference-40)]

$$
Z_{\alpha}^{\rm rot} = Z_{0,\alpha}^{\rm rot}\frac{F(T_{0})}{F(T)}
\tag{177}
$$
{: #equation-177}

where

$$
F(T) = 1 + \frac{\pi^{3/2}}{2}\left(\frac{\varepsilon}{k_{B}T}\right)^{1/2}
+ \left(\frac{\pi^{2}}{4}+2\right)\left(\frac{\varepsilon}{k_{B}T}\right)
+ \pi^{3/2}\left(\frac{\varepsilon}{k_{B}T}\right)^{3/2}
\tag{178}
$$
{: #equation-178}

and the reference temperature $$T_{0}$$ is taken as 298K. For a monatomic molecule the
contributions to $$\bar{C}_{v\alpha}$$ are

$$
\bar{C}_{v\alpha}^{\rm trans} = \frac{3}{2}R^{0};\hspace{10mm}
\bar{C}_{v\alpha}^{\rm rot} = 0;\hspace{10mm}
\bar{C}_{v\alpha}^{\rm vib} = 0
\tag{179}
$$
{: #equation-179}

and $$f^{\rm trans}$$ = 5/2. For a linear molecule

$$
\bar{C}_{v\alpha}^{\rm trans} = \frac{3}{2}R^{0};\hspace{10mm}
\bar{C}_{v\alpha}^{\rm rot} = R^{0};\hspace{10mm}
\bar{C}_{v\alpha}^{\rm vib} = \bar{C}_{v\alpha}(T) - \frac{5}{2}R^{0}
\tag{180}
$$
{: #equation-180}

and for a non--linear molecule

$$
\bar{C}_{v\alpha}^{\rm trans} = \frac{3}{2}R^{0};\hspace{10mm}
\bar{C}_{v\alpha}^{\rm rot} = \frac{3}{2}R^{0};\hspace{10mm}
\bar{C}_{v\alpha}^{\rm vib} = \bar{C}_{v\alpha}(T) -3R^{0}
\tag{181}
$$
{: #equation-181}

Note that $$\bar{C}_{v\alpha}(T) = \bar{C}_{p\alpha}(T) - R^{0}$$ and
$$\bar{C}_{p\alpha}(T)$$ is obtained using a standard polynomial
([17]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-17)).
Evaluation of the thermal conductivity begins by using the geometry index stored in the
diffusion data file to ascertain the geometry of the molecule and hence to determine the
relevant translational, rotational and vibrational contributions to
$$\bar{C}_{v\alpha}$$. For a monatomic molecule no further data is required. For
non--monatomic molecules, quantities from the diffusion data file are used to evaluate
the coefficients of $$F(T)$$ and hence find $$Z_{\alpha}^{\rm rot}$$, and also to
evaluate $$T_{\alpha}^{*}$$ and $$\delta_{\alpha}^{*}$$. The value of $$A^{*}$$ is
obtained by cubic interpolation of the relevant table in the collision data file. The
thermal conductivity is evaluated from
([172]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-172))
over a range of temperatures and a logarithmic polynomial fit
([40]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-40))
is carried out in the same manner as for the viscosity.\
The binary diffusion coefficient for species $$\alpha$$ and $$\beta$$ is given by
[[38]({{ '/documentation/user-guide/references/' | relative_url }}#reference-38)]

$$
D_{\alpha\beta} = \frac{3}{16}\frac{\sqrt{2\pi k_{B}^{3}T^{3}/m_{\alpha\beta}}}
{p\pi\sigma_{\alpha\beta}^{2}\Omega_{\alpha\beta}^{(1,1)*}}
\tag{182}
$$
{: #equation-182}

where the reduced mass is defined as

$$
m_{\alpha\beta} = \frac{m_{\alpha}m_{\beta}}{m_{\alpha}+m_{\beta}}
\tag{183}
$$
{: #equation-183}

The collision integral $$\Omega_{\alpha\beta}^{(1,1)*}$$ is a function of reduced
temperature and reduced dipole moment

$$
T_{\alpha\beta}^{*} = \frac{k_{B}T}{\varepsilon_{\alpha\beta}};\hspace{10mm}
\delta_{\alpha\beta}^{*} = \frac{1}{2}
\bar{\mu}_{\alpha}^{*}
\bar{\mu}_{\beta}^{*}
\tag{184}
$$
{: #equation-184}

in which the reduced molecular dipole moment is

$$
\bar{\mu}_{\alpha}^{*} = \frac{\bar{\mu}_{\alpha}}
{\sqrt{\varepsilon_{\alpha}\sigma_{\alpha}^{3}}}
\tag{185}
$$
{: #equation-185}

A polar molecule has a non--zero value of $$\bar{\mu}_{\alpha}$$, whereas a non--polar
molecule has $$\bar{\mu}_{\alpha} = 0$$. If a binary collision involves either two polar
molecules or two non--polar molecules, then the reduced collision diameter
$$\sigma_{\alpha\beta}$$ and the reduced Lennard--Jones potential well depth
$$\varepsilon_{\alpha\beta}/k_{B}$$ are given by

$$
\sigma_{\alpha\beta} = \frac{1}{2}\left(\sigma_{\alpha}+\sigma_{\beta}\right)
;\hspace{10mm}
\frac{\varepsilon_{\alpha\beta}}{k_{B}}
= \sqrt{\frac{\varepsilon_{\alpha}}{k_{B}}\frac{\varepsilon_{\beta}}{k_{B}}}
\tag{186}
$$
{: #equation-186}

By contrast, if a binary collision involves one polar and one non--polar molecule, then
these quantities are given instead by

$$
\sigma_{\alpha\beta} = \frac{1}{2}\left(\sigma_{\alpha}+\sigma_{\beta}\right)
\xi^{-1/6};\hspace{10mm}
\frac{\varepsilon_{\alpha\beta}}{k_{B}}
= \sqrt{\frac{\varepsilon_{\alpha}}{k_{B}}\frac{\varepsilon_{\beta}}{k_{B}}}
\xi^{2}
\tag{187}
$$
{: #equation-187}

in which

$$
\xi = 1 + \frac{1}{4}\alpha_{n}^{*}\bar{\mu}_{p}^{*}
\sqrt{\frac{\varepsilon_{p}}{k_{B}}\frac{k_{B}}{\varepsilon_{n}}}
\tag{188}
$$
{: #equation-188}

where the subscripts $$p$$ and $$n$$ respectively denote the polar and non--polar
molecular species, and the reduced polarisability of the non--polar molecule is defined
as

$$
\alpha_{n}^{*} = \frac{\alpha_{n}}{\sigma_{n}^{3}}
\tag{189}
$$
{: #equation-189}

To evaluate the binary diffusion coefficients, the first step is to use the dipole
moments stored in the diffusion data file to identify polar and non--polar molecules.
Then further diffusion data is used to calculate $$\sigma_{\alpha\beta}$$ together with
$$\varepsilon_{\alpha\beta}$$, and hence also $$T_{\alpha\beta}^{*}$$ and
$$\delta_{\alpha\beta}^{*}$$. The collision integral $$\Omega_{\alpha\beta}^{(1,1)*}$$
is found by cubic interpolation of the corresponding table in the collision data file.
The binary diffusion coefficient is calculated from
([182]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-182))
for a range of temperature values, and a logarithmic polynomial fit is obtained
according to
([40]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-40)).\
The binary thermal diffusion factor for each pair of species is expressed in terms of
collision integral ratios according to
[[37]({{ '/documentation/user-guide/references/' | relative_url }}#reference-37)]

$$
\hat{\theta}_{\alpha\beta}^{(T)} =
\frac{15}{2}c_{\alpha\beta}\frac{\left(2A_{\alpha\beta}^{*}+5\right)
\left(6C_{\alpha\beta}^{*}-5\right)}
{A_{\alpha\beta}^{*}
\left(16A_{\alpha\beta}^{*}-12B_{\alpha\beta}^{*}+55\right)}
\frac{W_{\beta}-W_{\alpha}}{W_{\beta}+W_{\alpha}}
\tag{190}
$$
{: #equation-190}

Here, the collision integral ratios $$A_{\alpha\beta}^{*}$$, $$B_{\alpha\beta}^{*}$$ and
$$C_{\alpha\beta}^{*}$$ are given in
([169]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-169))
and are all functions of the reduced temperature $$T_{\alpha\beta}^{*}$$ and reduced
dipole moment $$\delta_{\alpha\beta}^{*}$$ as defined in
([184]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-184)).
The factor $$c_{\alpha\beta}$$ is an adjustable constant with a recommended value of 1/2
[[39]({{ '/documentation/user-guide/references/' | relative_url }}#reference-39)]. As
with the binary diffusion coefficients, the evaluation of the thermal diffusion factors
depends on whether the molecules are polar or non--polar, and the same procedure is
followed to calculate $$T_{\alpha\beta}^{*}$$ and $$\delta_{\alpha\beta}^{*}$$ using
data extracted from the diffusion data file. The collision integral ratios are obtained
by cubic interpolation of the relevant tables in the collision data file. The thermal
diffusion factors are found using
([190]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-190))
for a range of temperatures, and a polynomial fit is carried out according to
([41]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-41)).
Note that
([190]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#equation-190))
indicates that the thermal diffusion factor is antisymmetric, i.e.
$$\hat{\theta}_{\beta\alpha}^{(T)} = -\hat{\theta}_{\alpha\beta}^{(T)}$$ and hence care
must be taken to ensure correct ordering of the subscripts to match the combination rule
([47]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-47)).

## 8.5. Molecular Transport Polynomial Pre–Processor
{: #molecular-transport-polynomial-preprocessor-ppdfit}

The polynomials representing the temperature dependence of the viscosity, thermal
conductivity and binary diffusion coefficients are described in sec.2.3.2 and are
obtained in logarithmic form
([40]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-40))
using the molecular transport pre--processor `PPDIFF` (see sec.6.1). The logarithmic
form can be computationally expensive for large numbers of species, and it is more
convenient to use the polynomial form
([48]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-48)).
The relevant polynomial coefficients $$\hat{a}_{\alpha,j}$$, $$\hat{b}_{\alpha,j}$$ and
$$\hat{d}_{\alpha\beta,j}$$ are obtained using the molecular transport polynomial
pre--processor `PPDFIT`.

The polynomial coefficients are found by re--fitting the data produced by the
logarithmic polynomials
([40]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-40))
using the alternative form
([48]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-48)).
The degree $$\hat{J}$$ of the re--fitted polynomials is equal to 5 compared to $$J$$ = 4
for the logarithmic form. The re--fitted polynomial coefficients are computed using a
least--squares procedure with SVD. The maximum deviation from the logarithmic
polynomials is around 1% for all chemical species over the temperature range of
interest, and is considerably smaller for most species and most temperatures. Note that
the polynomial fit for the thermal diffusion factor
([41]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#equation-41))
remains unchanged.

The pre--processor `PPDFIT` reads the molecular transport data file as already produced
by the molecular transport pre--processor `PPDIFF`. On input to `PPDFIT` this file has
the fixed filename `diff.dif`. The output file from `PPDFIT` has the fixed filename
`diffit.dat`. After renaming as `diff.dat` this file is ready to be used by the `HAMISH`
code.

## 8.6. Radiation Data Pre–Processor
{: #radiation-data-preprocessor-ppradn}

The data required to represent radiation heat transfer according to the approach
described in
sec.[2.4]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}#SEC:RADCAL)
is most easily produced using a radiation data pre--processor program named `PPRADN`.
The program requires two input files: a species data file and a radiation database file.
The species data file has the fixed filename `spec.spc` and is identical to the species
data file required by `PPTHRM` and `PPDIFF`. The radiation database file is stored in
the subdirectory `radndata` and has the fixed filename `radiation.dat`. The relevant
species data file must be copied across before `PPRADN` is run. The radiation database
file contains data for several radiating species and is unaffected by the choice of
reaction mechanism.\
The format of the radiation database file is:

     *****************************
     *                           *
     *  Radiation data file      *
     *                           *
     *****************************
    CH4                                                                            1
        6                                                                          2
      1.017015D-04  -7.947321D-08   4.342446D-12   1.048611D-14   -2.287861D-18    3
      0.0D0                                                                        4
    CO2                                                                            1
        6                                                                          2
      3.24420D-04    7.537513D-07  -1.535140D-09   9.487940D-13   -2.509259D-16    3
      2.447995D-20                                                                 4
    H2O                                                                            1
        6                                                                          2
      6.869480D-04  -1.523490D-06   1.417848D-09  -6.620996D-13    1.524150D-16    3
     -1.373456D-20                                                                 4
    CO                                                                             1
        6                                                                          2
      1.565360D-05   1.483914D-07  -2.656035D-10   1.687980D-13   -4.674473D-17    3
      4.767887D-21                                                                 4
     END                                                                           1
    End of file

## 8.7. Chemistry Pre–Processor
{: #chemistry-preprocessor-ppchkn}

Chemical reaction data is often provided using the `CHEMKIN` file format
[[41]({{ '/documentation/user-guide/references/' | relative_url }}#reference-41)]. The
pre--processor program `PPCHKN` is able to read input files written in `CHEMKIN` format
and to produce a chemical data file in the format required for `HAMISH`, as described in
sec.[8.1]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#secPPCHEM)
above. The input required for `PPCHKN` is a chemical reaction mechanism file in
`CHEMKIN` format with the fixed filename `chem.chk`. A thermochemical data file in
`CHEMKIN` format may be required also, but this is optional and depends on the manner in
which thermochemical data is specified using `CHEMKIN` (see
[[41]({{ '/documentation/user-guide/references/' | relative_url }}#reference-41)]). The
thermochemical data file has the fixed filename `thermo.dat`. The thermochenical
database file `thermochem.dat` stored in subdirectory `thermodata` may be used as a
default source of thermochemical data.

The output from `PPCHKN` consists of the chemical data file `chem.chm` in the correct
format to be read by `HAMISH` using the fixed filename `chem.dat`, together with the
species file `spec.spc`, the reaction mechanism file `mech.mec` and the thermochemical
data file `thrm.thr`, all in the `HAMISH` format. There is also a report file named
`rept.rpt`.

It should be noted that not all of the reaction rate options available in `CHEMKIN` are
implemented in `PPCHKN`.

## 8.8. Molecular Transport Pre–Processor
{: #molecular-transport-preprocessor-ppduck}

Molecular transport data is often provided using the relevant `CHEMKIN` file format
[[42]({{ '/documentation/user-guide/references/' | relative_url }}#reference-42)]. The
pre--processor program `PPDUCK` is able to read an input file written in this `CHEMKIN`
format and to produce a molecular transport data file in the format required for
`HAMISH`, as described in
sec.[8.4]({{ '/documentation/user-guide/pre-processors/' | relative_url }}#secPPDIFF)
above. The input required for `PPDUCK` is a species file `spec.spc` and a thermochemical
data file `thrm.thr`, both in `HAMISH` format, together with the diffusion database file
`diffusion.dat` and the collision database file `collision.dat`, both stored in
subdirectory `diffdata`. A transport data file `tran.trn` in `CHEMKIN` format may be
required also. This file is optional and allows transport data for any species to be
specified independently of the diffusion database file.

The output from `PPDUCK` consists of the diffusion data file `diff.dif` in the correct
format to be read by `HAMISH` using the fixed filename `diff.dat`.

## 8.9. Pre–Processing Scripts
{: #preprocessing-scripts}

A set of scripts is provided to simplify the use of the pre--processing programs. There
are all stored in the directory ppchem and are designed to be used from that directory.

### 8.9.1. 
{: #ppchem}

This script creates all of the chemistry, diffusion and radiation data files required by
`HAMISH`. It is invoked using the command `./PPchem mech_name` where `mech_name` is the
name of the chemical reaction mechanism. The script runs the programs `ppthrm`,
`ppchem`, `pphfit`, `ppdiff`, `ppdfit` and `ppradn` in sequence.

### 8.9.2. 
{: #ppchkn}

This script creates the chemistry file required by `HAMISH` using `CHEMKIN` format input
files. It is invoked using the command `./PPchkn mech_name` where `mech_name` is the
name of the chemical reaction mechanism. The script runs the programs `ppchkn` and
`pphfit`.

### 8.9.3. 
{: #ppduck}

This script creates the diffusion file required by `HAMISH` using `CHEMKIN` format input
files. It is invoked using the command `./PPdiff mech_name` where `mech_name` is the
name of the chemical reaction mechanism. The script runs the programs `ppdiff` and
`ppdfit`.

### 8.9.4. 
{: #ppradn}

This script creates the radiation file required by `HAMISH`. It is invoked using the
command `./PPradn mech_name` where `mech_name` is the name of the chemical reaction
mechanism. The script runs the program `ppradn`.

## 8.10. Morphing Tool
{: #morphing-tool-hamorf}

Often it is convenient to be able to change the number of processors that are being used
for a run of the `HAMISH` code. The morphing tool `HAMORF` allows a set of dump files
produced using a certain number of processors to be converted into a new set of dump
files using a different number of processors. Each new dump file is constructed to be
compatible with the parallel load--balancing algorithm used by the `HAMISH` code (see
sec.3.8). The tool requires a control file named `morcon.dat` which has the format:

    #
    #  data file for HAMORF: morphing tool for hamish
    #
    #
    #
    #   no of processors; input, output
         4     8
    #   data file formats: input, output: 0=unformatted, 1=formatted
         1     1
    #
    # end of file

The first five lines form a header which is read and ignored by the `HAMORF` tool. The
next line is a header for the following data line which specifies the number of
processors on input and the number of processors on output. Both values must be
integers. Then there is a header line for the following data line which specifies the
input and output dump file formats, with `0` indicating an unformatted file and `1`
indicating a formatted file. The control file is ended by a comment line and an
end--of--file line. The `HAMORF` tool expects the input dump files to named in
accordance with the format specified in sec.7.2, i.e. `dmpiXXXXXXY.dat` where `XXXXXX`
is the rank index of the corresponding processor and `Y` is equal to zero. The output
dump files are named as `dmpoXXXXXXY.dat` where `XXXXXX` is the rank index of the
corresponding processor and `Y` is equal to zero. These files must be renamed (back to
`dmpiXXXXXXY.dat`) before restarting the `HAMISH` code on the new set of processors.

## 8.11. Visualisation Tool
{: #visualisation-tool-toview}

The results produced by the `HAMISH` code can be visualised using any suitable graphics
package. A convenient choice is the open--source software ParaView (Kitware Inc.,
`www.paraview.org`), which uses the Visualisation Toolkit (VTK) format for graphical
data input. Translation of `HAMISH` results files into VTK--specified XML parallel
`UnstructuredGrid` format is carried out by the visualisation tool `TOVIEW`. The
`HAMISH` results files are written one per processor and one per chosen time--step
interval (see sec.7.2), and are named `resoXXXXXXYYYY.res` where `XXXXXX` is the
processor rank index and `YYYY` is a sequence number starting from `0000`. If `HDF5` is
in operation there is one results file for all processors with file name `resoYYYY.h5`
where `YYYY` is the sequence number, and the `HDF5`--compatible version of `TOVIEW` must
be used. The `TOVIEW` tool requires a control file with the fixed filename
`contview.dat`. The format of this control file is:

    #
    #  toview control file
    #
    #
    #
    Results file input format (0/1=un/formatted)
      1

    Results file sequence number
      1

    End of file

The first five lines are read and ignored as a header. There is a header line for the
following data line which specifies the data format for the results files that will form
the input to `TOVIEW`. This can be set to `0` for unformatted input or `1` for formatted
input. There is a blank line, followed by a header line for the following data line
which specifies the sequence number for the results files to be translated. The output
from `TOVIEW` consists of a set of VTK files with the filename format
`viewXXXXXXYYYY.vtu` where `XXXXXX` is the processor rank index and `YYYY` is the
sequence number, together with a single parallel file named `pviewYYYY.pvtu` where
`YYYY` is the sequence number. These files are ready for direct input into ParaView.


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/running-the-code/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/acknowledgements/' | relative_url }})
