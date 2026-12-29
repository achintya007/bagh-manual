# EOM-CCSD (EE, IP, EA, DIP, DEA)

## What it computes

Equation-of-motion coupled cluster with singles and doubles on a CCSD ground state:
excitation energies (`EE-EOM-CCSD`), ionisation energies (`IP-EOM-CCSD`), electron
attachment energies (`EA-EOM-CCSD`), double ionisation energies (`DIP-EOM-CCSD`) and
double electron attachment energies (`DEA-EOM-CCSD`). Each is the lowest `NRoots`
right eigenvalues of the similarity-transformed Hamiltonian
$\bar H = e^{-T} H e^{T}$ in its sector:

| Method | Sector | Principal space (`wt.` column) |
|---|---|---|
| EE-EOM-CCSD | singles and doubles | singles (r1) |
| IP-EOM-CCSD | 1h and 2h1p | 1h |
| EA-EOM-CCSD | 1p and 2p1h | 1p |
| DIP-EOM-CCSD | 2h and 3h1p | 2h |
| DEA-EOM-CCSD | 2p and 3p1h | 2p |

With a DHF or X2CAMF reference all five run over spinors (spin-orbit coupling
included, complex integrals): all spin states together, a triplet appearing as three
roots split by spin-orbit coupling. With an RHF reference, `EE-EOM-CCSD`, `IP-EOM-CCSD`
and `EA-EOM-CCSD` run the closed-shell (spin-adapted) equations: EE gives singlets or
triplets (`eom_spin`), IP and EA doublets. DIP and DEA are not available for RHF yet.

The closed-shell equations are generated from the spin-orbital ones by spin integration
(`tools/spin_adapt/gen_eom_ccsd.py`, the generator of the qUCCSD equations), for
singlets and for the $M_s = 0$ component of triplets, keeping their factorisation; the
same generator writes the C++ kernel. For IP and EA a ghost orbital carries the spin of
the removed or added electron, so the doublets couple like EE singlets; the doubles
$r_{ij}^{a}$ ($r_{j}^{ab}$) have no permutational symmetry, as in pyscf's EOM-IP/EA-RCCSD.
EE solves the eigenvalue problem in the
closed-shell coordinates of EE-qUCCSD, so the printed weight is that of the
spin-orbital vector: RHF with `hamiltonian sfx2c1e` gives exactly the roots and weights
of the spinor equations with spin-free X2C1e (`x2c_type sf1e`), each triplet once
instead of three times; the same holds for IP and EA doublets (once instead of twice). With RI or Cholesky integrals the closed-shell kernel never
forms (ab|cd), and forms (ia|bc) only when that is the cheapest route, as qUCCSD does.

The CCSD ground state is the CCSD method of BAGH (same keywords). $\bar H$ is built as
for the CCSD linear response (the same C++ code): its one- and two-body parts, except
the $vvvv$ block, which is never formed; every product with it goes through the
particle-particle ladder of the CCSD amplitude equations, so RI (`DF true`) and
Cholesky (`CD true`) integrals work without the $v^4$ block. The EE matrix is the CCSD
Jacobian.

The eigenvalue problem is non-Hermitian. A Davidson solver for right eigenvectors
(lowest real parts) starts from unit vectors on the lowest diagonal elements of the
principal space, so it finds the lowest roots *reachable from the principal space*:
states with no principal component at all (e.g. pure 2p1h states of EA, which pyscf's
EOM-GCCSD lists) are not found. For spin-orbital references (X2CAMF, DHF, UHF, ROHF),
whose spectra are dense because every multiplet has several components, the solver
guards against skipping a state: it starts from at least 24 vectors (3 per root, never
cutting a small degenerate set; all of them when the principal space is smaller) and
also follows 8 roots above the `nroots` requested, to a loose tolerance unless they lie
close to the requested ones: a state whose energy is too high in the first iterations
can then still come down among the lowest. This makes a skipped root unlikely, not
impossible, and costs about 1.5 times the matrix products. The closed-shell RHF codes do
not do this: they start from a few more vectors than roots. If in doubt, compare with a
run with larger `nroots`, or use `symmetry auto`, which solves each symmetry separately.
Each state prints the weight of the principal space in the normalised eigenvector and
its largest components. A root with an imaginary part above $10^{-6}$ Eh is flagged.

### Transition moments and oscillator strengths

