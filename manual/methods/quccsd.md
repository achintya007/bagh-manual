# qUCCSD and EE-qUCCSD

## What it computes

`QUCCSD` computes the ground-state correlation energy with quadratic unitary coupled
cluster with singles and doubles. `EE-QUCCSD` computes excitation energies from the
qUCCSD-based polarization propagator: the lowest `NRoots` eigenvalues of a Hermitian
matrix in the space of single and double excitations.

With a DHF or X2CAMF reference the equations run over spinors (spin-orbit coupling
included; complex integrals), and EE-qUCCSD gives all states together (a triplet
appears as three roots, split by spin-orbit coupling). With an RHF reference they run
in closed-shell (spin-adapted) form, and EE-qUCCSD gives singlets or triplets
(`ucc_spin`). `spinorbital` on the `!` line runs the spin-orbital equations on the RHF
orbitals instead, as BAGH 0.x does (singlets and triplets together; slower).

The closed-shell equations are generated from the spin-orbital ones by spin
integration (`tools/spin_adapt/gen_quccsd.py`), keeping their factorisation: each
spin-orbital intermediate becomes one or two spatial arrays. The same generator writes
the C++ kernel (closed shell and spinors): one BLAS contraction per term, with the
terms that depend only on the integrals (and, in the Davidson, on the amplitudes)
computed once.

With a symmetry-adapted reference (`symmetry auto`; the default is `none`; Abelian point groups
for RHF, their double groups for DHF and X2CAMF) the same programs run on
block-sparse tensors, keeping only the blocks the point group allows. EE-qUCCSD then
solves one irrep (double-group irrep for spinors) at a time and reports the lowest
`NRoots` over all of them, each labelled with its irrep. Energies and roots equal those
without symmetry. Ethylene/cc-pVTZ (D2h), ground state on one core: 2.4 s and 0.66 GB
with symmetry, 13.7 s and 5.1 GB without.

RI (`DF true`) and Cholesky (`CD true`) integrals are accepted. Then the blocks with
three and four virtual indices, (ia|bc) and (ab|cd) (spinors: their antisymmetrized
forms), are not formed as such. Every contraction with one of them is evaluated from the
3-index factors $L^P_{ov}$ and $L^P_{vv}$, by whichever of three routes counts the
fewest operations among those that fit in the free memory:

- *stored*: the block is assembled once and kept (only (ia|bc), and only at `incore 5`);
- *batched*: the block is assembled for a batch of one of its indices at a time and
  contracted at once, so (ab|cd) is never held (the particle-particle ladder without
  $v^4$ memory);
- *direct*: the amplitudes are contracted with one factor and the result with the
  other, the cheaper order chosen per term (no four-index integral at all, but an
  intermediate with the auxiliary index that must fit in memory).

Which route each contraction took, with its count and time, is in the result's
metadata (`factored_routes`). The choice depends only on operation counts and free
memory, never on the result: all routes give the same energies to round-off.

Properties, as in BAGH 0.x, through the ADC(2) intermediate state representation with
the qUCCSD amplitudes and eigenvectors (see [Properties](../properties.md)):
`dipole unrelaxed` gives the ground-state dipole of the qUCCSD density and, with
EE-qUCCSD, the transition moments, oscillator strengths and dipoles of the states;
`polar` gives ground- and excited-state polarisabilities $\alpha(\omega)$ from the
full EE-qUCCSD matrix. All of these work for RHF singlets and triplets (closed shell) and
spinors, with exact, RI or Cholesky integrals, with and without symmetry.

## Theory and references

qUCCSD keeps the energy and the amplitude equations of unitary coupled cluster
(Baker-Campbell-Hausdorff expansion) up to fourth order in perturbation theory. The
excited-state matrix is the polarization propagator built on the qUCCSD amplitudes,
with singles-singles terms to third order and doubles-doubles terms to first order.
Cite:

