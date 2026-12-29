# Gradients and geometry optimisation

BAGH computes analytic nuclear gradients (forces) and optimises molecular
geometries with them.

| `task` | `!` line | What is computed |
|---|---|---|
| `energy` (default) | | energies only |
| `gradient` | `GRAD` | energy and nuclear gradient $dE/dR$ at the input geometry |
| `geomopt` | `GEOMOPT` or `OPT` | geometry optimisation (minimum) |
| `frequencies`, `opt_freq` | `FREQ`, `OPT FREQ` | harmonic frequencies and IR intensities, see [Frequencies and IR spectra](frequencies.md) |

## Memory and incore levels

The level is chosen from `maxcore`, as for energies; `incore` sets it. All levels give the
same gradient and dipole moments.

| `incore` | Exact integrals | RI, Cholesky |
|---|---|---|
| 5 | with symmetry: all integrals in memory, the density and its half back-transformation as at level 4; without: everything in memory, also the back-transformed density ($n^4$) | everything in memory |
| 4 | $(ab\|cd)$ and the half back-transformed density on disk; the density is kept in blocks, its $v^4$ part as amplitudes; derivative integrals in batches of shells | as 5; EOM-CCSD: the Davidson space on disk |
| 3 | also $(ia\|bc)$ and the $ov^3$ part of the density on disk | integrals with three virtual indices on disk |
| 2 | also the $o^2v^2$ integrals and the DIIS history (CCSD, CCSD(T)) | the same as for exact integrals |

