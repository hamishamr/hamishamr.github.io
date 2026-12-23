---
title: "Stencil generation \u2014 HAMISH User Guide"
layout: page
permalink: /documentation/user-guide/stencil-generation/
math: true
# Converted from hamuser.tex; version 2.16, April 2026.
---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/time-stepping/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/running-the-code/' | relative_url }})

*HAMISH User Guide · Version 2.16 · April 2026*

# 6. Stencil generation
{: #stencil-generation}

* Contents
{:toc}

The spatial discretisation scheme requires a stencil which consists of the local or
central cell together with a set of other cells which are in close proximity in physical
space. The size of the stencil is given by the required order of accuracy of the
discretisation scheme (see below). It is necessary to construct a stencil around each
cell when the code is initialised, and again whenever a refinement or derefinement
operation has taken place.

During stencil construction, each cell in the mesh takes its turn to become the central
cell of its own stencil, For every central cell there is a stencil list whose purpose is
to store the cell index numbers of all the cells in the stencil. For the purposes of
stencil generation, there is also a local remote--cell list for each central cell.

The stencil is built up recursively by accumulating layers of cells that are
face--neighbours of the cells in the previous layer. For the first layer, the previous
(zeroth) layer contains only the central cell itself. For every cell in the previous
layer, all six faces are visited in turn. For each face, the neighbouring cell Morton
code is constructed on the assumption that the neighbouring cell has the same size. A
search of the octree is then carried out to find the neighbouring cell. There are five
possible valid outcomes from the search:

1.   Clean face: The neighbouring cell is inside the computational domain, is located on
    the same processor, and has the same size $$h$$ as the previous--layer cell. The
    neighbouring cell index is added to the stencil list for the central cell.

2.   $$h$$--$$2h$$ transition: The neighbouring cell is inside the computational domain,
    is located on the same processor, but has twice the size of the previous--layer
    cell. The neighbouring cell index is added to the stencil list for thes central
    cell.

3.   $$2h$$--$$h$$ transition: The neighbouring cell is inside the computational domain,
    is located on the same processor, but has half the size of the previous--layer cell.
    Of the eight sub--cells in the subdivided neighbour, four are direct
    face--neighbours of the previous--layer cell. All four Morton codes are constructed
    in turn, and the cell index for each is added to the stencil list for the central
    cell.

4.   Remote cell: The neighbouring cell is inside the computational domain, but is
    allocated to a different processor. Further information is required to determine the
    location and size of the neighbouring cell. The neighbouring cell Morton code is
    added to the local remote--cell list together with the index of the central cell and
    a face code indicating which is the neighbouring face of the previous--layer cell.
    Nothing is added to the stencil list at this point.

5.   Boundary face: The neighbouring cell is outside the computational domain, The
    neighbouring cell index is not added to the stencil list. If the neighbouring cell
    is in the first layer, a new boundary--condition cell index is generated.

Periodic boundaries are a special case, in which the Morton code of the neighbouring
cell is constructed by wrapping round to the opposite side of the computational domain.
All search outcomes remain valid, except for "boundary face" which does not apply for a
periodic boundary.

When this procedure has been carried out for every cell in the previous layer, the
relevant layer of the stencil is complete except for any remote cells. Each stencil list
is then sorted in order of cell index number and any duplicate cells are removed.

The remote cells are handled by building a halo around the entire block of cells
allocated to the local processor. The halo contains a copy of every remote cell
identified by the stencil construction procedure on the local processor. Construction of
each layer of the halo begins with the local remote--cell list for each central cell.

The local remote--cell list is first sorted into Morton code order. Any duplicate
entries which have the same Morton code, central cell index and face code are removed.
The local remote--cell list is then added to a single remote--cell list for the entire
layer. This list, in turn, is sorted into Morton code order and any duplicate entries
(again for all three data items) are removed, producing the remote--cell requirement
list for the layer.

The Morton codes alone are then extracted from the remote--cell requirement list and any
duplicates are removed. This provides a Morton--code requirement list for the local
processor. This list is exchanged between all processors, and an octree search is
carried out on the local processor to find the cells that have been requested by all the
other processors. A status code is returned to indicate the type of the requested cell,
which can correspond to a clean face, or to either an $$h$$--$$2h$$ transition or a
$$2h$$--$$h$$ transition. Remote cells and boundary faces are not valid outcomes at this
stage. Using the returned status codes, the Morton--code requirement list is updated to
form the layer--halo Morton code list, with a Morton code reduced by one level for each
remote cell corresponding to a $$h$$--$$2h$$ transition, and eight Morton codes extended
by one level corresponding to the sub--cells implied by each $$2h$$--$$h$$ transition.

The layer--halo Morton code list is then used to build a new and purely local octree
called the layer--halo octree. The layer--halo octree used to search the layer--halo
Morton code list in turn for each member of the Morton--code requirement list, to
identify and flag any potential layer--halo cells that are not actually members of at
least one stencil. This step is needed since not every sub--cell included in the case of
a $$2h$$--$$h$$ transition is necessarily a face--neighbour of a previous--layer cell.

The layer--halo octree is then searched again, using the list of Morton codes
corresponding to cells that are already in the existing halo. Any existing--halo cell
Morton code found in the layer--halo Morton code list is flagged to prevent duplication.
Every member of the layer--halo Morton code list which has not been flagged is then used
to assign a new cell within the halo.

Stencil construction is completed by searching the layer--halo octree once again, this
time using the original remote--cell requirement list. The halo cell associated with
each remote cell is identified and added to the stencil of the central cell that
required it. Cell size transitions are identified. No special action is needed in the
case of $$h$$--$$2h$$ transitions, but in the case of $$2h$$--$$h$$ transitions all
face--neighbour sub--cells are added to the stencil.

For each central cell, the newly--completed layer of the stencil is now defined as the
previous layer, and is used as the basis for building the next layer. For every cell in
the new previous layer, all six faces are visited in turn, and the whole procedure is
repeated, including the treatment of remote cells.

When two layers of cells have been added to the stencil, an additional step is inserted
into the procedure. The coefficient matrix $$\mathbf{A} = A_{jk}$$ and a Singular Value
Decomposition (SVD) is carried out according to

$$
\mathbf{A} = \mathbf{U}\mathbf{W}\mathbf{V}^{T}
\tag{168}
$$
{: #equation-168}

where $$\mathbf{U}$$ has the same shape as $$\mathbf{A}$$, i.e. $$J$$ rows and $$K$$
columns, $$\mathbf{V}$$ is square ($$K$$ by $$K$$), and
$$\mathbf{W} = {\rm diag}(\omega_{k})$$ where the $$\omega_{k}$$ are the $$K$$ singular
values. If the smallest singular value is larger than a pre--set threshold then the
stencil is deemed to be complete and is removed from the loop over layers.

If one or more of the singular values $$\omega_{m}$$ fall below the threshold then the
corresponding column $$V_{m}$$ of the matrix $$\mathbf{V}$$ is examined. Each non--zero
entry $$(V_{m})_{p}$$ in this column vector points to a polynomial coefficient $$a_{p}$$
that is not well represented by the current configuration of the stencil. Since the
polynomial
([125]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}#equation-125))
is equivalent to a Taylor series, each coefficient in the polynomial contains a first,
second or third derivative in the relevant combination of the spatial coordinates $$x$$,
$$y$$ and $$z$$. There is a need to evaluate each derivative to the required order of
accuracy, and this implies a need for a particular combination of cells to be present,
forming a sub--stencil within the overall stencil. Hence, for the third and subsequent
layers of the stencil, cells are selected for inclusion based on a set of simple rules
that ensure that suitable sub--stencils exist for a proper representation of every
coefficient $$a_{k}$$. The loop over layers is continued until all stencils have been
completed.

Finally, each completed and filtered stencil is compared against a library of stored
stencil configurations so that stencil data, including a precomputed Moore--Penrose
pseudo--inverse, can be used to speed up the solution algorithm.

## 6.1. Sectoral stencils
{: #sectoral-stencils}

When TENO reconstruction is in use (section
[4.2]({{ '/documentation/user-guide/fluxes-and-source-terms/' | relative_url }}#SEC:TENO)),
it is necessary to generate a set of sectoral stencils for each central cell. There are
six sectoral stencils, each corresponding to one face of the central cell. The central
stencil already generated using the procedure described above is subdivided into
segments whose limits are defined by projecting planes from the centroid of the central
cell through all of the edges of the central cell. This defines a set of six pyramids
each having its apex at the centroid and its base formed by one of the cell faces. Each
sectoral stencil made up of all the cells whose centroids fall within the relevant
pyramid, extended as far as necessary beyond the cell face. Any cell whose centroid
falls on the boundary between adjacent pyramids is assigned to both (or all) of the
corresponding sectoral stencils. This serves to increase the number of cells in each
sectoral stencil and helps to improve the symmetry. It is accepted that the sectoral
stencils are not necessarily disjoint. The quality of all sectoral stencils is checked
using the SVD as indicated above to generate the singular values for a second order
reconstruction ($$K=4$$). The sectoral stencils are stored by applying tags to the cells
in the existing central stencil.

## 6.2. Mesh connectivity
{: #mesh-connectivity}

The solution algorithm requires the calculation of fluxes through the faces between
neighbouring cells. This means that every cell must have a connection to its
face--neighbours. During the stencil generation procedure a face--neighbour list is
produced for every central cell. This contains six entries indexed by the direction of
the outward--pointing normal vector for each face: West, East, South, North, Down, Up.
Each entry in the face--neighbour list is a cell index number, and the face--neighbour
list is similar to the first layer of the stencil. In the case of a $$2h$$--$$h$$
transition, the cell index number of the face--neighbour cell with the lowest Morton
code is stored. The other three cell index numbers are found using their own
face--neighbour lists in conjunction with a connectivity table.


---

[Guide contents]({{ '/documentation/' | relative_url }}) · [Previous chapter]({{ '/documentation/user-guide/time-stepping/' | relative_url }}) · [Next chapter]({{ '/documentation/user-guide/running-the-code/' | relative_url }})
