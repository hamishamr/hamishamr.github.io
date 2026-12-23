---
title: "Spatial Discretisation \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/spatial-discretisation/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 3. Spatial Discretisation
{: #spatial-discretisation}

* Contents
{:toc}

{% include reconstruction-schemes.md %}

## 3.1. General
{: #general}

Spatial discretisation is handled using a distributed octree approach
[[24]({{ '/documentation/user-guide/references/' | relative_url }}#reference-24)] which
is designed to scale to arbitrarily large meshes. The spatial mesh consists entirely of
cubic cells. The mesh is adaptive and may be refined locally by splitting any cell of
side $$2h$$ into eight identical cubic sub--cells each of side $$h$$. Alternatively, the
mesh may be derefined locally by grouping eight adjacent cells each of side $$h$$ into a
single cubic cell of side $$2h$$. Indexing of cells within the mesh is handled using
Morton coding
[[25]({{ '/documentation/user-guide/references/' | relative_url }}#reference-25)], which
provides a unique mapping from three--dimensional physical space onto a one--dimensional
computational space. Morton codes are stored globally in ascending order, and there is
exactly one Morton code for every cell in the mesh. The list of Morton codes is not
necessarily contiguous. Searching for individual cells within the mesh is carried out
using an octree data structure. The mesh is distributed in parallel across the available
processors by assigning a unique range of Morton codes -- and hence a unique set of
cells -- to each processor. The corresponding global octree is also distributed across
the processors. Parallel load--balancing is achieved by redistributing Morton codes (and
the octree) between the processors as required.

## 3.2. A Cell
{: #a-cell}

A cell is a cubic subdivison of physical space of side $$h$$ and volume $$h^{3}$$, and
also corresponds logically to a data structure which stores all of the associated
physical and numerical properties. This includes the set of conserved variables
$$\{\rho, \rho u, \rho v, \rho w, \rho E, \rho Y_{\alpha}\}$$ stored as cell--average
values, together with the set of cell indices describing the local discretisation
stencil.

## 3.3. Morton Coding
{: #morton-coding}

Each cell in the mesh is identified globally by a unique binary code according to the
scheme devised by Morton
[[25]({{ '/documentation/user-guide/references/' | relative_url }}#reference-25)]. The
Morton code is made up of a string of octal numbers, together with a single integer
which specifies the level of the cell within the mesh. An example is given in Table 1,
which shows a Morton code containing 18 octal numbers and a 6-bit level code $$L$$. The
value of $$L$$ indicates how many octal numbers are required to identify the cell,
counting from the left--hand end of the Morton code as shown.

**Table 1. Example of a Morton code**

| Interleaved coordinate bits | Level bits |
| --- | --- |
| `010 001 001 011 010 000 010 001 001 011 010 000 001 001 011 010 000 000` | `000100` |

The Morton code has several useful properties. Firstly, it provides a convenient
encoding of the integer coordinates of each cell in the $$x$$-$$y$$-$$z$$ physical
space. To obtain the cell coordinates from the Morton code, the first binary digit of
each octal number from the left--hand end up to $$L$$ is extracted in turn to form a bit
string. This procedure is repeated with the second digit of each octal number, and again
with the third digit. The three bit strings, each taken with the highest--valued bit on
the left, form integers which correspond respectively to the $$x$$, $$y$$ and $$z$$
coordinates of the cell. The coordinates are expressed in units of the cell side $$h$$
at the current level $$L$$, and specify the location of the bottom--left--lowest corner
of the cell, relative to an origin at the bottom--left--lowest corner of the entire
computational domain. The procedure can be reversed in a straightforward manner to
construct the cell Morton code from the cell coordinates.

Secondly, the Morton codes form a sequence defining a path in physical space through all
of the cells in the mesh, such that all cells are visited exactly once. The order in
which the cells are visited is called Morton ordering or Z-ordering. In each group of
eight cells, each cell is visited starting with the cell having the lowest
$$x$$-$$y$$-$$z$$ coordinates, moving first in the $$x$$-direction, then in the
$$y$$-direction and then in the $$z$$-direction, returning to the lowest value of the
previous coordinates each time the direction is changed. This procedure essentially
defines a space--filling curve, and allows all cells to be indexed in one dimension
irrespective of their size or location in physical space.

Finally, the octal numbers in the Morton code taken from the left--hand end up to the
level $$L$$ may be interpreted as a set of instructions giving the path through the
octree from the root to the specified cell. This allows for rapid searching of the
octree, for example to find the index of a cell whose integer coordinates are known. It
means also that the octree and the list of Morton codes are effectively interchangeable,
and one may be generated from the other.

In the `HAMISH` code, the Morton codes are made up as shown in Table 1, with each Morton
code containing 18 octal numbers together with a level code of six binary digits. Each
Morton code is stored in an ordered pair of 32--bit signed integers, with 10 octal
numbers stored in the lower integer and the remaining 8 octal numbers plus the level
code stored in the upper integer.

## 3.4. The Octree
{: #the-octree}

The octree data structure provides a natural means of managing the three--dimensional
spatial mesh. The root of the tree corresponds to an all-encompassing Big Cube which is
assigned the level 0. In practice the Big Cube is taken to be just large enough to span
the largest dimension of the computational domain. Then level 1 corresponds to the eight
smaller cubes which are obtained by equal subdivision of the Big Cube. Further levels
follow in the obvious manner, with each new subdivision creating exactly eight new cubes
and exactly eight new branches of the tree. In two spatial dimensions a quadtree
structure is sufficient to manage the four branches that arise with each subdivision,
and in one dimension a binary tree can be used. Every branch of the tree starts either
at the root or at a branchpoint, and it may end either at another branchpoint or at a
leaf. A branch ending in a leaf is called a twig, and each leaf is associated uniquely
with a single cell of the spatial mesh.

The octree is distributed in parallel over all the processors. Every processor has its
own copy of the root, together with just enough of the global octree to connect it with
its own portion of the mesh. Branches which lead to parts of the octree which are
located on a different processor are flagged as remote and are not handled locally.

The octree is stored as a set of branchpoints, each of which contains the address of its
parent together with eight branch descriptors, Each branch descriptor contains an
attribute and an address. The branch attributes are:

-    "U" for Unset. The branch has been created but does not yet point to anything. The
    address is null.

-    "N" for a Normal branchpoint. The address is the index of the next branchpoint in
    the octree.

-    "O" for a branch that leads Out of the computational domain. The address is null.

-    "P" for a branch that leads to a remote Parallel processor. The address is null.

-    "T" for a Twig. The address is the index of a cell.

The logical structure of a branchpoint in the octree is shown in Table 2.

**Table 2. Structure of a branchpoint in the octree**

| `N` | `N` | `N` | `N` | `N` | `N` | `N` | `N` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` |
{: #table-2 .table .table-bordered .table-sm .text-center .w-auto .mx-auto }

The octree is implemented in the `HAMISH` code as a pair of arrays whose common index is
a unique identifier for a branchpoint. There is a two--dimensional integer array
containing the indices of the eight children, and a two--dimensional character array
containing the attributes of the eight children.

## 3.5. Partition Interval Table
{: #partition-interval-table}

The only global information held by every processor is the Partition Interval Table
(PIT), which contains the highest Morton code stored on each processor. The PIT acts as
a global address space for parallel data transfers, and is updated dynamically during
parallel load--balancing operations.

## 3.6. Adaptive Mesh Refinement
{: #adaptive-mesh-refinement}

Each cell in the mesh may be refined according to any suitable set of criteria which may
be based (for example) on some measure of the local length scale of the solution.
Refinement is effected by subdividing a cubic cell of side $$h$$ into eight new cubic
cells each with side $$h/2$$. The opposite operation of derefinement is effected when
all eight children of a single parent cell are found to satisfy a suitable set of
derefinement criteria. The eight child cells of side $$h/2$$ are eliminated and replaced
by a single cell of side $$h$$.

Evaluation of the refinement and derefinement criteria produces a list of cells which
are candidates for refinement and a separate list of cells which are candidates for
derefinement. On entry to the adaptive mesh refinement procedure, the only physical data
stored in each cell is the vector of conserved variables.

Derefinement is handled first in order to reduce peaks in memory usage. Cells marked for
derefinement are checked to ensure that they form groups of eight (octets) that are all
children of a single parent cell. Cells not meeting this requirement are removed from
the derefinement list. For the remaining cells in the list, derefinement is enacted by
first reducing the level of the lowest Morton code in the octant by one. The
corresponding cell is marked as a derefined parent cell while the others in the octant
are marked as derefined child cells. When all cells in the list have been marked,
garbage collection is carried out removing the redundant child--cell Morton codes and
closing up the Morton code list. At this stage, no cell data is moved.

For each cell in the refinement list, refinement is enacted by first increasing the
level of the cell Morton code to create the lowest member of a new octet. Seven new
Morton codes are created for the remaining members of the octet and these are appended
initially to the end of the Morton code list. When all cells in the refinement list have
been refined, the expanded Morton code list is sorted into ascending order. This
automatically gathers together the eight members of each new octet and moves them to the
right place in the Morton code list. Again, at this stage no cell data is moved.

## 3.7. Tree balancing
{: #tree-balancing}

Refinement and derefinement both give rise to new transitions in cell size between
adjacent cells. In order to minimise the number of special cases required by the spatial
discretisation scheme, no transition of more than one level of refinement is allowed.
Hence $$h$$--$$2h$$ size transitions are permitted, but not transitions of $$h$$--$$4h$$
or greater. This is achieved by "balancing the tree" after each refinement or
derefinement operation. Tree balancing involves searching for the six geometrical
face--neighbours of each cell in the mesh. This is done by extracting the integer
coordinates from the cell Morton code. For each face the relevant $$x$$, $$y$$ or $$z$$
integer coordinate is incremented or decremented by one to find the integer coordinates
of the neighbouring cell. Assuming that the cell level does not change, a guessed Morton
code is constructed for the neighbouring cell, and the octree is searched for that
Morton code. The search returns the actual neighbour--cell Morton code. Remote cells are
dealt with by an exchange of Morton codes between processors. The level of the actual
neighbour--cell Morton code is checked against that of the original cell. If the
neighbouring cell is found to be more then one level less refined then it is marked for
refinement. When the neighbour search is complete for alls cells in the mesh, refinement
actions as described above are carried out on all cells marked for refinement. The
entire process is repeated in an iterative manner until there are no cells left to
refine. Then the mesh is guaranteed to contain no transitions greater than $$h$$--$$2h$$
and the tree is balanced.

## 3.8. Load balancing
{: #load-balancing}

Refinement and derefinement may well change the number of cells allocated to each
processor, resulting in an imbalance of computational work between processors. This is
addressed using a dynamic load--balancing procedure which reallocates cells between
adjacent processors until an equitable distribution is restored. The cells are arranged
in ascending Morton code order and so too are the processors. Hence the load--balancing
problem is one--dimensional, and can be solved using a diffusion analogy. Given a number
of cells $$N_{p}$$ in each processor $$p$$, a discrete diffusion equation may be written
as

$$
N_{p}^{m+1} = N_{p}^{m} +
\alpha_{N}
\left[
\left(N_{p+1}^{m}-N_{p}^{m}\right)-
\left(N_{p}^{m}-N_{p-1}^{m}\right)
\right]
\tag{124}
$$
{: #equation-124}

where the parameter $$\alpha_{N}$$ acts as a diffusivity and $$m$$ is an iteration
index. The stability limit for the iteration is given by $$\alpha_{N}=1/2$$. The form of
the equation indicates that the diffusion of cells is driven by the difference in the
number of cells between adjacent processors, and the stability limit indicates that the
maximum number of cells transferred in any one iteration is equal to half of the
difference. The data transferred between adjacent processors at each iteration consists
of the Morton code and the set of conserved variables for each cell tranferred. The
iteration proceeds until a suitable global load--balancing criterion has been met.


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/mathematical-formulation/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }})
