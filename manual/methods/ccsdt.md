# CCSDT and EOM-CCSDT

## What it computes

- `CCSDT`: the coupled-cluster ground-state energy with all single, double and
  triple excitations.
- `EE-EOM-CCSDT`: CCSDT, then excitation energies from the equation-of-motion (linear
  response) CCSDT eigenvalue problem in the space of single, double and triple
  excitations.
- `IP-EOM-CCSDT`, `EA-EOM-CCSDT`: ionization and electron-attachment energies of the
  CCSDT ground state (1h + 2h1p + 3h2p, and 1p + 2p1h + 3p2h).
- `DIP-EOM-CCSDT`, `DEA-EOM-CCSDT`: double ionization and double electron-attachment
  energies (2h + 3h1p + 4h2p, and 2p + 3p1h + 4p2h).

With RHF, `CCSDT` and `IP-EOM-CCSDT` use closed-shell (spin-adapted) equations over spatial
orbitals, with and without point-group symmetry: much less memory and time, and every IP state is
a doublet listed once. The other sectors and `eom_hbar ccsd` use the alpha and beta spin orbitals
of every orbital (real). DHF and X2CAMF use spinors (complex). The output lists the MP2
(start) and CCSDT correlation energies and, for the EOM
methods, the state table of [EOM-CCSD](eom_ccsd.md) (for IP / EA / DIP / DEA the
energies are those of the ionized or attached states relative to the CCSDT ground
state). With RHF spin orbitals the
singles labels name them, e.g. `5a -> 6b` (orbital 5, spin alpha, to orbital 6,
spin beta), and singlet and triplet states appear together (each triplet three times, each
doublet of IP and EA twice).

## Theory and references

The $T_1$ amplitudes are folded into the Hamiltonian, $\hat H = e^{-T_1} H e^{T_1}$, so
the residuals

$$
\Omega_\mu = \langle \mu | e^{-T_2 - T_3} \hat H e^{T_2 + T_3} | 0 \rangle ,
\qquad \mu = \text{singles, doubles, triples},
$$

contain $T_2$ and $T_3$ only and are at most quadratic in them. Every term is an
intermediate (the bare $\hat H$ plus a contraction of $\hat H$ with $T_2$ or $T_3$)
contracted with $T_2$ or $T_3$. The amplitudes are updated with the orbital-energy
denominators and DIIS, as for [CCSD](ccsd.md).

The EOM-CCSDT excitation energies are the eigenvalues of the CCSDT Jacobian
$\partial\Omega_\mu / \partial t_\nu$. Its product with a trial vector $R = (R_1, R_2,
R_3)$ reuses the intermediates of the ground state: the $R_1$ part is the change of
$\hat H$ under $T_1 \to T_1 + R_1$, and the $R_2$, $R_3$ parts are the same
contractions with $R$ in place of $T$. One product costs about 1.7 CCSDT residuals.
The eigenvalues come from the non-Hermitian Davidson solver of EOM-CCSD, started on the
lowest singles, with the same extra roots against skipped states (not for RHF).

IP, EA, DIP and DEA-EOM-CCSDT use the same similarity-transformed Hamiltonian
$\bar H = e^{-T} H e^{T}$: its one- and two-body blocks are the intermediates of the
EE equations, and its three-body part enters through intermediates built from the trial
vector, as in the IP/EA-EOM-CCSDT equations of Gour and Piecuch. The equations agree
with an evaluation of $\bar H$ over all determinants of small systems in every sector.
Compared with BAGH 0.x, IP-EOM-CCSDT has one more term (the coupling
$-\tfrac{1}{12} \mathcal{A}\, f_{me} r_m t_{ijk}^{ebc}$ of the 1h vector to the 3h2p
space), which BAGH 0.x leaves out.

With `eom_hbar ccsd` (IP, EA, DIP and DEA-EOM-CCSDT) the ground state is CCSD instead of
CCSDT: $T_3 = 0$, and $\bar H$ is that of CCSD, while the target states keep their
triples (3h2p, 3p2h, 4h2p, 4p2h). For EA and DEA these are the EA-EOM-CCSD(3p-2h) and
DEA-EOM-CCSD(4p-2h) methods of Gour and Piecuch and of Shen and Piecuch. The ground
state then costs as much as CCSD and stores no triples amplitudes; the reported
ground-state energy is the CCSD one.

- J. Noga and R. J. Bartlett, *J. Chem. Phys.* **86**, 7041 (1987).
- G. E. Scuseria and H. F. Schaefer, *Chem. Phys. Lett.* **152**, 382 (1988).
- K. Kowalski and P. Piecuch, *J. Chem. Phys.* **115**, 643 (2001).
- S. A. Kucharski, M. Wloch, M. Musial and R. J. Bartlett, *J. Chem. Phys.* **115**,
  8263 (2001).
- J. R. Gour, P. Piecuch and M. Włoch, *J. Chem. Phys.* **123**, 134113 (2005);
  J. R. Gour and P. Piecuch, *J. Chem. Phys.* **125**, 234107 (2006) (IP- and
  EA-EOM-CCSDT).
- J. Shen and P. Piecuch, *J. Chem. Phys.* **138**, 194102 (2013) (DIP, 4h2p);
  *J. Chem. Phys.* **141**, 244104 (2014) (DEA, 4p2h).

The equations were checked against an evaluation of $e^{-T} H e^{T}$ over all
determinants of small systems, with general complex integrals; the RHF energies agree
with PySCF's closed-shell CCSDT to $10^{-10}\ E_h$, and for spin-free Hamiltonians the
RHF and spinor results are the same.

## Supported cases

<!-- GENERATED:method:CCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

EE-EOM-CCSDT:

<!-- GENERATED:method:EE-EOM-CCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

