# CCSD(T)

## What it computes

CCSD followed by the perturbative triples correction (T), for a closed-shell
reference:

- RHF (non-relativistic or SFX2C1e): closed-shell (spin-adapted) (T);
- DHF and X2CAMF: spin-orbital (T) over Kramers-paired spinors, complex.

The CCSD part is the [CCSD](ccsd.md) method unchanged (same keywords, incore
levels, integrals and symmetry kernel). The output lists the MP2 (start), CCSD,
(T) and CCSD(T) correlation energies and the CCSD(T) total energy.

With RHF, DHF and X2CAMF references (exact, RI or Cholesky integrals) CCSD(T)
also has analytic nuclear gradients (`task gradient`, `geomopt`) and relaxed and unrelaxed dipole
moments (`dipole`); see the section *Gradients and properties* below.

## Theory and references

With converged CCSD amplitudes and canonical Hartree-Fock orbitals,

$$
E_{(T)} = \frac{1}{36} \sum_{ijkabc} \frac{W_{ijk}^{abc}\,
  \left(W_{ijk}^{abc} + V_{ijk}^{abc}\right)^*}{D_{ijk}^{abc}},
\qquad D_{ijk}^{abc} = \varepsilon_i + \varepsilon_j + \varepsilon_k
 - \varepsilon_a - \varepsilon_b - \varepsilon_c ,
$$

for spinor references, with the connected triples
$W = P(i/jk)P(a/bc)\left[-\sum_e t_{jk}^{ae}\langle ie\|bc\rangle^*
 + \sum_m t_{im}^{bc}\langle am\|jk\rangle\right]$ and the disconnected part
$V = P(i/jk)P(a/bc)\, t_i^a \langle jk\|bc\rangle^*$. For RHF the closed-shell form

$$
E_{(T)} = \frac13 \sum_{ijk}\sum_{abc} W_{abc}^{ijk}\,
 \frac{4X_{abc} + X_{bca} + X_{cab} - 2X_{acb} - 2X_{bac} - 2X_{cba}}{D_{ijk}^{abc}},
\qquad X = W + V ,
$$

with $W_{abc}^{ijk} = \mathcal{P}\left[\sum_f (ia|bf) t_{kj}^{cf}
 - \sum_m (ia|jm) t_{mk}^{bc}\right]$ ($\mathcal{P}$: the six simultaneous
permutations of $(ia)$, $(jb)$, $(kc)$) and
$V_{abc}^{ijk} = (jb|kc)t_i^a + (ia|kc)t_j^b + (ia|jb)t_k^c$, is used, as in BAGH 0.x
and pyscf.

- K. Raghavachari, G. W. Trucks, J. A. Pople and M. Head-Gordon, *Chem. Phys. Lett.*
  **157**, 479 (1989).
- A. P. Rendell, T. J. Lee and A. Komornicki, *Chem. Phys. Lett.* **178**, 462 (1991)
  (closed-shell algorithm).
- T. D. Crawford and H. F. Schaefer III, *Rev. Comput. Chem.* **14**, 33 (2000)
  (spin-orbital form).
- G. E. Scuseria, *J. Chem. Phys.* **94**, 442 (1991); J. Gauss and J. F. Stanton,
  *J. Chem. Phys.* **103**, 3561 (1995) (CCSD(T) gradients).

## Gradients and properties

CCSD(T) is treated as a Lagrangian: the CCSD $\Lambda$ equations get the source terms
of (T) (from $\partial E_{(T)}/\partial t_1$ and $\partial E_{(T)}/\partial t_2$),
and the one- and two-particle response densities of CCSD get the (T) terms (their
occupied-occupied, virtual-virtual and virtual-occupied one-particle blocks and the
$ovov$, $ooov$ and $ovvv$ two-particle blocks); the closed-shell formulas are those
of pyscf (`ccsd_t_lambda`, `ccsd_t_rdm` with `for_grad=True`). Orbital response and
derivative integrals are those of the [CCSD gradient](../gradients.md). The
occupied-occupied and virtual-virtual (T) blocks are kept in full (not only their
diagonals), so the unrelaxed density is the derivative of the energy at fixed
orbitals, and the unrelaxed dipole is its expectation value; the relaxed dipole is
the finite-field derivative of the CCSD(T) energy.

The (T) terms are computed once, before $\Lambda$: a loop over ordered occupied pairs
$(p, q)$ builds $W$ and $V$ for all third occupied indices, about ten times the work
of the (T) energy ($O(o^3 v^4)$), with three $o v^3$ arrays for the current pair and
$(ia|bc)$ in memory. Everything is in memory (incore level 5), as for the CCSD
gradient. With `symmetry` the CCSD amplitudes, the (T) energy and the (T) terms of
$\Lambda$ and the densities come from the symmetry kernels: for each ordered occupied
pair only the virtual triples symmetry allows are stored and computed (about $1/h$ of the
work and memory for $h$ irreducible representations or $m_j$ values; ethylene cc-pVTZ,
D2h: 1.0 s instead of 4.6 s; water cc-pVDZ, X2CAMF: 0.7 s instead of 4.2 s). The pairs
run in parallel as far as `maxcore` allows. $\Lambda$ and the densities then use the
symmetry blocks as for CCSD ([CCSD](ccsd.md)); the orbital response runs without
symmetry on the symmetry-adapted orbitals.

