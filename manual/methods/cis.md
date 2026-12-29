# CIS

## What it computes

Configuration interaction singles: excitation energies, oscillator strengths, dipole
moments and analytic nuclear gradients of excited states. It is the same as Tamm–Dancoff
time-dependent Hartree–Fock. CIS is cheap, but it has no electron correlation: excitation
energies are typically too high by 0.5–2 eV. Use it for starting geometries and for a first
look at the states, then a correlated method such as [EE-ADC(2)](adc2.md) or
[EE-EOM-CCSD](eom_ccsd.md).

- RHF: singlets, or triplets with `adc_spin triplet`.
- X2CAMF, DHF and UHF: all states together, spin–orbit coupling included for X2CAMF and DHF.

## Theory and references

The state is $\sum_{ia} b_{ia}\,a_a^\dagger a_i\,|\mathrm{HF}\rangle$ with
$|\mathbf b| = 1$, an eigenvector of

$$
(\mathbf A \mathbf b)_{ia} = (\varepsilon_a - \varepsilon_i)\, b_{ia}
  + \sum_{jb} \langle aj || ib \rangle\, b_{jb},
$$

for RHF with $c\,(ia|jb) - (ij|ab)$ in place of the antisymmetrised integral, $c = 2$ for
singlets and 0 for triplets. The two-electron part is computed directly from the atomic
orbital integrals: one Coulomb and exchange build of a transition density per vector, with
the integrals of the SCF. No integrals are transformed for CIS.

The gradient is that of the total energy $E_{\mathrm{HF}} + \omega$ of root `grad_root`. CIS
is variational in $\mathbf b$, so only the orbitals respond: one set of Z-vector equations.

- J. B. Foresman, M. Head-Gordon, J. A. Pople and M. J. Frisch, *J. Phys. Chem.* **96**, 135
  (1992).

## Supported cases

<!-- GENERATED:method:CIS -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF, UHF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e<br>UHF: nonrel, sfx2c1e |
| Integrals | RHF: exact, ri<br>DHF: exact, ri<br>X2CAMF: exact, ri<br>UHF: exact, ri |
| Incore levels | 3, 4, 5 |
| Properties | dipole |
| Analytic gradients | RHF: exact, ri<br>DHF: exact, ri<br>X2CAMF: exact, ri<br>UHF: exact, ri |
| Symmetry | symmetry kernel<br>RHF: exact, ri<br>DHF: exact, ri<br>X2CAMF: exact, ri<br>UHF: exact, ri<br>(others: symmetry-adapted orbitals, C1) |
<!-- END GENERATED -->

`DF` uses the density fitting of the SCF (`jkbasis`) for CIS as well; there is no correlation
auxiliary basis. With DHF and `gaunt` or `breit` the CIS energies contain that interaction
as the SCF does; gradients are not available then.

## Memory

CIS stores no transformed integrals. The [incore level](../run_settings.md) is chosen from
`maxcore`, or set with `incore`; all levels give the same energies and gradients:

- `incore 5`: the Davidson space and the two-electron integrals of the SCF in memory, the
  latter if they fitted there in the SCF;
- `incore 4`: the Davidson space on disk; no two-electron integrals of the SCF in memory.
  Exact integrals are computed again in every step, the `DF` factors are read from disk;
- `incore 3`: also the three-index arrays of the `DF` gradient on disk, which are its largest,
  and Coulomb and exchange matrices of fewer vectors at a time.

Water, cc-pVTZ, gradient: with `DF` the largest memory is 37 MB at level 5 and 13 MB at level 3
in the same time; with exact integrals 14 MB at level 5 and 3 MB at level 4, in twice the time.

## Keywords used

`nroots`, `adc_spin` (RHF), `adc_convergence`, `adc_convergence_r`, `adc_max_cycle`,
`grad_root` and `dipole`; see [Keywords](../input/keywords.md). Dipole moments and gradients
need accurate vectors, so their runs converge the residual to $10^{-8}$ or better.

The core is frozen by default, as in every method; `fc false` gives the full CIS of programs
that excite all electrons (for water the difference is about $10^{-5}\ E_h$).

## Example

```{literalinclude} ../examples/water_cis_grad.inp
:language: text
```

## Cost and practical advice

One Coulomb and exchange build per vector and iteration, so a state costs about as much as
one SCF, and its gradient about twice an SCF gradient plus the Z-vector equations. `DF` is
much faster for larger molecules. With `symmetry auto` the states get symmetry labels and a
geometry optimisation follows the state by its symmetry
([Gradients](../gradients.md#symmetry)).

## Limitations

- No Cholesky integrals (`CD`), core–valence separation (`cvs`), polarisabilities, frozen
  natural orbitals or ROHF reference.
- States with mostly double excitation are missing, and charge-transfer and Rydberg states are
  usually too high.