`EE-EOM-CCSD` also gives the transition dipole moments of each root and its oscillator
strength (`f (length)` column, length gauge, about the origin). By default they are
**approximate** (see below) and cost nothing beyond the excitation energies; the output
says so under the table. `eom_transition exact` (or `dipole unrelaxed`) gives the exact
EOM-CCSD moments, and `eom_transition none` none. EOM-CC is non-Hermitian, so the two
moments differ:

$$M_{0k} = \langle 0|(1+\Lambda)\,\bar\mu\,R_k|0\rangle, \qquad
M_{k0} = \langle 0|L_k\,\bar\mu|0\rangle, \qquad
f_k = \tfrac{2}{3}\,\omega_k \sum_{x} \mathrm{Re}\,(M^x_{0k} M^x_{k0}),$$

with $\bar\mu = e^{-T}\mu e^{T}$, the ground-state CCSD $\Lambda$ (the Λ solver of the
CCSD gradients), the right eigenvector $R_k$ with $r_0 = -\langle\Lambda|R_k\rangle$, and the
left eigenvector $L_k$. The left eigenvectors come from a second Davidson run, on the
transposed matrix, which starts from the right eigenvectors. They are then normalised
against the right ones, $\langle L_k|R_l\rangle = \delta_{kl}$, within each set of
degenerate roots (closer than $10^{-5}$ Eh). For a degenerate set, such as the three
spin-orbit components of a triplet with spinors, only the sum of the strengths is
defined: the split among the roots depends on which basis of the set the solver returns.
Spinor references (DHF, X2CAMF) give spin-orbit-allowed intensities. With RHF, singlets
use the closed-shell equations, which the same generator writes from the spin-orbital
left Jacobian; triplets get $f = 0$ (spin-forbidden). A root whose set is missing left
vectors is listed in the run's metadata (`transitions_incomplete`). The spinor
equations are checked against moments computed exactly in the Fock space (H4).

**Approximate moments (default, `eom_transition approximate`).** The EOM-CCSD-lin scheme
of Dutta, Neese and Izsák: the ground-state Λ is replaced by $T^\dagger$ (its linear
approximation, $\lambda = t^*$), and the left eigenvectors by the minimum-norm solution
of the biorthonormality condition over all computed roots,
$L_N^\dagger = (R_N^\dagger R_N)^{-1} R_N^\dagger$ (the matrix-inverse approximation;
exact if all roots were computed). Neither the Λ equations nor the left eigenvalue
problem are solved. In the paper's test set the oscillator strengths differ from the
exact EOM-CCSD ones by about 5 % on average (much less than EOM-CCSD differs from
LR-CCSD or CC3), the largest relative errors being for weak transitions; for water/6-31G
the bright states agree to 1-2 %. The approximate strengths depend slightly on `nroots`
(they approach the left-vector-exact values as more roots are computed). Use
`eom_transition exact` for final numbers or for weak, spin-orbit-allowed transitions.

## Theory and references

The working equations are the spin-orbital EOM-CCSD equations, written with the
intermediates of $\bar H$; DIP and DEA are those of BAGH 0.x (DIP3/DEA3, without the
4h2p/4p2h space). Cite:

- J. F. Stanton, R. J. Bartlett, *J. Chem. Phys.* **98**, 7029 (1993) (EE-EOM-CCSD,
  transition moments);
- A. K. Dutta, F. Neese, R. Izsák, *J. Chem. Phys.* **146**, 214111 (2017) (approximate
  transition moments, the default);
- J. F. Stanton, J. Gauss, *J. Chem. Phys.* **101**, 8938 (1994) (IP-EOM-CCSD);
- M. Nooijen, R. J. Bartlett, *J. Chem. Phys.* **102**, 3629 (1995) (EA-EOM-CCSD);
- M. Wladyslawski, M. Nooijen, *ACS Symp. Ser.* **828**, 65 (2002); K. W. Sattelmeyer,
  H. F. Schaefer, J. F. Stanton, *Chem. Phys. Lett.* **378**, 42 (2003) (DIP/DEA).

## Supported cases

<!-- GENERATED:method:EE-EOM-CCSD -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4, 3 |
| Properties | dipole |
| Analytic gradients | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

The IP, EA, DIP and DEA variants support the same cases.

## Keywords used

Reference: `DHF` on the `!` line or `%reference x2camf`; RHF (the default) for
`EE-EOM-CCSD`, with `eom_spin singlet` (default) or `triplet`, and for `IP-EOM-CCSD` and
`EA-EOM-CCSD` (doublets). Roots: `nroots` and the
Davidson settings [`eom_convergence`, `eomconv_r`, `eom_max_cycle`](../input/keywords.md)
(change in the root, residual norm, iterations). Ground state: `cc_convergence`,
`cc_convergence_r`, `cc_max_cycle`. Frozen core: `fc`. Integrals: `DF`, `CD` as for
CCSD. Transition moments and oscillator strengths (EE):
[`eom_transition`](../input/keywords.md) `approximate` (default), `exact` (also
`dipole unrelaxed`) or `none`.

