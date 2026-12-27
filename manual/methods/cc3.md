# CC3

## What it computes

The CC3 ground-state energy: coupled cluster with singles and doubles and an
iterative approximation to the triples, for a closed-shell reference:

- RHF (non-relativistic or SFX2C1e): closed-shell (spin-adapted) CC3;
- DHF and X2CAMF: spin-orbital CC3 over Kramers-paired spinors, complex.

The CCSD part of every iteration is the [CCSD](ccsd.md) method's (same keywords and
convergence settings); the output lists the MP2 (start) and CC3 correlation energies
and the CC3 total energy.

With `polar ground` the LR-CC3 dipole polarisability $\alpha(\omega)$ follows the
energy, for the same references and integrals
([Properties](../properties.md#lr-cc3)). It uses the CC3 $\Lambda$ amplitudes (the
multipliers of the CC3 Lagrangian), solved after the amplitudes.

## Theory and references

CC3 solves the CCSD equations with the triples terms added, and approximates the
triples by their lowest order in the fluctuation potential, with the singles to all
orders. With $\hat H = e^{-T_1} H e^{T_1}$ (the $T_1$-transformed Hamiltonian) and
canonical Hartree-Fock orbitals,

$$
\Omega_{\mu_1} \mathrel{+}= \langle\mu_1|[H, T_3]|0\rangle, \qquad
\Omega_{\mu_2} \mathrel{+}= \langle\mu_2|[\hat H, T_3]|0\rangle, \qquad
t_{ijk}^{abc} = \frac{\langle\mu_3|[\hat H, T_2]|0\rangle}
 {\varepsilon_i + \varepsilon_j + \varepsilon_k - \varepsilon_a - \varepsilon_b
 - \varepsilon_c}.
$$

For RHF the triples are the $W$ of [CCSD(T)](ccsd_t.md) with $T_1$-dressed
integrals, $t_{ijk}^{abc} = \mathcal{P}\left[\sum_f \widehat{(ai|bf)}\, t_{kj}^{cf}
 - \sum_m \widehat{(ai|mj)}\, t_{mk}^{bc}\right]/D_{ijk}^{abc}$, and they enter the
singles as $\sum_{jkbc}(t_{ijk}^{abc} - t_{ijk}^{cba}) L_{jbkc}$
($L_{jbkc} = 2(jb|kc) - (jc|kb)$) and the doubles through the dressed $\hat f_{kc}$,
$\widehat{(bc|kd)}$ and $\widehat{(kj|lc)}$. For spinors the spin-orbital form is
used; both are written out in the Python reference
(`bagh/methods/cc3/reference_impl.py`).

The $\Lambda$ equations are those of [CCSD](ccsd.md) at the CC3 amplitudes,
plus the derivative of the triples terms with respect to the amplitudes,
$\partial(\lambda \cdot x)/\partial t$. They are evaluated in reverse, with the
triples multipliers $\lambda_{ijk}^{abc}$ built one occupied triple at a time like
the triples. The derivative with respect to $t_1$ goes through the $T_1$ dressing of
the integrals. The CC3 Lagrangian is stationary at the converged multipliers.

- H. Koch, O. Christiansen, P. Jorgensen, A. M. Sanchez de Meras and T. Helgaker,
  *J. Chem. Phys.* **106**, 1808 (1997).
- O. Christiansen, H. Koch and P. Jorgensen, *J. Chem. Phys.* **103**, 7429 (1995).

The closed-shell energies agree with miniccpy (Piecuch group) to $10^{-8}\ E_h$; the
spin-orbital equations on the spin orbitals of an RHF reference give the closed-shell
energy, also with complex orbital phases.

## Supported cases

<!-- GENERATED:method:CC3 -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 5, 4, 3, 2 |
| Properties | [polarisability](../properties.md#lr-cc3) (ground) |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel<br>RHF: exact, ri, cd<br>DHF: none<br>X2CAMF: none<br>UHF: none<br>(others: symmetry-adapted orbitals, C1) |
<!-- END GENERATED -->

## Keywords used

Those of [CCSD](ccsd.md) (`cc_convergence`, `cc_convergence_r`, `cc_max_cycle`,
`diis`, `diis_space`, `fc`, `fc_no`, `hamiltonian`) and the
[run settings](../run_settings.md). CC3 has no keywords of its own.

## Example

```{literalinclude} ../examples/water_cc3.inp
:language: text
```

## Cost and practical advice

- Each iteration costs that of CCSD plus $O(o^3 v^4)$ for the triples, about two to
  three times a (T) step; CC3 typically needs as many iterations as CCSD.
- The triples are never stored. They are built for one occupied triple
  $i \ge j \ge k$ (spinor: $i > j > k$) at a time as a $v^3$ array, and the five
  orderings of $(i, j, k)$ that follow from it by permutation symmetry are not
  computed again. The third indices $k$ of each pair $(i, j)$ run in parallel; the
  result does not depend on the number of threads.
- With symmetry (RHF; exact integrals at incore 5, RI or Cholesky at incore 5 to 3) the
  triples, the integrals and the amplitudes are kept in symmetry blocks, so only the
  blocks allowed by the point group are stored and multiplied. With RI or Cholesky the
  $T_1$-dressed integrals are formed from the dressed 3-centre factors, so no
  four-virtual array is formed; the $o v^3$ integrals are built one occupied orbital at a
  time, and at incore level 3 they are written to disk and read back for each pair of
  occupied orbitals. The bookkeeping per occupied triple is fixed, so the gain grows with the
  basis: about two-fold for N$_2$ cc-pVTZ ($D_{2h}$), while for very small bases the
  dense kernel is faster. The same holds for $\Lambda$ (about two-fold in time and four-fold
  in memory for N$_2$ cc-pVTZ).
- Spinors: the triples are also antisymmetric in the virtual indices. The kernel uses
  this by packing antisymmetric virtual pairs ($b < c$) in the integrals, $t_2$ and
  the triples, which halves the $o v^4$ matrix products. It computes only the virtual
  triples $a < b < c$, and it forms the terms that depend only on the third occupied
  index once per index instead of once per ordering. With $i > j > k$ this gives about
  a two-fold speed-up of the triples. The symmetry kernel
  packs the pairs in the same way. With RI, X2CAMF and 4 threads, water takes 2.3 s (dense
  2.8 s) in cc-pVDZ, and 13 s and 370 MB (dense 24 s and 1140 MB) in aug-cc-pVDZ.
- The $T_1$-dressed integral blocks are formed every iteration from the integrals of
  all active orbitals: the Mulliken array ($n^4$ for $n$ active orbitals) with exact
  integrals, the 3-centre factor ($n^2 N_\mathrm{aux}$) with RI or Cholesky. RI or
  Cholesky integrals are the practical choice beyond small molecules.
- Memory: that of CCSD, the active integrals, two $o v^3$ and two $o^3 v$ dressed
  blocks, and a few $v^3$ arrays per thread. The energy runs at incore levels 5 to 2:
  at 4 and below the exact array of all active orbitals is read from disk row by row,
  at 3 and below the dressed $o v^3$ blocks are written to disk every iteration and
  the triples read them in batches of occupied indices, at 2 the dressed $L_{vv}$
  and the $o^2 v^2$ integrals of the triples are on disk too. The result does not
  depend on the level.

## Limitations

- Response properties: the ground-state polarisability (LR-CC3) only; no densities or
  gradients yet.
- Lambda and LR-CC3 keep everything in memory (incore level 5 memory).
- Symmetry kernel: energies (closed-shell and spinor references), and closed-shell
  $\Lambda$ and undamped LR-CC3; exact integrals at incore level 5 (where the
  four-virtual integrals are in memory), RI or Cholesky at levels 5 to 3. At the other
  levels, for spinor $\Lambda$ and LR-CC3, and for damped LR-CC3, `symmetry auto` uses
  the symmetry-adapted orbitals in the dense kernel.
- Canonical Hartree-Fock orbitals only.
