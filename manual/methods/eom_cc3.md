# EE-EOM-CC3

## What it computes

Excitation energies with iterative approximate triples: the equation-of-motion
treatment of the [CC3](cc3.md) ground state. The excitation energies are those of CC3
linear response theory (the poles of the [LR-CC3](../properties.md#lr-cc3) response
function). States that are mainly single excitations are correct to third order;
double excitations are described much better than by
[EE-EOM-CCSD](eom_ccsd.md), where they are typically an eV or more too high.

- RHF (non-relativistic or SFX2C1e): closed-shell (spin-adapted) equations for singlets
  or triplets (`eom_spin`);
- DHF and X2CAMF: complex spin-orbital equations over spinors, all spin states together,
  with spin-orbit coupling.

The state table gives for every root the weights of the singles (`r1 wt.`) and of the
triples (`r3 wt.`) in the normalised eigenvector. Roots with a singles weight below 0.5 are
marked as double excitations.

## Theory and references

The matrix is the Jacobian of the CC3 equations in the space of singles, doubles and
triples. Its triples-triples block is diagonal (orbital energy differences), so the
triples of an eigenvector follow from its singles and doubles,

$$
r_{ijk}^{abc}(\omega) = \frac{\langle\mu_3|[\hat H, R_2] + [[\hat H, R_1], T_2]|0\rangle}
 {\omega + \varepsilon_i + \varepsilon_j + \varepsilon_k - \varepsilon_a - \varepsilon_b
 - \varepsilon_c},
$$

and are never stored. What remains is a problem of the size of EOM-CCSD whose matrix
depends on the energy, $A(\omega)\, r = \omega\, r$. The product $A(\omega)\, r$ is the
one of [EE-EOM-CCSD](eom_ccsd.md) at the CC3 amplitudes plus the terms of $r_3(\omega)$ in
the singles and doubles and that of the ground-state triples with the integrals
transformed by $R_1$.

Each root has its own $\omega$ and its own small subspace. It starts from an eigenvector
of the matrix without triples and is followed by overlap; $\omega$ is updated until it
equals the eigenvalue. Folding is exact: the roots are those of the full matrix.

- H. Koch, O. Christiansen, P. Jorgensen, A. M. Sanchez de Meras and T. Helgaker,
  *J. Chem. Phys.* **106**, 1808 (1997).
- O. Christiansen, H. Koch and P. Jorgensen, *J. Chem. Phys.* **103**, 7429 (1995).

The closed-shell roots agree with miniccpy (Piecuch group) to the convergence of both,
the matrix with the one of LR-CC3, and the spinor equations with a spin-free Hamiltonian
give the closed-shell singlets once and the triplets three times.

## Supported cases

<!-- GENERATED:method:EE-EOM-CC3 -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 5, 4, 3, 2 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

## Keywords used

Roots: `nroots`, `eom_spin` (RHF) and the convergence settings
[`eom_convergence`, `eomconv_r`, `eom_max_cycle`](../input/keywords.md) (energy, residual
norm, iterations); `max_space` applies to the start vectors only. Ground state:
`cc_convergence`, `cc_convergence_r`, `cc_max_cycle`. Frozen core: `fc`. Integrals: `DF`,
`CD` as for CC3.

## Example

```{literalinclude} ../examples/water_ee_eom_cc3.inp
:language: text
```

## Symmetry

With `symmetry auto` the integrals, amplitudes, vectors and triples are kept in symmetry
blocks, and the states are labelled in the `sym` column. This uses exact integrals at
incore level 5 and RI or Cholesky integrals at levels 5 to 3. At the other levels the
dense kernel runs on the symmetry-adapted orbitals. As for CC3, the gain grows with the
basis; for small bases the dense
kernel is faster.

## Cost and practical advice

- Each iteration costs $O(o^3 v^4)$, for a singlet or a spinor root a little more than one
  CC3 iteration, for a triplet about twice as much (three triples arrays instead of one).
  All active roots share one loop over the occupied triples, so the ground-state triples
  and the integrals are formed once. A root takes about 10 to 25 iterations.
- Water, RI, frozen core, 4 roots, 4 threads, whole run (CC3 alone in parentheses). RHF,
  aug-cc-pVTZ, singlets: 68 s (6 s), with symmetry 27 s (3 s) and a fifth of the memory
  (190 instead of 920 MB); triplets without symmetry 148 s. X2CAMF, cc-pVDZ: 17 s (2 s) and
  205 MB, with symmetry 19 s (2 s) and 112 MB.
- Use RI or Cholesky integrals beyond small molecules. The incore levels are those of CC3:
  at 4 and below the exact array of all active orbitals is on disk, at 3 and below the
  $o v^3$ blocks, at 2 the dressed $L_{vv}$. The EOM-CCSD part keeps its integrals in
  memory at every level.
- Tighten `eomconv_r` ($10^{-5}$ by default) when nearly degenerate roots must be
  resolved, such as the components of a triplet split by spin-orbit coupling.

## Limitations

- Excitation energies only: no transition moments, oscillator strengths or excited-state
  properties (`eom_transition exact` is refused).
- The start vectors are the lowest roots without the triples. A double excitation can move
  down by several eV when the triples are added, and is missed when it starts above all
  the roots that are followed (`nroots` plus a quarter, at least two more). If double
  excitations are expected, ask for more roots than needed.
- Roots with no singles component at all may not be found (see
  [EOM-CCSD](eom_ccsd.md)).
- EE only: no IP, EA, DIP or DEA variant.
- Canonical Hartree-Fock orbitals only.
