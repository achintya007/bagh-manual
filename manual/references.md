# Reference wavefunctions and Hamiltonians

## RHF

Closed-shell restricted Hartree–Fock. Used by every method in the
[methods overview](methods/index.md) whose "References" column lists RHF.
The SCF is converged to `scf_conv` (default $10^{-10}$ $E_h$) within `scf_maxiter`
iterations; with `DF` it is density fitted with the `jkbasis` auxiliary basis.
An SCF that stalls just above a tight threshold is restarted once with a new DIIS space.

## RKS (double hybrids)

Closed-shell restricted Kohn–Sham, for [double-hybrid EE-ADC(2)](methods/double_hybrids.md)
only. Request it with a functional name on the `!` line (`! PBE-P86`) or with `! RKS` and
`%functional`. The integration grid is set by `grid_level` (default 5). The total energy of
the SCF is the Kohn–Sham part of the functional; the second-order part is added by the
method. With range separation (`! RS-PBE-P86`, `dh_mu`) the exact exchange has the operator
$[a+(1-a)\,\mathrm{erf}(\mu r)]/r$ and the functionals are short-range ones.

## UHF and ROHF (open shells)

Unrestricted and restricted open-shell Hartree–Fock for molecules with unpaired
electrons, non-relativistic (default) or with `%hamiltonian sfx2c1e`. Request them with
`! UHF` or `! ROHF` and give the multiplicity on the `*xyz` line:

```{literalinclude} examples/nh2_uhf_ccsd_t.inp
```

The converged determinant is converted to **GHF**: the α and β orbitals become spin
orbitals with one electron each, written as two-component spinors. The conversion is
exact, and the correlated methods then run their spinor equations.

- **UHF** works with everything that is available for X2CAMF: all methods, exact, RI and
  Cholesky integrals, analytic gradients, geometry optimisation, dipoles,
  polarisabilities, frozen natural spinors and symmetry.
- **ROHF** orbitals do not make the occupied–virtual Fock block $f_{ia}$ zero, so the
  equations need extra terms. These are included in MP2 (with the singles term
  $\sum_{ia}|f_{ia}|^2/(\varepsilon_i-\varepsilon_a)$), CCSD, CCSD(T), CCSDT and all
  EOM-CCSD and EOM-CCSDT sectors. The orbitals are made semicanonical. ADC(2), CC3,
  qUCCSD, gradients, dipoles, polarisabilities, frozen natural orbitals and symmetry
  in correlated calculations are not available with ROHF; use UHF.
- `fc true` freezes two spin orbitals per core orbital; `fc_no` counts spin orbitals.
- $\langle S^2\rangle$ of the determinant is printed. A UHF value well above $S(S+1)$
  means spin contamination, which carries over to the correlated energies.
- **All spin components appear in excited states.** The spin-orbital equations have no
  spin restriction, so EE roots include $\Delta M_S=\pm1$ states. For a radical the
  lowest EE root is therefore close to zero (exactly zero for the exact wavefunction):
  it is the other $M_S$ component of the ground state, not an excitation.
- Open-shell spectra are dense. The solver follows extra roots so that states are not
  skipped, but no iterative solver can guarantee it: for a new system, check the lowest
  states with a larger `nroots`.
- The complex spinor code is several times slower than a real spin-adapted one. For
  closed shells use RHF, which gives the same energies.

## DHF (four-component)

Closed-shell Dirac–Hartree–Fock with the Dirac–Coulomb Hamiltonian, including
the (SS|SS) integrals. Request it with `! DHF` (or `! SPINOR`, the BAGH 0.x
spelling) or `%reference dhf`.

- Correlated methods use the **positive-energy (electronic) spinors** only
  (no-pair approximation); all MO quantities are complex.
- Each spinor holds one electron, so a molecule with $N$ electrons has $N$
  occupied spinors. `fc true` freezes twice as many spinors as there are core
  orbitals (e.g. 2 for the O 1s shell); `fc_no` counts spinors.