CIS: levels 5 to 3, see [its page](methods/cis.md#memory). MP2 has no $v^4$ integrals: level 3 drops the $(pa|jb)$ block and builds the orbital-response
terms from batches. The (T) terms keep $ov^3$ arrays in memory at every level, and
so do some terms with spinors. The factors $L^P_{pq}$ of RI and Cholesky runs stay in memory.

Benzene, 6-31G, CCSD gradient, frozen core, exact integrals, 4 threads on a laptop
(largest memory of the CCSD, $\Lambda$ and density steps / time of the run):

| `incore` | with symmetry | without symmetry |
|---|---|---|
| 5 | 34 MB / 10.3 s | 499 MB / 17.5 s |
| 4 | 30 MB / 11.7 s | 181 MB / 12.7 s |
| 3 | 18 MB / 12.1 s | 165 MB / 13.2 s |
| 2 | 17 MB / 12.7 s | - |

The SCF and the Python process are not in these numbers. The two-electron integrals of the SCF
are freed before a correlated method starts; a gradient makes them again for the orbital
response, if they fit in `maxcore`.

## Which methods have gradients

<!-- GENERATED:gradients -->
| Method | References | Integrals | Incore levels |
|---|---|---|---|
| HF | RHF, DHF, X2CAMF, UHF | RHF: exact, ri<br>DHF: exact, ri<br>X2CAMF: exact, ri<br>UHF: exact, ri | - |
| CIS | RHF, DHF, X2CAMF, UHF | RHF: exact, ri<br>DHF: exact, ri<br>X2CAMF: exact, ri<br>UHF: exact, ri | 5, 4, 3 |
| MP2 | RHF, DHF, X2CAMF, X2CAMF-KS, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>X2CAMF-KS: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
| CCSD | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3, 2 |
| CCSD(T) | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3, 2 |
| EE-ADC(2) | RHF, RKS, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>RKS: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
| IP-ADC(2) | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
| EA-ADC(2) | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
| EE-EOM-CCSD | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
| IP-EOM-CCSD | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
| EA-EOM-CCSD | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | 5, 4, 3 |
<!-- END GENERATED -->

With an RHF reference both Hamiltonians work (`nonrel` and `sfx2c1e`). Frozen
core (`fc`, on by default) is included in the gradient.

### RHF-CCSD

CCSD gradients (RHF reference, exact, RI or Cholesky integrals, frozen core
included) solve the
CCSD $\Lambda$ equations after the amplitudes and build the unrelaxed one- and
two-particle response densities from $T$ and $\Lambda$ (closed-shell formulas as
in pyscf). The orbital response and the derivative integrals are those of MP2,
with the full two-particle density over the active orbitals: its back-transformation
to the AO basis needs $n^4$ numbers and the derivative integrals of one atom
$3\,n_A n^3$, so this is for small and medium molecules. That is at `incore 5`
without symmetry; with symmetry, and at the lower levels, these arrays are on disk or never formed
([Memory](#memory-and-incore-levels)). The analytic gradient agrees with four-point finite differences
of BAGH energies to about $5\times10^{-9}\ E_h/a_0$. The same densities give the
CCSD dipole moments ([Properties](properties.md)).

With RI (`df true`) or Cholesky (`cd true`) integrals no array with four virtual
indices is formed: the $\Lambda$ ladder term is built from the factors one virtual
at a time, and the two-particle density enters only contracted with the factors,
$\Gamma^P_{pq} = \sum_{rs}\Gamma_{pqrs} L^P_{rs}$ (its four-virtual part assembled
from $T$ and $\Lambda$ one virtual at a time). The derivative integrals are then those
of RI- / Cholesky-MP2 (three-index, plus the metric terms). RI gradients agree with
four-point finite differences to about $2\times10^{-9}\ E_h/a_0$; Cholesky gradients
are the derivative at fixed pivots (with `cd_threshold 1e-6` within about
$10^{-8}\ E_h/a_0$ of the exact-integral gradient, water). The largest arrays are
$o^2v^2$, $ov^3$ (integrals and $\Lambda$ intermediates) and $\Gamma^P$
($N_{\mathrm{aux}} n_{\mathrm{act}}^2$).

- E. A. Salter, G. W. Trucks and R. J. Bartlett, *J. Chem. Phys.* **90**, 1752
  (1989) (CC gradients); J. Gauss and J. F. Stanton, *J. Chem. Phys.* **103**,
  3561 (1995) (Λ equations and densities).

### RHF-CCSD(T)

The same as CCSD, with the (T) terms added to the $\Lambda$ equations and to the
densities (computed once, about ten times the cost of the (T) energy); exact, RI and
Cholesky integrals, frozen core included. See [CCSD(T)](methods/ccsd_t.md).

### Two-component spinor HF and MP2 (X2CAMF)

HF and MP2 gradients with the X2CAMF reference are available for these `x2c_type`
levels:

| `x2c_type` | One-electron Hamiltonian |
|---|---|
| `x2camf` (default) | X2C1e (spin-orbit included) + atomic mean-field spin-orbit (AMF) |
| `x2camf_sd` | as `x2camf`, with socutils' `x2camf_sd` form of the atomic AMF matrix |
| `1e` | X2C1e (spin-orbit included) |
| `sf1e` | spin-free X2C1e |

The X2C1e part is built from the molecular one-electron Dirac matrices in the
decontracted basis, and its derivative includes the response of the decoupling
matrix $X$ and the renormalisation $R$ (Cheng and Gauss). The AMF spin-orbit
matrix is assembled from atomic blocks, each in the basis functions of one
atom: it moves rigidly with its atom and contributes nothing to the gradient,
also with `gaunt` or `breit`. The other levels (atomic $X$/$R$, model
potentials, molecular AMF variants) give an input error with `GRAD`/`GEOMOPT`.
Exact and density-fitted SCF (`DF`) are supported; MP2 also with Cholesky
integrals (`CD`). `sf1e` reproduces the RHF `sfx2c1e` HF and MP2 gradients.

The X2CAMF-MP2 gradient uses the same Lagrangian as the RHF one, written for
complex spinors: the relaxed density is Hermitian, the Z-vector equations are
solved over complex orbital rotations (real-linear, solved by conjugate
gradients with the real inner product), and the two-electron derivative
integrals are those of the scalar basis functions that make up each spinor.
Frozen core works as for RHF (core spinors are counted individually).

- L. Cheng and J. Gauss, *J. Chem. Phys.* **135**, 084114 (2011) (X2C1e gradients).
- J. Liu and L. Cheng, *J. Chem. Phys.* **148**, 144108 (2018) (X2CAMF).

### Four-component Dirac-Hartree-Fock and MP2 (DHF)

HF and MP2 gradients with the DHF reference (Dirac-Coulomb Hamiltonian with all
$(LL|LL)$, $(SS|LL)$ and $(SS|SS)$ integrals, point nuclei) are available with
exact integrals, with density fitting (`DF`: density-fitted DHF and RI-MP2) and,
for MP2, with Cholesky integrals (`CD`). The derivative integrals of the Dirac
one-electron operator, the four-component metric and the two-electron integrals
are pyscf's; with `DF` the fitted large- and small-component factors are
differentiated including their auxiliary functions and metric. The Cholesky
gradient is the derivative at fixed pivots, the pivots being the real and
imaginary parts of large- and small-component spinor pair densities; it
approaches the exact gradient as `cd_threshold` decreases (water/cc-pVDZ:
$6\times10^{-7}$, $3\times10^{-8}$ and $3\times10^{-9}\ E_h/a_0$ at `1e-5`,
`1e-6` and `1e-7`).

The correlated methods use the positive-energy (electronic) spinors only
(no-pair approximation), so the energy depends on which spinors are the electronic
virtuals. The orbital response therefore includes the rotations between the
electronic and the negative-energy spinors: an explicit correction for the
electronic-virtual / negative-energy block (as for frozen core) and the occupied /
negative-energy rotations in the Z-vector equations. These equations are not
positive definite then (the energy gaps to the negative-energy spinors are about
$-2mc^2$) and are solved by preconditioned MINRES. For water/cc-pVDZ the
negative-energy rotations change the MP2 gradient by about
$2\times10^{-6}\ E_h/a_0$; with them, analytic and finite-difference gradients
agree to $10^{-9}$ (exact and `DF`).

The exact-integral and Cholesky MP2 gradients compute four-index derivative integrals over
spinor functions, per atom and for each of the four Dirac-Coulomb blocks (about
$4\times 2 n_A^{2c} (n^{2c})^3$ complex numbers for an atom with $n_A^{2c}$ of the
$n^{2c}$ spinor functions).

With `DF` the SCF is density fitted (`jkbasis`) and the MP2 integrals use
`auxbasis`, as for energies; the gradient is the exact derivative of that
energy, including the derivatives of the auxiliary functions.

### Spinor CCSD and CCSD(T) (X2CAMF, DHF)

CCSD and CCSD(T) gradients with the X2CAMF and DHF references use the
spin-orbital $\Lambda$ equations and response densities (complex, over the
active spinors; the formulas of pyscf's generalized-spin-orbital CCSD), with
exact, RI or Cholesky integrals and frozen core. The two-particle density over all
active spinors enters the orbital response and the derivative integrals of the
HF and MP2 gradients above (two-component: the scalar parts of the spinors;
four-component: the large and small components, and the negative-energy
rotations). As for RHF, RI and Cholesky never form an array with four virtual
indices. For CCSD(T) the (T) terms are built one occupied index at a time (six
$o^2v^3$ complex arrays); see [CCSD(T)](methods/ccsd_t.md). Lower
incore levels: [Memory](#memory-and-incore-levels).

Checked (water/cc-pVDZ, frozen core) against four-point finite differences of
BAGH energies: X2CAMF and DHF, CCSD and CCSD(T), exact and RI, within
$4\times10^{-9}\ E_h/a_0$; spin-free X2CAMF equals the RHF `sfx2c1e` gradient to
$2\times10^{-10}$.

With `CD` the MP2 integrals are Cholesky decomposed (the SCF follows `DF`, as
for energies). The Cholesky vectors are density fitting with the *pivot* pair
functions $\chi_j\chi_l$ of the decomposition as auxiliary functions, and the
gradient is the derivative of the Cholesky energy with these pivots held fixed
(Aquilante, Lindh and Pedersen). It approaches the exact-integral gradient as
`cd_threshold` decreases: for water/cc-pVDZ the largest difference is
$3\times10^{-6}$ at `cd_threshold 1e-3`, $3\times10^{-7}$ at `1e-5` (the default)
and $3\times10^{-8}$ at `1e-6` $E_h/a_0$. Its derivative integrals cost as much
as with exact integrals; the savings are in the MP2 part.

### CIS (excited states)

The gradient of $E_{\mathrm{HF}} + \omega$ of root `grad_root` for RHF (singlets and
triplets, `adc_spin`), UHF, X2CAMF and DHF, with exact integrals or `DF`, frozen core
included. Everything is computed from atomic orbital integrals, so it is the cheapest
excited-state gradient. It agrees with four-point finite differences to about
$10^{-9}\ E_h/a_0$. States are followed as for ADC(2). See [CIS](methods/cis.md).

### ADC(2) (excited, ionised and electron-attached states)

The gradient of the total energy $E_{\mathrm{HF}} + E_{\mathrm{MP2}} + \omega$ of
one excited state, root `grad_root` (numbered from 1 in energy order, at most
`nroots`), frozen core included: RHF singlets and triplets (`adc_spin`; spin-summed
equations) and spinor
references (X2CAMF, DHF), each with exact, RI or Cholesky integrals. Strict ADC(2) is
Hermitian, so the eigenvector needs no response; the full (unfolded) vector is
rebuilt once from the folded singles, and only the MP1 amplitudes get Lagrange
multipliers, which are explicit. The unrelaxed densities then go through the same
orbital response and derivative integrals as CCSD. The analytic gradient agrees with
four-point finite differences to about $10^{-9}\ E_h/a_0$. For the finite
differences, the SCF must be converged tightly: the excitation energy is first order
in the SCF orbital gradient. Geometry optimisation follows root `grad_root` by its
number, or with symmetry by its symmetry (see [Symmetry](#symmetry) below). Without symmetry the
optimisation can move to another state when states cross. A root
degenerate with a neighbour gets a warning, since its individual gradient is not
well defined. With spin–orbit coupling the components of a triplet are split only
slightly (in water about $10^{-7}\ E_h$), so pick `grad_root` outside such a set.
The C++ kernel is the default for both RHF and spinor references.

Spinor references use the spin-orbital form of the same Lagrangian, with complex
amplitudes and the spinor orbital response of the CCSD gradient.

`grad_root 0` gives the gradient of the ground state (EE-ADC(2) only): that of MP2, or of the
double hybrid. Gradients on Kohn–Sham orbitals are described with the
[double hybrids](methods/double_hybrids.md).

IP-ADC(2) and EA-ADC(2) gradients (RHF and spinor references) work the same way for the
total energy $E_{\mathrm{HF}} + E_{\mathrm{MP2}} + \omega$ of the ionised or
electron-attached state `grad_root`. With an RHF reference the states are spin-adapted
doublets (one root per doublet). With a spinor reference every state is a
Kramers pair: both components have the same energy and gradient, but the densities of
one component depend on how the solver mixes the pair. BAGH therefore averages the
densities over the pair, which makes them unique. `nroots` must include the partner of
`grad_root` (an input error says so otherwise).

With exact and RI integrals the ADC(2) gradients agree with finite differences to
better than $10^{-8}\ E_h/a_0$. With Cholesky integrals the gradient is the derivative
at fixed pivots; at `cd_threshold` $10^{-6}$ it is within $10^{-7}\ E_h/a_0$ of the
exact-integral gradient (water, cc-pVDZ; RHF and spinor references). The X2CAMF
(exact and RI) and DHF gradients agree with finite differences to better than
$10^{-8}\ E_h/a_0$.

- I. E. Brumboiu, D. R. Rehn, A. Dreuw, Y. M. Rhee and P. Norman, *J. Chem. Phys.*
  **155**, 044106 (2021) (ADC gradients; here without the core–valence separation).
- D. R. Rehn and A. Dreuw, *J. Chem. Phys.* **150**, 174110 (2019).

### EOM-CCSD (excited, ionised and electron-attached states)

The gradient of the total energy $E_{\mathrm{HF}} + E_{\mathrm{CCSD}} + \omega$ of one state,
root `grad_root` (numbered from 1 in energy order, at most `nroots`), for EE-, IP- and
EA-EOM-CCSD with exact, RI or Cholesky integrals, frozen core included:

- RHF: singlets and triplets (`eom_spin`) for EE, doublets for IP and EA, with equations
  integrated over spin;
- spinor references (X2CAMF, DHF) and UHF: the spin-orbital equations.

$\bar H$ is not Hermitian, so the state has a right and a left eigenvector,
$\omega = \langle L|\bar H|R\rangle$ with $\langle L|R\rangle = 1$. The energy is written as

$$
\mathcal{L} = E_{\mathrm{CCSD}}(t) + \omega(t) + \sum_\mu z_\mu \Omega_\mu(t),
$$

where $\Omega_\mu = 0$ are the CCSD amplitude equations. $\omega$ is stationary in $L$ and $R$;
stationarity in $t$ gives one set of linear equations for $z$: the CCSD $\Lambda$ equations
with the extra sources $\partial\omega/\partial t$. The unrelaxed densities are those of CCSD
with $z$ in place of $\Lambda$ plus the explicit derivatives of $\omega$, and go through the
same orbital response and derivative integrals as the CCSD gradient. RI and Cholesky never
form an array with four virtual indices.

A run costs the CCSD amplitudes, the Davidson iterations for all roots, the left
eigenvectors, one set of $\Lambda$-like equations and the densities. With `symmetry auto` all
of these run in symmetry blocks; the orbital response and the derivative integrals do not.
Lower incore levels: [Memory](#memory-and-incore-levels).

With an X2CAMF or DHF reference every IP or EA state is a Kramers pair; the densities are
averaged over the pair, as for ADC(2), and `nroots` must include the partner of `grad_root`.
Geometry optimisation follows the state as for ADC(2), and a root degenerate with a
neighbour gets a warning: the gradient of one component is not well defined unless symmetry
makes the components equal. For the components of a triplet with spin–orbit coupling the
advice given for ADC(2) applies.

The gradients agree with four-point finite differences of the total energy to better than
$5\times10^{-8}\ E_h/a_0$ (RHF, X2CAMF and DHF; exact and RI), and RHF `sfx2c1e` gradients with
spin-free X2CAMF ones. With Cholesky integrals the gradient is the derivative at fixed
pivots and approaches the exact one as `cd_threshold` decreases; at the default threshold the
difference from finite differences is up to about $10^{-4}\ E_h/a_0$ for small molecules, as for
CCSD, because the pivots themselves change with the geometry. The dipole moments
of the state (relaxed and unrelaxed) are printed with the gradient when `dipole` is set; IP and EA
energy runs with `dipole` give them too (EE energy runs: transition moments).

```{literalinclude} examples/water_ip_eom_ccsd_grad.inp
:language: text
```

- J. F. Stanton and J. Gauss, *J. Chem. Phys.* **100**, 4695 (1994) (EOM-CCSD gradients).
- J. F. Stanton and J. Gauss, *J. Chem. Phys.* **101**, 8938 (1994) (ionised states).

## Theory and references

The MP2 gradient is computed from the relaxed one-particle density and the
energy-weighted density of the MP2 Lagrangian. The orbital response is
obtained from one set of coupled-perturbed Hartree–Fock (Z-vector) equations;
with frozen core orbitals, the frozen-core/active block of the density is
added explicitly. The derivative integrals are contracted in the AO basis.

- N. C. Handy and H. F. Schaefer III, *J. Chem. Phys.* **81**, 5031 (1984) (Z-vector).
- M. J. Frisch, M. Head-Gordon and J. A. Pople, *Chem. Phys. Lett.* **166**, 275 (1990).
- T. J. Lee and A. P. Rendell, *J. Chem. Phys.* **94**, 6229 (1991) (frozen core).
- F. Weigend and M. Häser, *Theor. Chem. Acc.* **97**, 331 (1997) (RI-MP2 gradients).
- F. Aquilante, R. Lindh and T. B. Pedersen, *J. Chem. Phys.* **129**, 034106 (2008)
  (Cholesky gradients).

## Gradient output

The gradient is printed in hartree/bohr, one row per atom, and written to the
results file as `results[].gradient` (natm × 3, same order as the input):

```{literalinclude} examples/water_mp2_grad.inp
:language: text
```

Use `scf_conv` to tighten the SCF if you need gradients better than about
$10^{-7}$ $E_h/a_0$; for gradient jobs BAGH converges the orbitals further than
for energies automatically.

## Geometry optimisation

```{literalinclude} examples/water_mp2_opt.inp
:language: text
```

The optimiser takes rational-function (RFO) steps with a trust radius,
updates the Hessian with BFGS, and starts from the Lindh model Hessian. By
default (`geom_coords internal`) it works in redundant internal coordinates:

- bonds between atoms closer than 1.3 times the sum of their covalent radii;
  separate molecules are joined by their shortest contact;
- bends between bonds at a common atom; a bend above 175° is replaced by two
  linear-bend coordinates;
- torsions about every bond, continued through linear chains such as
  C–C≡C–C or a linear hydrogen bond;
- if these still do not describe every internal motion, the Cartesian
  coordinates of the atoms are added.

The step is taken in the non-redundant combinations of these coordinates
(trust radius in bohr and radian) and converted to Cartesians iteratively. If
a bend becomes linear during the optimisation, the coordinates are rebuilt and
the model Hessian restarts (printed). With `geom_coords cartesian` the steps
are in Cartesian coordinates, translations and rotations projected out.

### Symmetry

With `symmetry auto` (or a group name) the correlated methods run in symmetry blocks at every
geometry. The point group and the symmetry axes are those of the starting structure:

- **The point group may not change.** If a geometry on the way has another point group, lower
  or higher (a bent molecule that becomes linear, for example), the run stops with an error
  that names both groups. The geometries so far are in the `.opt.xyz` file; `symmetry none`
  optimises through the change.
- **The result is a minimum among structures of that symmetry.** It can be a saddle point when
  the symmetry is lifted. To test this, distort the structure and optimise with
  `symmetry none`.
- **Excited, ionised and attached states are followed by symmetry** where the state table has
  symmetry labels (ADC(2) and EOM-CCSD with their symmetry kernels). Root `grad_root` of the
  first geometry fixes the state, for example the second B1 state, and the later cycles take
  the second B1 state whatever its number among all roots. So states of different symmetry can
  cross without the optimisation changing state. States of the same symmetry are followed in
  energy order. If the state rises above the `nroots` lowest roots the run stops: raise `nroots`.
  Without symmetry the root is followed by its number, and the optimisation can jump between
  states that cross and fail to converge.

The results file has `optimization.point_group` and `optimization.state_followed`.

Internal coordinates need fewer cycles for floppy molecules and complexes
(MP2/cc-pVDZ from the same starting geometries; cycles until `normal` criteria):

| Molecule | internal | cartesian |
|---|---|---|
| water | 5 | 5 |
| HCN | 7 | 9 |
| H₂O₂ | 6 | 7 |
| ethanol | 5 | 5 |
| water dimer | 8 | 10 |

All reach the minimum geomeTRIC finds (same method) to within $3\times10^{-7}$ $E_h$.

<!-- GENERATED:geomopt-keywords -->
| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `geom_maxiter` | int | `50` | Geometry optimisation: maximum number of cycles. |
| `geom_trust` | float | `0.3` | Geometry optimisation: initial trust radius (largest step, bohr). |
| `geom_coords` | `internal`, `cartesian` | `internal` | Geometry optimisation: coordinates of the steps. `internal`: redundant internal coordinates (bonds, bends, linear bends, torsions); `cartesian`: Cartesian coordinates. |
| `geom_conv` | `loose`, `normal`, `tight` | `normal` | Geometry optimisation: convergence criteria on the largest and root-mean-square gradient and step (see Gradients and geometry optimisation). |
<!-- END GENERATED -->

<!-- GENERATED:geomopt-convergence -->
| geom_conv | max gradient | rms gradient | max step | rms step |
|---|---|---|---|---|
| `loose` | 2.5e-03 | 1.7e-03 | 1.0e-02 | 6.7e-03 |
| `normal` | 4.5e-04 | 3.0e-04 | 1.8e-03 | 1.2e-03 |
| `tight` | 1.5e-05 | 1.0e-05 | 6.0e-05 | 4.0e-05 |
<!-- END GENERATED -->

Gradients in $E_h/a_0$, steps in $a_0$. An optimisation has converged when all
four are met, or when the largest gradient component is below 1/100 of its
threshold.

Each cycle prints the full calculation (SCF, method, gradient) and a summary
line; at the end a table of all cycles and the final geometry (Å) follow. The
geometries of all cycles are written to `<job>.opt.xyz` (multi-frame XYZ, read
by Avogadro, Jmol, VMD, ...), and the results file gets an `optimization`
entry (see [Results file](results_file.md)).

## Limitations

- Minima only (no transition states or constraints).
- RHF, X2CAMF (for the `x2c_type` levels above) and DHF (Dirac-Coulomb): HF, MP2,
  CCSD and CCSD(T) (HF: exact and RI integrals; the others also Cholesky).
- ADC(2): EE with RHF singlets and triplets and spinor references (X2CAMF, DHF),
  exact, RI or Cholesky; IP and EA with RHF (doublets) and spinor references. No CVS.
- MP2 gradients with exact integrals keep $(ia|jb)$ and the amplitudes in memory at every
  level. With `DF` or `CD` (C++) the amplitudes are built in batches of occupied orbitals;
  only the three-index factors are in memory;
  exact and Cholesky gradients compute the derivative integrals one atom at a
  time as four-index blocks (about $3\,n_A n^3$ numbers for an atom with $n_A$ of
  the $n$ basis functions).
- Gradient jobs run with `symmetry auto` (the molecule is moved to the symmetry
  frame; the CCSD amplitudes, the (T) energy and terms, $\Lambda$ and the densities,
  and the ADC(2) roots and densities, then come from the symmetry kernels, the
  orbital response and the derivative integrals run in C1);
  the gradient is reported in the input frame.
