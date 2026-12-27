# ADC(2): excitation, ionisation and attachment energies

## What it computes

Strict second-order algebraic diagrammatic construction, ADC(2), for

- **EE-ADC(2)**: electronic excitation energies with oscillator strengths (RHF: singlet
  or, with `adc_spin triplet`, triplet states; DHF / X2CAMF: all states, spin–orbit
  coupling included);
- **IP-ADC(2)**: ionisation energies with pole strengths;
- **EA-ADC(2)**: electron attachment energies with pole strengths;
- **DEA-ADC(2)**: double electron attachment energies with pole strengths (states of
  the N+2 electron system from an N electron reference, e.g. a closed-shell dication);

and, with the keyword `cvs`, core excitations (CVS-EE-ADC(2)) and core ionisations
(CVS-IP-ADC(2)) in the core–valence separation. All are computed in the *folded* form:
only the singles (EE: one hole, one particle; IP: one hole; EA: one particle) are
stored, so memory per root is $o\,v$ (EE) instead of $o^2v^2$.

## Theory and references

At second order the block of the ADC matrix between doubles is diagonal, $D$ (orbital
energy differences), so the doubles can be eliminated exactly:

$$
\left[\mathbf{M}_{SS} + \mathbf{M}_{SD}\,(\omega - \mathbf{D})^{-1}\,\mathbf{M}_{DS}\right]
\mathbf{x} = \omega\,\mathbf{x},
\qquad \mathbf{x}_D = (\omega - \mathbf{D})^{-1}\,\mathbf{M}_{DS}\,\mathbf{x} .
$$