- `light_speed` changes the speed of light (default 137.036 a.u.). A very large
  value gives the non-relativistic limit, which is useful for checking results.
- RI (`DF`) and Cholesky (`CD`) are available; see
  [Integral approximations](integrals.md).
- `gaunt true` adds the Gaunt interaction and `breit true` the full Breit
  interaction (Gaunt + gauge term) to the SCF, variationally and with exact
  integrals (also with `DF`). Correlated methods see them through the spinors and
  orbital energies; their fluctuation potential keeps the Coulomb integrals.
  Analytic gradients and relaxed dipoles are not available with them for DHF.

Reference: K. G. Dyall and K. Fægri, *Introduction to Relativistic Quantum
Chemistry* (Oxford, 2007), ch. 14.

## X2CAMF (two-component)

Two-component spinor Hartree–Fock with the X2CAMF Hamiltonian:
exact two-component theory with spin–orbit coupling from atomic mean fields
(computed with socutils, as in BAGH 0.x). Request it with `! X2CAMF`
(or `! SOC-X2CAMF ... spinor`, the BAGH 0.x spelling) or `%reference x2camf`.

- Orbitals are complex two-component spinors; there are no negative-energy
  states. Correlated methods use the ordinary Coulomb integrals over these
  spinors.
- `fc true` freezes twice as many spinors as there are core orbitals; `fc_no`
  counts spinors.
- The **X2C level** is a separate keyword, `x2c_type` (as in BAGH 0.x), default
  `x2camf`; the levels are listed below. `gaunt true` adds the Gaunt interaction
  and `breit true` the full Breit interaction (Gaunt + gauge term) to the atomic
  mean field (they have no effect for the purely one-electron levels `1e`, `sf1e`).
  Example:

  ```text
  ! X2CAMF MP2 cc-pvtz
  %x2c_type x2cmp
  %gaunt true
  ```
- **j-adapted basis sets.** In heavy elements the p1/2 and p3/2 (d3/2 and d5/2, ...)
  radial functions differ, and contractions common to both are poor. Sets contracted
  separately for each j (CFOUR GENBAS sets named `...-SO`) can be used with this reference,
  for energies and gradients:

  ```text
  ! X2CAMF CCSD(T) PVTZ-SO
  %basis_file GENBAS
  %element_basis H cc-pvtz
  ```

  Uncontracted sets (`unc-...`) need no such treatment.
- The atomic mean field, a two-electron contribution, enters the SCF **total energy**
  as a one-electron term, without the factor ½ of the two-electron energy. With
  `gaunt` or `breit` the total energy therefore shifts by about twice the value of
  DHF. Spinor energies and energy differences are not affected (they agree with
  DHF): the excess is a constant of each atom. Do not halve the Gaunt/Breit part of an
  energy difference; use DHF when absolute Gaunt/Breit energies matter.
- Exact, RI (`DF`) and Cholesky (`CD`) integrals are available. RI and Cholesky
  use the same real 3-centre factors as RHF, applied to the α and β parts of each
  spinor.

References: L. Cheng and J. Gauss, *J. Chem. Phys.* **135**, 084114 (2011);
J. Liu and L. Cheng, *J. Chem. Phys.* **148**, 144108 (2018);
K. Zhang and L. Cheng, *J. Phys. Chem. A* **126**, 4537 (2022).

### Open shells

With a multiplicity other than 1 the determinant is Kramers unrestricted, the spinor
counterpart of UHF. A spinor SCF knows only the number of electrons; the multiplicity
enters through the initial guess, which has multiplicity − 1 electrons with parallel spins.

- Spin is not a good quantum number, so ⟨S²⟩ is printed, and the output has a **warning** if
  it is far from the value of the multiplicity: the SCF then went to another state.
- **Atoms.** The electrons per $m_j$ and parity are fixed, with or without `symmetry`. The
  low determinants of the open shells, in the orbitals of a spherically averaged SCF, are
  relaxed, and the lowest is taken; the output lists them. It is one determinant, not
  an average over the $J$ levels of the term, and in general not an eigenfunction of $J^2$.