- J. Liu, A. Asthana, L. Cheng, D. Mukherjee, *J. Chem. Phys.* **148**, 244110 (2018)
  (qUCCSD);
- J. Liu, L. Cheng, *J. Chem. Phys.* **155**, 174102 (2021) (qUCCSD-based
  polarization propagator).

## Supported cases

<!-- GENERATED:method:QUCCSD -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 5, 3 |
| Properties | dipole (unrelaxed) |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

<!-- GENERATED:method:EE-QUCCSD -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 5, 3 |
| Properties | dipole (unrelaxed), [polarisability](../properties.md#adc2-and-ee-quccsd-polarisabilities) (ground, excited) |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

## Keywords used

Choose the reference as for other methods (`DHF` on the `!` line, or `%reference
x2camf`; RHF by default). With RHF, `ucc_spin` selects singlets or triplets, and
`spinorbital` on the `!` line (keyword `spin_orbital`) the spin-orbital equations.
Properties: `dipole unrelaxed`, and with EE-qUCCSD `polar`, `polar_freq`,
`polar_damping`, `polar_states`, `polar_convergence` (with excited-state
polarisabilities the roots are converged to at least $10^{-10}$ Eh, residual $10^{-7}$).
Excited states read `nroots` and the Davidson settings
[`ucc_convergence`, `ucc_convergence_r`, `ucc_max_cycle`](../input/keywords.md) (start
vectors and extra roots as in [EOM-CCSD](eom_ccsd.md)); the
ground state reads `cc_convergence`, `cc_convergence_r` and `cc_max_cycle`. Frozen
core: `fc`.

The singles weight printed for each state is |r1|^2 in the normalised excitation
vector (orthonormal determinants), so singlet and triplet weights of the closed-shell
equations equal those of the spin-orbital ones.

## Example

```{literalinclude} ../examples/water_ee_quccsd.inp
:language: text
```

## Cost and practical advice

The ground state scales as N^6 per iteration. Each Davidson step of the excited states
scales as N^6. The closed-shell equations are several times faster than `spinorbital`.
Water ground state, C++ kernel vs Python reference: 1.1 s vs 3.7 s (cc-pVTZ), 4.1 s vs
29 s (aug-cc-pVTZ).

With exact integrals everything is held in memory: for spinors the antisymmetrized
four-index integrals (complex), for RHF the spatial blocks (ab|cd) etc., so exact
integrals suit small molecules. RI and Cholesky remove the $v^4$ block and, at
`incore 3`, the $o v^3$ block too, keeping only the factors (see above). The
[incore level](../run_settings.md) is chosen from `maxcore`, or set with `incore`:

- `incore 5`: (ia|bc) may be assembled and kept when that is the cheapest route;
- `incore 3`: (ia|bc) is never assembled whole (RI and Cholesky only).

The memory estimate is the least the kernel runs in; with more memory available the
routes use it. Ethylene, cc-pVTZ, ground state on one core (RI):

| | time | peak memory |
|---|---|---|
| exact integrals, no symmetry | 19 s | 5.0 GB |
| RI, `incore 5`, no symmetry | 14 s | 4.7 GB (1.9 GB with `maxcore` at the estimate, 13 s) |
| RI, `incore 3`, no symmetry | 16 s | 3.5 GB (0.83 GB with `maxcore` at the estimate, 15 s) |
| exact integrals, D2h | 5.3 s | 0.65 GB |
| RI, `incore 5`, D2h | 2.7 s | 0.61 GB (0.26 GB with `maxcore` at the estimate) |
| RI, `incore 3`, D2h | 3.6 s | 0.46 GB (0.11 GB with `maxcore` at the estimate) |

## Limitations

- No gradients, so dipoles are unrelaxed only. The properties run in the Python
  reference (also with the C++ backend): small molecules only.
- RI for DHF uses one auxiliary basis for the large and small components; its error is
  that of RI with the chosen `auxbasis` (Cholesky converges to the exact integrals as
  `cd_threshold` is lowered).
