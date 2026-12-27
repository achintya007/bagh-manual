# Symmetry

With `symmetry auto` (or `! SYM`) BAGH finds the point group of the molecule and
labels every SCF orbital (or spinor) with an irreducible representation of the
largest *Abelian* group it can use. The labels are exact: the orbitals are rotated
inside degenerate sets and the Fock matrix is rediagonalised inside each symmetry
block, so every orbital belongs to exactly one irrep. The default is
`symmetry none`.

```text
! CCSD cc-pvdz SYM
*xyz 0 1
O 0 0 0
H 0 0.757 0.587
H 0 -0.757 0.587
*
```

## Groups

| System | Reference | Group used | Orbital label |
|---|---|---|---|
| any molecule | RHF | D2h or a subgroup (C2v, C2h, D2, Cs, Ci, C2, C1) | irrep (A1, B2, ...) |
| linear molecule, atom | RHF | D2h (centrosymmetric) or C2v | irrep |
| non-linear molecule | DHF, X2CAMF | C2h\*, C2\*, Cs\* or Ci\* (double groups) | m_j = +1/2 or -1/2 (mod 2), g/u |
| linear molecule | DHF, X2CAMF | C∞v\* or D∞h\* | m_j about the axis (+ g/u if centrosymmetric) |
| atom | DHF, X2CAMF | O(3)\* (Abelian part) | m_j and parity (g/u) |

With spin-orbit coupling only the operations C2(z), inversion and the mirror plane
perpendicular to z give Abelian labels for a non-linear molecule, so, for example,
water with DHF or X2CAMF uses C2\* (two irreps, one per Kramers partner). Atoms and
linear molecules keep m_j, which gives many small blocks.

A group name (`symmetry c2v`, `symmetry cs`, ...) selects a subgroup of the group
found; for spinor references the double group with the same C2(z), inversion and
mirror operations is used.

## What changes in the run

- **Frame.** The molecule is moved to the symmetry frame (centre of nuclear charge at
  the origin, the C2 axis or the molecular axis along z). The output says so and
  prints the coordinates used; Molden and cube files are in this frame. Energies do
  not change.
- **Output.** A section **Symmetry** gives the point group, the group used, the
  number of frozen, occupied and virtual orbitals per irrep and the fraction of
  two-electron integrals allowed by symmetry; the orbital table has an irrep column.
  The results file has the same under `scf.symmetry`.
- **Checks.** If the SCF solution does not have the symmetry (a symmetry-broken
  solution, or a geometry that is only nearly symmetric) by more than `symmetry_tol`,
  the run stops and says so; use a subgroup or `symmetry none`.
- **Open shells with X2CAMF.** The SCF itself is kept in the irreps, with the spin along the
  z axis of the symmetry frame. Without `symmetry` a lower solution of lower symmetry is
  possible (see [references](references.md#open-shells)).
- **Occupations (RHF).** `occupation A1 2 B1 1 B2 1 A2 1` fixes the number of doubly
  occupied orbitals per irrep (to reach a state the aufbau principle does not give).

## Correlated methods

Methods with a symmetry kernel (among them MP2, CCSD, CCSD(T), ADC(2) and EOM-CCSD, with
every reference and with exact, RI and Cholesky integrals; the
[methods overview](methods/index.md) has the full list) store and use only the integral and amplitude
blocks symmetry allows; for water in C2v that is about a quarter of (ia|jb), for N2 in
D2h about a seventh. The (T) correction computes, for each occupied triple, only the
virtual triples symmetry allows. The energy is the same as without symmetry. CCSD and
CCSD(T) gradients and dipoles also solve the $\Lambda$ equations and build the
densities in symmetry blocks (with the (T) terms, computed per pair of occupied orbitals
the same way); the orbital response and the derivative integrals do not use the blocks
yet (the output says so). Excited-state methods (ADC(2), EOM-CCSD) solve for the states
of each irreducible representation separately and report the lowest `nroots` over all
of them, labelled with their symmetry.

With RI or Cholesky integrals CCSD rotates the auxiliary index of the 3-centre
factors so that each vector carries one symmetry label (the integrals are unchanged),
and stores the factors in symmetry blocks too (for atoms and linear molecules with a
spinor reference the rotation is complex). For Cholesky integrals this needs a
decomposition that is itself symmetric: with symmetry, the images of each pivot pair
under the group are decomposed right after it. The pivots, and so the Cholesky
integrals, can then differ slightly from those of the same molecule without symmetry
(within the accuracy set by `cd_threshold`; the Cholesky integrals without symmetry
also depend on the orientation). Benzene, cc-pVDZ, D2h: the RI- and
Cholesky-CCSD iterations run about 9 times faster and need about a thirteenth of the
memory.

Methods without a symmetry kernel do not use the symmetry blocks: with `symmetry auto`
they run on the symmetry-adapted orbitals without symmetry (the output says so), with
exactly the same energy. A group name together with such a method is refused until it
has a symmetry kernel. The [methods overview](methods/index.md) lists which methods
have one.

## Keywords

<!-- GENERATED:symmetry-keywords -->
| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `symmetry` | `none`, `auto`, `c1`, `ci`, `cs`, `c2`, `c2v`, `c2h`, `d2`, `d2h` | `none` | Abelian point-group symmetry of the orbitals. `auto`: the largest group usable for the reference (RHF: D2h or a subgroup; spinors: C2h*, C2*, Cs* or Ci*, and m_j with parity for atoms and linear molecules). A group name selects a subgroup of the one found. `none`: no symmetry. With symmetry the molecule is placed in the symmetry frame (printed). Also `! SYM` (auto) and `! NOSYM`. |
| `symmetry_tol` | float | `1e-06` | Largest symmetry error accepted in the SCF orbitals (deviation of a symmetry label, Fock matrix element between symmetry blocks); larger stops the run. |
| `occupation` | str |  | RHF with symmetry: doubly occupied orbitals per irrep, e.g. `A1 3 B1 1 B2 1` (irreps not given are filled by the aufbau principle). Empty: aufbau. |
<!-- END GENERATED -->