The roots are those of the unfolded ADC(2) matrix that are dominated by the singles
(satellites, dominated by the doubles, are not targeted). Each root is a fixed point
$\omega = \lambda_k(\omega)$, solved with Newton steps (bracketed, with regula falsi as
a safeguard) on top of a Davidson diagonalisation at fixed $\omega$; the guesses are
the lowest eigenpairs of $\mathbf{M}_{SS}$, a few more than requested (8 for spin-orbital
references), because the coupling to the doubles can change the order of the states. The singles weight (EE) or pole strength
(IP, EA) is $1/(1 - \mathbf{x}^\dagger\mathbf{M}_\mathrm{eff}'(\omega)\mathbf{x})$.

Oscillator strengths $f = \tfrac{2}{3}\,\omega\,|\langle 0|\hat\mu|k\rangle|^2$ (length
gauge) use the ADC(2) transition density with the normalised eigenvector (singles and
doubles). Its second-order part needs the MP amplitudes $t_1^{(2)}$ and, in full,
$t_2^{(2)}$. Computing $t_2^{(2)}$ costs one $o^2v^4$ particle–particle ladder, more than
the folded ADC(2) itself, so it is left out by default (a note is printed); f then
changes by about 1–3 %. `adc_tdm_t2 true` includes it (as PySCF and adcc do).

With an RHF reference the singlets and triplets are separate, spin-adapted problems
of the same size ($o\,v$ singles). For triplets ($M_S = 0$ component,
$r_{i\alpha}^{a\alpha} = -r_{i\beta}^{a\beta}$) the singles block loses the Coulomb
term $2(ia|jb)$, and the doubles have two independent spin blocks ($\alpha\beta$ and
$\alpha\alpha$). Both fold into one $o^2v^2$ tensor, so a triplet costs the same as a
singlet. Triplet oscillator strengths are zero (the dipole operator is spin-free).

CVS restricts the equations to the core space; it is not a projector. The parts the
CVS approximation drops are never computed. CVS-EE: singles with a core hole, doubles
with exactly one core hole. CVS-IP: one core hole, doubles with at least one core hole.

DEA-ADC(2) works in spin orbitals (an RHF reference through its α and β orbitals, so
singlets and the three triplet components come out together). The principal space is the
pairs $b<c$ of virtual spin orbitals (2p), the doubles are 3p1h. As for the other
sectors, the matrix is strict second order:

$$
(\mathbf{M}_{SS}\,x)_{bc} = (\epsilon_b + \epsilon_c)\,x_{bc}
+ \tfrac12\sum_{de}\langle bc\|de\rangle x_{de}
- \tfrac14\sum_d \left(Z_{bd}\,x_{dc} + Z_{cd}\,x_{bd}\right)
+ \tfrac18\sum_{kl}\Big[\langle kl\|bc\rangle^{*}\sum_{de} t_{kl}^{de} x_{de}
+ t_{kl}^{bc\,*}\sum_{de}\langle kl\|de\rangle x_{de}\Big],
$$

with $Z = Y + Y^\dagger$, $Y_{ab} = \sum_{klc}\langle kl\|ac\rangle^{*}t_{kl}^{bc}$ and the
MP1 amplitudes $t$; the coupling is first order in $\langle bc\|dk\rangle$ and $D_{kbce} =
\epsilon_b + \epsilon_c + \epsilon_e - \epsilon_k$. These equations were derived (and are
tested) from the second-order unitary transform of the Hamiltonian, which reproduces the
EE / EA-ADC(2) matrices term by term. RI / Cholesky never form an array with three or four
virtual indices. For state-specific natural orbitals (`fno_state_density pp-tda(d)`) the
same code gives pp-TDA(D): the 2p eigenvectors of the first-order block, with the
first-order 3p1h doubles at the pp-TDA energy.

- J. Schirmer, *Phys. Rev. A* **26**, 2395 (1982).
- A. B. Trofimov and J. Schirmer, *J. Phys. B* **28**, 2299 (1995) (transition moments).
- J. Schirmer, A. B. Trofimov and G. Stelter, *J. Chem. Phys.* **109**, 4734 (1998)
  (IP/EA).
- A. Dreuw and M. Wormit, *WIREs Comput. Mol. Sci.* **5**, 82 (2015).
- J. Wenzel, M. Wormit and A. Dreuw, *J. Comput. Chem.* **35**, 1900 (2014) (CVS-EE).
- L. S. Cederbaum, W. Domcke and J. Schirmer, *Phys. Rev. A* **22**, 206 (1980) (the
  core–valence separation).

## Supported cases

EE-ADC(2):

<!-- GENERATED:method:EE-ADC(2) -->
|  |  |
|---|---|
| References | RHF, RKS, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>RKS: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>RKS: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 3, 4, 5 |
| Properties | dipole, [polarisability](../properties.md#adc2-and-ee-quccsd-polarisabilities) (ground, excited) |
| Analytic gradients | RHF: exact, ri, cd<br>RKS: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

IP-ADC(2):

<!-- GENERATED:method:IP-ADC(2) -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 3, 4, 5 |
| Properties | none yet |
| Analytic gradients | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

EA-ADC(2):

<!-- GENERATED:method:EA-ADC(2) -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 3, 4, 5 |
| Properties | none yet |
| Analytic gradients | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

DEA-ADC(2):

<!-- GENERATED:method:DEA-ADC(2) -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry-adapted orbitals; method runs without symmetry (C1) |
<!-- END GENERATED -->

## Keywords used

`nroots` (number of roots), `adc_convergence` (root energy, Eh), `adc_convergence_r`
(Davidson residual), `adc_max_cycle`, `adc_tdm_t2` (EE: $t_2^{(2)}$ in the transition
density), `adc_spin` (RHF EE: `singlet` or `triplet`), `cvs` (core orbitals, numbered from 1 as in the orbital printout, e.g.
`cvs 1` or `cvs 1-2` for the O 1s spinor pair); `df`, `auxbasis`, `cd`,
`cd_threshold`, `fc`, `fc_no`, `hamiltonian`, `grad_root` (gradients: which root),
`polar`, `polar_freq`, `polar_damping`, `polar_states` (EE: ground- and
excited-state polarisabilities, see [Properties](../properties.md#adc2-and-ee-quccsd-polarisabilities)), and the
[run settings](../run_settings.md). See the [keyword list](../input/keywords.md).

## Example

```{literalinclude} ../examples/water_adc2.inp
:language: text
```

A double electron attachment to the water dication (the lowest root is neutral water's
ground state, the next three a triplet):

```{literalinclude} ../examples/water_dea_adc2.inp
:language: text
```

The output lists, per root, $\omega$ in Eh and eV, the singles weight (EE) or pole
strength (IP, EA), the oscillator strength (EE) and the dominant singles components
(orbitals numbered as in the orbital printout).

## Cost and practical advice

- EE: $O(o^2v^3)$ per folded sigma vector (RI / CD: the 3-centre factors, $\langle
  ia\|bc\rangle$ never formed); the doubles are built one batch of occupied orbitals at
  a time, sized from `maxcore`. IP: $O(o^3v^2)$, EA: $O(o\,v^4)$ with exact integrals
  (use `DF` or `CD`).
- Memory: the integral blocks and the MP1 amplitudes ($o^2v^2$), plus the dense singles
  block $\mathbf{M}_{SS}$ ($(o\,v)^2$, EE). At incore 3 the exact $\langle ov\|vv\rangle$
  block ($o\,v^3$) goes to disk and is read in batches of occupied rows; RI / Cholesky
  never form it, so incore 3 needs no disk for them. Incore 4 is the same as 5 (ADC(2)
  has no $vvvv$ block). Results do not depend on the level.
- DEA: $O(o\,v^4)$ per sigma vector with exact integrals ($\langle vv\|vv\rangle$ on disk at
  incore 4), $O(o\,v^3 N_\mathrm{aux})$ with RI / Cholesky; the principal space holds
  $v(v-1)/2$ spin-orbital pairs.
- Use `DF` or `CD` for anything but small molecules.
- With symmetry on (`symmetry auto` or `! SYM`) the symmetry kernels solve each
  irrep (spinors: each double-group key, $m_j$ or $\Omega$ and g/u) separately and
  report the lowest `nroots` states over all of them, the same states as a run without
  symmetry; the state table then has a `sym` column. The kernels keep only the
  symmetry-allowed blocks of the integrals and amplitudes (benzene D2h, cc-pVDZ, RI:
  about 1/7 of the memory of the dense kernel).
- For core spectra use `fc false` (a frozen orbital cannot be a CVS core orbital).

## Limitations

- Strict ADC(2) only (no ADC(2)-x or ADC(3)). RHF EE gives singlets or triplets, one
  spin per run. There are no CVS triplets.
- Incore 2 is not supported yet: the MP1 amplitudes and the $ovov$ block stay in memory,
  so the lowest level is 3. Gradients and polarisabilities keep everything in memory
  (incore 5).
- No CVS for EA or DEA. DEA-ADC(2) has no symmetry kernel (with `symmetry auto` it runs
  the dense kernel), no gradients and no properties beyond the pole strengths. Excited-state properties: oscillator strengths and dipole
  polarisabilities (`polar`, also on the symmetry kernels); for RHF
  EE also the dipole moments of the ground state and of root `grad_root` (`dipole`), in a run
  that then prints no oscillator strengths.
- Gradients (`task gradient` / `geomopt`, root `grad_root`), no CVS: EE for RHF
  singlets with exact integrals (Python implementation only, `backend py`); EE, IP and
  EA for spinor references (X2CAMF, DHF) with exact, RI or Cholesky integrals, both
  backends (IP / EA: averaged over the Kramers pair). See [Gradients](../gradients.md).
- Kohn–Sham orbitals (RKS): singlet and triplet EE-ADC(2) only, see
  [double hybrids](double_hybrids.md).