IP-EOM-CCSDT:

<!-- GENERATED:method:IP-EOM-CCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

EA-EOM-CCSDT:

<!-- GENERATED:method:EA-EOM-CCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

DIP-EOM-CCSDT:

<!-- GENERATED:method:DIP-EOM-CCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

DEA-EOM-CCSDT:

<!-- GENERATED:method:DEA-EOM-CCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

## Keywords used

Those of [CCSD](ccsd.md) for the amplitudes (`cc_convergence`, `cc_convergence_r`,
`cc_max_cycle`, `diis`, `diis_space`, `fc`, `fc_no`, `hamiltonian`) and of
[EOM-CCSD](eom_ccsd.md) for the roots (`nroots`, `eom_convergence`, `eomconv_r`,
`eom_max_cycle`), and the [run settings](../run_settings.md).

## Example

```{literalinclude} ../examples/water_eom_ccsdt.inp
:language: text
```

The same molecule with DIP-EOM-CCSDT (method `IP-EOM-CCSDT`, `EA-EOM-CCSDT` or
`DEA-EOM-CCSDT` for the other sectors):

```{literalinclude} ../examples/water_dip_eom_ccsdt.inp
:language: text
```

## Cost and practical advice

- For RHF the closed-shell equations need $\tfrac12 O^3 V^5$ and
  $2\,O^4 V^4$ multiplications per iteration, with $O$ and $V$ counted in spatial orbitals, and
  store $\tfrac16 O^3 V^3$ triples amplitudes. The points below on stored integrals and
  amplitudes describe the spin-orbital programs; the levels 5 and 4 mean the same.
- Each iteration of the spin-orbital programs costs $O(o^3 v^5)$ (the four-virtual ladder of
  the triples) and
  $O(o^4 v^4)$; with $o$ and $v$ counted in spin orbitals.
- Only the unique triples amplitudes are stored, $t_{ijk}^{abc}$ with $i<j<k$ and
  $a<b<c$, 36 times fewer than the full array; the triples residual is built for one
  occupied triple at a time, with the occupied triples spread over the threads. The
  result does not depend on the number of threads beyond rounding.
- Memory ([incore levels](../run_settings.md), chosen automatically from `maxcore` as
  for every method):
  - level 5: everything in memory: the antisymmetrized integrals of all active spin
    orbitals ($n^4$ for $n$ active spin orbitals; RI / Cholesky: see below) and their
    $T_1$-dressed copy, the
    triples amplitudes with `diis_space` DIIS copies of them, and for EE-EOM-CCSDT the
    vectors of the Davidson space (twice `max_space` vectors, default 60, of the length of
    the triples space of the sector, by far the largest array; a smaller `max_space` saves memory at
    the cost of more iterations);
  - level 4: the copies of the triples are on disk (the DIIS history and the Davidson
    space; the current amplitudes, the residual and a few trial vectors stay in memory),
    and so are $\langle ab||cd\rangle$ and its dressed copy, read in batches of rows. For
    the EOM methods the start vectors and (not for RHF) the extra roots of the solver stay in
    memory, so the saving is largest with many Davidson vectors (large `max_space`);
  - the doubles always stay in memory: if level 4 does not fit, the run stops before it
    starts and says how much memory it needs.

  Frozen core (the default) reduces $n$. The results do not depend on the level.
- With RI or Cholesky integrals no integral with three or four virtual indices is
  stored: the $T_1$ dressing is applied to the three-centre factors, and every block and
  intermediate with three or four virtual indices is built from the factors when it is
  needed, for one occupied orbital (or one row of virtual pairs) at a time. The memory is
  then set by the triples and the doubles, and the integrals scale as $n^2 N_\text{aux}$
  instead of $n^4$; the extra work is of lower order than the triples ladder (water
  aug-cc-pVDZ: 17 s with RI against 15 s with exact integrals, with a quarter less
  memory). The level makes no difference to the factors; level 4 puts only the copies of
  the triples on disk.
- With `symmetry auto` (or a D2h subgroup) CCSDT and EE-EOM-CCSDT run in symmetry blocks:
  integrals (or the RI / Cholesky factors), amplitudes, intermediates and the triples are
  stored only where the point group allows them, and each block is contracted on its own.
  The closed-shell equations of RHF use the irreps of the spatial orbitals: each irrep of the
  ionized orbital is solved separately, and each doublet is labelled with its irrep. In the
  other sectors of RHF the spin orbitals also carry their spin, so blocks that change $S_z$ are
  never stored. EE-EOM-CCSDT solves each symmetry of the excitation separately (for RHF also
  the $M_S = \pm 1$ excitations) and reports the lowest `nroots` over all of them, each
  labelled with its irrep. IP, EA, DIP and DEA-EOM-CCSDT do the same with the symmetry of
  the removed or added electrons (for RHF the states of each $M_S$ separately: $\pm 1/2$
  for IP / EA, $0, \pm 1$ for DIP / DEA). The energies do not depend on symmetry beyond
  rounding.
- IP / EA / DIP / DEA-EOM-CCSDT keep the trial vectors in full (all orderings of their
  indices) during a product. They form no block of $\bar H$ with three virtual indices:
  those terms are applied for one occupied orbital at a time (with RI or Cholesky made
  from the factors), once per product. The triples part is the largest term,
  $O(o^3 v^4)$ (IP) to $O(o^2 v^5)$ (DEA) per product. When the Davidson iterations
  dominate (water cc-pVDZ), `eom_hbar ccsd` saves little time; it pays when the CCSDT
  ground state, $O(o^3 v^5)$ per iteration, is the larger part. EA and DEA have few
  principal (1p, 2p) components in small bases: then fewer than `nroots` states are
  found.