- **Linear molecules.** Without `symmetry` the determinant of a Π radical usually breaks the
  axial symmetry (in cc-pVDZ this lowers NO by 0.5 and HCl⁺ by 4 mEh); with `symmetry auto`
  $m_j$ is kept. Use the same setting for energies that are compared.
- As with UHF there can be several solutions, and the lowest one is not guaranteed. Check
  ⟨S²⟩ and compare energies at different geometries. The state cannot be chosen in the
  input yet.
- The methods for closed shells only (such as FSCC and STEOM) stop with a message.

The triplet ground state of the oxygen atom:

```{literalinclude} examples/oxygen_atom_x2camf_triplet.inp
```

### X2C levels (`x2c_type`)

<!-- GENERATED:x2c-levels -->
| x2c_type | Meaning |
|---|---|
| `x2camf` (default) | X2C with atomic mean-field (AMF) spin-orbit integrals (default, as BAGH 0.x) |
| `x2camf_sd` | variant of x2camf (socutils `x2camf_sd`) |
| `x2camf_axr` | variant of x2camf (socutils `x2camf_axr`) |
| `x2camf_au` | variant of x2camf (socutils `x2camf_au`) |
| `x2cmp` | X2C with an atomic model potential (scalar and spin-orbit two-electron picture-change corrections) |
| `sfmp` | spin-free version of x2cmp |
| `x2cmp_x1e` | variant of x2cmp (socutils `x2cmp_x1e`) |
| `dirac_amf` | atomic mean field from four-component atomic Dirac-HF (socutils `dirac_amf`) |
| `cq_amf` | atomic mean-field variant (socutils `cq_amf`) |
| `1e_amf` | atomic mean-field variant (socutils `1e_amf`) |
| `atm_fock` | atomic Fock-matrix variant (socutils `atm_fock`) |
| `atm_x2e` | atomic two-electron X2C variant (socutils `atm_x2e`) |
| `1e` | one-electron X2C including spin-orbit coupling (X2C1e) |
| `sf1e` | spin-free one-electron X2C (same physics as RHF with sfx2c1e, in spinors) |
<!-- END GENERATED -->

The levels are those of socutils' `X2CMP`; see socutils for their exact
definitions. (`amfx2c_a1e` exists in socutils but currently fails there and is
not offered.)

## Hamiltonians

| `hamiltonian` | Meaning | How to request |
|---|---|---|
| `nonrel` | non-relativistic (default for RHF, UHF and ROHF) | — |
| `sfx2c1e` | spin-free exact two-component Hamiltonian in its one-electron variant (SFX2C1e): scalar-relativistic effects (RHF, UHF, ROHF, RKS) | `%hamiltonian sfx2c1e`, `! SFX2C1E`, or `x2c true` (BAGH 0.x keyword) |
| `dirac-coulomb` | four-component Dirac–Coulomb (DHF; the only choice for DHF, used automatically) | `! DHF` |
| X2C levels | two-component X2C Hamiltonians for the X2CAMF reference (table above) | `! X2CAMF` and `%x2c_type ...` |

SFX2C1e replaces only the one-electron part of the Hamiltonian; the two-electron
integrals are not changed. It therefore works with **every method that uses an
RHF reference**, with exact, RI and Cholesky integrals, and with frozen core.
Scalar-relativistic effects matter for heavier elements; use basis sets
contracted for relativistic calculations (e.g. `cc-pvdz-dk`) or uncontracted
basis sets for quantitative work.

References: K. G. Dyall, *J. Chem. Phys.* **106**, 9618 (1997);
W. Kutzelnigg and W. Liu, *J. Chem. Phys.* **123**, 241102 (2005);
L. Cheng and J. Gauss, *J. Chem. Phys.* **135**, 084114 (2011).

## Nuclear charge distribution (`nucmod`)

By default the nuclei are point charges. `%nucmod gaussian` (or `G`) replaces them in the
SCF by Gaussian charge distributions with the radii of L. Visscher and K. G. Dyall,
*At. Data Nucl. Data Tables* **67**, 207 (1997), the model DIRAC uses:

```text
! X2CAMF CCSD(T) dyall-v2z
%nucmod gaussian
```

- It works with every reference, Hamiltonian and method, including analytic gradients
  and geometry optimisation. For X2CAMF the atomic mean-field calculations use the same
  nuclei.
- Use it for heavy elements (from about Xe on) with a relativistic Hamiltonian, and
  together with `qed`. For light elements it makes no practical difference.
- Total energies with point and Gaussian nuclei must not be mixed: the difference is
  0.009 Eh already for HBr. Use one model for all calculations of a comparison.
- The basis set must have the exponents to describe the change near the nucleus; sets
  made for relativistic calculations (e.g. dyall) are optimised for Gaussian nuclei.
- The repulsion between the nuclei remains that of point charges.

## Effective QED potentials (`qed`)

The leading quantum-electrodynamic (radiative) effects, vacuum polarisation and
electron self-energy, can be added to the one-electron Hamiltonian as effective
potentials, with the formulas of the DIRAC program (Sunaga, Salman and Saue).
They work with every method that uses a DHF, X2CAMF or SFX2C1e reference:

```text
! X2CAMF CCSD(T) dyall-v2z QED
```

| `qed` | Vacuum polarisation | Self-energy |
|---|---|---|
| `uehling` | Uehling | — |
| `fg` | — | Flambaum–Ginges (high-frequency, low-frequency and magnetic terms) |
| `pz` | — | Pyykkö–Zhao (Gaussian fitted for $Z$ = 29–83) |
| `uehling+fg` (`! QED`) | Uehling | Flambaum–Ginges |
| `uehling+pz` | Uehling | Pyykkö–Zhao |

- The potentials are **variational**: the orbitals relax in their presence and the
  correlated method uses the resulting orbitals and energies. The output lists the
  expectation value of each term, which is already included in the energy.
- DHF uses the four-component operators. X2CAMF and SFX2C1e add them to the
  four-component one-electron Hamiltonian before the X2C decoupling, so the picture
  change is included; SFX2C1e and the spin-free X2C levels keep the spin-free part.
- Nuclei lighter than `qed_min_charge` (default 19, as DIRAC) carry no potential.
- The Uehling and Flambaum–Ginges potentials are always those of a Gaussian nuclear
  charge distribution. **Recommendation:** use `nucmod gaussian` with `qed`, so that
  the SCF describes the same nucleus (as DIRAC does). With point nuclei the QED shifts
  of s orbitals change by less than 0.2 % up to Xe and about 1 % around Hg, but the
  nuclear-size effect itself is missing: 6 % of the QED shift of the valence s orbital
  in Xe, 27 % in Hg and 44 % in Rn.
- Use basis sets that are flexible near the nucleus (uncontracted or relativistically
  contracted). The potentials are designed for valence properties; for core
  properties (e.g. core ionisation) they are estimates only.
- Analytic gradients are not available with `qed`.
- **With or without Gaunt/Breit.** For the best total result use QED together with the
  Breit interaction (`breit true`, or `gaunt true` to compare with DIRAC's
  Dirac–Coulomb–Gaunt), with a DHF or X2CAMF reference: Breit is of similar size or
  larger, so QED alone leaves out a comparable correction. The two are independent
  terms of the Hamiltonian and nothing is counted twice. For the QED *contribution*
  to a property, take the difference of two runs that differ only in `qed`.

  ```text
  ! DHF CCSD dyall-v2z QED
  %breit true
  ```

References: E. A. Uehling, *Phys. Rev.* **48**, 55 (1935);
P. Pyykkö and L.-B. Zhao, *J. Phys. B* **36**, 1469 (2003);
V. V. Flambaum and J. S. M. Ginges, *Phys. Rev. A* **72**, 052115 (2005);
A. Sunaga, M. Salman and T. Saue, *J. Chem. Phys.* **157**, 164101 (2022).

Spin–orbit Hamiltonians (X2CAMF) and spinor references will be added as those
methods are ported.