Checked against pyscf (energies, gradient to $7\times10^{-8}\ E_h/a_0$ - pyscf's CC
gradient is the less accurate one -, dipoles to $6\times10^{-9}\ e a_0$) and
four-point finite differences of BAGH energies (all electron, frozen core and RI:
$2\times10^{-9}\ E_h/a_0$); Cholesky (`cd_threshold 1e-6`) is within
$10^{-8}\ E_h/a_0$ of the exact-integral gradient (water).

Spinor references (DHF, X2CAMF): the spin-orbital (T) terms, with
$t^{(c)}_3$, $t^{(d)}_3$ the connected and disconnected triples divided by $D$ and
$m_3 = 2t^{(c)}_3 + t^{(d)}_3$: the $\Lambda$ sources
$\tfrac14\sum t^{(c)*}_3\langle jk\|bc\rangle^*$ and the contractions of
$m_3^*$ with $\langle ie\|cb\rangle^*$ and $\langle jk\|ma\rangle^*$, the full
occupied-occupied and virtual-virtual blocks
$\tfrac1{12}\sum (t^{(c)}_3+t^{(d)}_3)^* t^{(c)}_3$, and pyscf's spin-orbital
(T) two-particle blocks. pyscf's spin-orbital $\Lambda$ sources contract with
unconjugated integrals, which is right only for real orbitals; BAGH's are the
derivatives of $E_{(T)}$ for complex amplitudes (checked by finite differences in
the amplitudes). The triples are built for one first occupied index at a time
($o^2v^3$ complex numbers each, six such arrays). Checked against four-point finite
differences (X2CAMF and DHF, exact and RI: within $4\times10^{-9}\ E_h/a_0$),
finite-field dipoles, and spin-free X2CAMF against the RHF `sfx2c1e` gradient.

## Supported cases

<!-- GENERATED:method:CCSD(T) -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF, ROHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd<br>ROHF: exact, ri, cd |
| Incore levels | 2, 3, 4, 5 |
| Properties | dipole |
| Analytic gradients | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

## Keywords used

Those of [CCSD](ccsd.md) (`cc_convergence`, `cc_convergence_r`, `cc_max_cycle`,
`diis`, `diis_space`, `fc`, `fc_no`, `hamiltonian`) and the
[run settings](../run_settings.md). The (T) step has no keywords of its own.

## Example

```{literalinclude} ../examples/water_ccsd_t.inp
:language: text
```

## Cost and practical advice

- (T) costs $O(o^3 v^4)$ once, after the CCSD iterations ($O(o^2 v^4)$ each). It
  loops over occupied triples $i \ge j \ge k$ (spinor: $i > j > k$), each with all
  virtual triples, the triples spread over the threads (`nthreads`); the result does
  not depend on the number of threads.
- Memory: the amplitudes, $(ia|jk)$ and $(ia|jb)$ (spinor: $\langle ai\|jk\rangle$,
  $\langle ij\|ab\rangle$) in memory, two $v^3$ work arrays per thread, and
  $(ia|bc)$ / $\langle ia\|bc\rangle$ in memory at `incore` 5 and 4, on disk at 3 and 2
  (read in batches of $i$: three batches at a time, as large as `maxcore` allows). $(ab|cd)$ is freed after the CCSD iterations.
- RI and Cholesky: the factors are used in the CCSD iterations; for (T) the block
  $(ia|bc)$ is built from them ($o v^3 N_\mathrm{aux}$, small next to the
  $o^3 v^4$ of the triples): once and kept at `incore` 5 and 4, at `incore 3` row by
  row whenever a batch of $i$ is read, so it is never written to disk (rebuilding
  costs $N_\mathrm{aux}/(o v)$ or less of the triples). At `incore 2` it is built
  once and read from disk.
- With `symmetry auto` (or a group) both CCSD and (T) use symmetry kernels: (T) stores
  the integrals and amplitudes in symmetry blocks and, for each occupied triple,
  computes only the virtual triples whose symmetry allows a nonzero contribution
  (about $1/h^2$ of the work for $h$ irreducible representations or $m_j$ values); see
  [Symmetry](../symmetry.md).

## Limitations

- Canonical Hartree-Fock orbitals only (the $f_{ia}$ terms of the disconnected
  triples are not included).
- Gradients and dipoles: the (T) terms keep $ov^3$ arrays in memory at every
  [incore level](../gradients.md#memory-and-incore-levels); the orbital response has no
  symmetry blocking.
