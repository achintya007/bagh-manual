# CCSDT(Q)

## What it computes

CCSDT followed by the perturbative correction for connected quadruple excitations, (Q),
for closed-shell and open-shell references:

- RHF (non-relativistic or SFX2C1e): closed-shell CCSDT, then (Q) over the alpha and beta
  spin orbitals;
- DHF, X2CAMF and UHF: (Q) over spinors, complex.

The CCSDT part is the [CCSDT](ccsdt.md) method unchanged. The output lists the MP2 (start) and
CCSDT correlation energies, the two quadruples corrections [Q] and (Q), and the CCSDT(Q)
correlation and total energies. The CCSDT(Q) energy contains (Q); [Q] is listed for
comparison.

## Theory and references

With the converged doubles and triples of CCSDT, canonical Hartree-Fock orbitals and
$D_{ijkl}^{abcd} = \varepsilon_i + \varepsilon_j + \varepsilon_k + \varepsilon_l
 - \varepsilon_a - \varepsilon_b - \varepsilon_c - \varepsilon_d$,

$$
E_{[Q]} = \frac{1}{576} \sum_{ijklabcd}
  \frac{(L_d)^*\,(M_c + M_d)}{D_{ijkl}^{abcd}},
\qquad
E_{(Q)} = \frac{1}{576} \sum_{ijklabcd}
  \frac{(L_d + M_c)^*\,(M_c + M_d)}{D_{ijkl}^{abcd}} .
$$

$\mathcal{A}$ being the sum over the $4!\,4!$ signed permutations of $ijkl$ and $abcd$,

$$
\begin{aligned}
M_c &= \tfrac{1}{24}\mathcal{A}\Big[\sum_e \langle cd\|ke\rangle\, t_{ijl}^{abe}
  - \sum_m \langle cm\|kl\rangle\, t_{ijm}^{abd}\Big], \\
M_d &= \mathcal{A}\Big[-\tfrac14 \sum_{me} \langle am\|ie\rangle\, t_{mk}^{bc} t_{jl}^{ed}
  + \tfrac1{16}\sum_{mn} \langle mn\|ij\rangle\, t_{ml}^{ad} t_{nk}^{bc}
  + \tfrac1{16}\sum_{ef} \langle ab\|ef\rangle\, t_{jk}^{fc} t_{il}^{ed}\Big], \\
L_d &= \tfrac{1}{16}\mathcal{A}\big[\langle ab\|ij\rangle\, t_{kl}^{cd}\big] .
\end{aligned}
$$

The left vector $L_d$ contains $\langle ab\|ij\rangle$, not its complex conjugate; the two are
equal for real orbitals only, and only this one gives an energy that does not depend on
the phases of the spinors.

- Y. J. Bomble, J. F. Stanton, M. Kállay and J. Gauss, *J. Chem. Phys.* **123**, 054101
  (2005).

Checked against the RHF-CCSDT(Q) of pyscf 2.15 (water 6-31G, all electron, frozen core and
SFX2C1e; N$_2$ STO-3G).

## Supported cases

<!-- GENERATED:method:CCSDT(Q) -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

## Keywords used

Those of [CCSDT](ccsdt.md) and the [run settings](../run_settings.md). The (Q) step has no
keywords of its own.

## Example

```{literalinclude} ../examples/water_ccsdt_q.inp
:language: text
```

## Cost and practical advice

- (Q) costs $O(o^4 v^5)$ once ($o$, $v$ counted in spin orbitals), after CCSDT iterations of
  $O(o^3 v^5)$ each. It loops over the occupied quadruples $i<j<k<l$ and stores only the
  virtual quadruples $a<b<c<d$ of the current one, $\tfrac1{24} v^4$ numbers. For RHF the two
  quadruples related by exchanging alpha and beta are computed once.
- As many quadruples run at the same time as `maxcore` allows, one per thread; when only a
  few fit, one at a time with threaded matrix products. The result does not depend on
  this beyond rounding.
- [Incore levels](../run_settings.md): the converged triples and doubles are in memory at both
  levels.
  - level 5: also $\langle ab\|ef\rangle$ (exact integrals) and the intermediate
    $W_{ij}^{abc,e} = P(c/ab) \sum_f \langle ab\|ef\rangle t_{ij}^{fc}$ of all $j$ for one
    $i$, up to $\tfrac16 o v^4$ numbers;
  - level 4: both are on disk, $W$ being built for as many pairs at a time as fit.
- RI and Cholesky: $\langle ab\|ef\rangle$ is never stored; its rows are made from the factors
  when $W$ is built. $\langle ie\|ab\rangle$ is built once and kept in memory.
- With `symmetry auto` (or a group) every quantity is stored and contracted by symmetry
  blocks, see [Symmetry](../symmetry.md). For RHF the spin is such a symmetry, also without
  point group.

## Limitations

- Canonical Hartree-Fock orbitals only: ROHF references are refused (the $f_{ia}$ terms are
  not included).
- No gradients or properties.