Orbitals in the column of the dominant transitions are numbered from 1 over all spinors (RHF: orbitals),
frozen core included: holes `i`, particles `a`, pairs `i,j`. For
spatial orbitals the first one is also counted from HOMO and LUMO.

## Example

Spinor IP-EOM-CCSD:

```{literalinclude} ../examples/water_ip_eom_ccsd.inp
:language: text
```

RHF EE-EOM-CCSD triplets:

```{literalinclude} ../examples/water_ee_eom_ccsd_triplet.inp
:language: text
```

## Gradients

Analytic gradients and geometry optimisation (`GRAD`, `OPT`) of the state `grad_root` are
available for EE, IP and EA: see [Gradients](../gradients.md).

## Symmetry

With `symmetry auto` (or a D2h subgroup) the states are found one irreducible
representation at a time: $\bar H$ is totally symmetric, so the vectors of each
symmetry form a smaller, independent problem (for spinors: the irreps of the double
group). As without symmetry, `nroots` counts the lowest roots over all symmetries; the
state table gives the symmetry of each state in the `sym` column (IP, EA: the symmetry
of the orbital removed or added). This covers every sector (RHF EE singlets and
triplets, IP, EA; spinor EE, IP, EA, DIP, DEA) and the transition moments, and it
reaches low roots more reliably than one Davidson run over all symmetries. Memory is lower (about half for water).

## Cost and practical advice

The CCSD ground state and each Davidson step scale as $N^6$ (EE), $N^5$ (IP, EA, DIP)
and $o v^4$ (DEA: the 3p1h space). Water, cc-pVDZ, X2CAMF, 4 roots, one core, whole
run (SCF, CCSD and EOM; C++ / Python reference): IP 1.7 s / 2.0 s, EA 2.4 / 2.7 s,
EE 3.8 / 5.8 s, DIP 2.0 / 2.5 s, DEA 6.2 / 11.8 s. RHF, same molecule (nonrelativistic): EE
singlets 0.33 / 1.1 s, triplets 0.43 / 2.5 s.

At `incore 5` everything is held in memory: the antisymmetrised integrals with up to
three virtual indices (and $vvvv$ with exact integrals, or the factors $L^P_{vv}$), the
$\bar H$ blocks, and the Davidson space, at most `max_space` (default 60; more
when the start vectors and the followed roots need it) vectors of the sector and as many images. A smaller `max_space`
saves memory at the cost of more iterations. Exact transition moments add the CCSD Λ
step, a left Davidson run of the same size, and the right and left eigenvectors; the
approximate ones only the right and left eigenvectors and a few contractions per root.
The memory estimate covers all of it. IP and DIP do not need $vvvv$ nor the $\bar H$ blocks with three
virtual indices: they are not made, and $vvvv$ is freed after the CCSD iterations.

When this does not fit in `maxcore`, the Davidson space goes to disk first and the integrals
stay in memory: this happens within `incore 5`, for every integral type. Only if that is not
enough is a lower level chosen. With exact integrals, `incore 4` keeps $\langle ab|cd\rangle$ on disk, and `incore 3` for a
closed-shell RHF reference also $(ia|bc)$; they are read in batches in every Davidson step.
The level is chosen from `maxcore` as for the ground state. The results are the same. Benzene,
cc-pVDZ, 3 singlet states, `symmetry auto`, 8 threads: 5.7 GB and 23 s at level 5, 2.9 GB and
30 s at level 4; most of the rest is $\bar H$. RI and Cholesky runs do not hold these integrals;
below level 5 only their Davidson space is on disk.

## Limitations

- RHF: EE (singlets or triplets), IP and EA (doublets); DIP and DEA need a spinor
  reference.
- Transition moments for EE only: no Dyson orbitals (IP, EA), no velocity gauge.
  Dipole moments of a state (`dipole`; EE: together with `GRAD`) and
  gradients for EE, IP and EA only.
- Spinor references keep $\langle ia||bc\rangle$ in memory at every level. Gradients run at
  [`incore` 5 to 3](../gradients.md#memory-and-incore-levels), the Fock-space and STEOM
  methods at `incore 5` only.
- Roots with no component in the principal space are not found (see above).
