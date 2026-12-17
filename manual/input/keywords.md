# Keywords

Every keyword can be given as a one-line `%keyword value` or inside any
`%block ... end` (see [Input format](format.md)). Names are case-insensitive.

<!-- GENERATED:keywords -->

## Calculation

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `method` | str | `HF` | Method, given on the `!` line (e.g. `MP2`). |
| `task` | `energy`, `gradient`, `geomopt` | `energy` | What to compute: `energy`; `gradient` (analytic nuclear gradient, also `! GRAD`); `geomopt` (geometry optimisation with analytic gradients, also `! GEOMOPT` or `! OPT`). See Gradients and geometry optimisation. |
| `dipole` | `none`, `unrelaxed`, `relaxed`, `both` | `none` | Dipole moment (HF, MP2, CCSD, CCSD(T); qUCCSD and EE-qUCCSD unrelaxed only, with the dipoles of the excited states and oscillator strengths; EE-EOM-CCSD unrelaxed: transition moments and oscillator strengths): `unrelaxed` (expectation value of the method's density, no orbital response), `relaxed` (with the orbital response: the energy derivative, as finite field), `both`, or `none`. Works with every task. See Properties. |
| `basis` | str | `sto-3g` | Orbital basis set, given on the `!` line. |
| `df` | bool | `False` | Density fitting with an auxiliary basis (RI): DF-SCF (with `jkbasis`) and RI for the correlated method (with `auxbasis`). Also `! DF` or `! RI`. |
| `auxbasis` | str |  | Auxiliary basis for density fitting. Empty: chosen automatically for the orbital basis. |
| `jkbasis` | str |  | Auxiliary basis for DF-SCF. Empty: chosen automatically. Also on the `!` line (`...jkfit`). |
| `cd` | bool | `False` | Cholesky decomposition of the two-electron integrals for the correlated method (no auxiliary basis; SCF follows `df`). Also `! CD`. |
| `cd_threshold` | float | `1e-05` | Cholesky decomposition threshold: largest remaining diagonal (Eh). |
| `fc` | bool | `True` | Freeze core orbitals (standard chemical core; twice as many spinors for DHF). On by default (BAGH 0.x: off); `fc false` or `! NOFC` for all-electron. |
| `fc_no` | int | `-1` | Number of frozen core orbitals (spinors for DHF); overrides `fc`. -1: not set. |
| `reference` | `rhf`, `dhf`, `x2camf` | `rhf` | Reference wavefunction: `rhf`, `dhf` (four-component Dirac-Hartree-Fock; also `! DHF`, or `! SPINOR` as in BAGH 0.x) or `x2camf` (two-component spinor HF with the X2CAMF Hamiltonian; also `! X2CAMF`, or `! SOC-X2CAMF` as in BAGH 0.x). |
| `hamiltonian` | `auto`, `nonrel`, `sfx2c1e`, `dirac-coulomb`, `x2camf`, `x2camf_sd`, `x2camf_axr`, `x2camf_au`, `x2cmp`, `sfmp`, `x2cmp_x1e`, `dirac_amf`, `cq_amf`, `1e_amf`, `atm_fock`, `atm_x2e`, `1e`, `sf1e` | `auto` | Hamiltonian. RHF: `nonrel` or `sfx2c1e` (spin-free exact two-component, one-electron; also `! SFX2C1E` or `x2c true`). DHF: `dirac-coulomb`. X2CAMF reference: set the X2C level with `x2c_type` instead. `auto`: the default for the reference. |
| `x2c_type` | `x2camf`, `x2camf_sd`, `x2camf_axr`, `x2camf_au`, `x2cmp`, `sfmp`, `x2cmp_x1e`, `dirac_amf`, `cq_amf`, `1e_amf`, `atm_fock`, `atm_x2e`, `1e`, `sf1e` | `x2camf` | X2C level for the X2CAMF (two-component) reference; see the X2C levels table. |
| `gaunt` | bool | `False` | X2CAMF reference: include the Gaunt interaction in the atomic mean field. |
| `breit` | bool | `False` | X2CAMF reference: include the full Breit interaction (Gaunt + gauge term) in the atomic mean field. |
| `light_speed` | float | `0.0` | Speed of light (a.u.) for DHF and X2CAMF. 0: the standard value (137.036). |

## Molecule

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `units` | `angstrom`, `bohr` | `angstrom` | Units of the coordinates. Also `! Bohr`. |
| `charge` | int | `0` | Molecular charge, from the `*xyz` line. |
| `multiplicity` | int | `1` | Spin multiplicity, from the `*xyz` line. |
| `geometry` | str |  | Atoms and coordinates, from the `*xyz` block. |

## Symmetry

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `symmetry` | `none`, `auto`, `c1`, `ci`, `cs`, `c2`, `c2v`, `c2h`, `d2`, `d2h` | `none` | Abelian point-group symmetry of the orbitals. `auto`: the largest group usable for the reference (RHF: D2h or a subgroup; spinors: C2h*, C2*, Cs* or Ci*, and m_j with parity for atoms and linear molecules). A group name selects a subgroup of the one found. `none`: no symmetry. With symmetry the molecule is placed in the symmetry frame (printed). Also `! SYM` (auto) and `! NOSYM`. |
| `symmetry_tol` | float | `1e-06` | Largest symmetry error accepted in the SCF orbitals (deviation of a symmetry label, Fock matrix element between symmetry blocks); larger stops the run. |
| `occupation` | str |  | RHF with symmetry: doubly occupied orbitals per irrep, e.g. `A1 3 B1 1 B2 1` (irreps not given are filled by the aufbau principle). Empty: aufbau. |

## SCF

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `scf_conv` | float | `1e-10` | SCF energy convergence threshold (Eh). |
| `scf_maxiter` | int | `100` | Maximum number of SCF iterations. |

## Coupled cluster

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `cc_convergence` | float | `1e-10` | Coupled cluster: convergence of the correlation energy (Eh) between iterations. |
| `cc_convergence_r` | float | `1e-08` | Coupled cluster: convergence of the root-mean-square amplitude change. |
| `cc_max_cycle` | int | `100` | Coupled cluster: maximum number of iterations. |
| `diis` | bool | `True` | Coupled cluster: DIIS extrapolation of the amplitudes. |
| `diis_space` | int | `8` | Coupled cluster: number of DIIS vectors kept. |

## Excited states (ADC)

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `nroots` | int | `5` | Excited states: number of roots (with symmetry kernels: the lowest nroots over all irreducible representations). |
| `adc_convergence` | float | `1e-08` | ADC: convergence of each root energy (Eh) in the folded solver. |
| `adc_convergence_r` | float | `1e-05` | ADC: convergence of the residual norm in the Davidson solver. |
| `adc_max_cycle` | int | `100` | ADC: maximum number of iterations (each solver). |
| `adc_tdm_t2` | bool | `False` | EE-ADC(2) oscillator strengths: include the second-order doubles t2(2) in the transition density (as pyscf and adcc). One o^2 v^4 particle-particle ladder (a CCSD iteration; exact integrals need <ab|cd>), so off by default: f then changes by about 1-3 %. |
| `adc_spin` | `singlet`, `triplet` | `singlet` | EE-ADC(2) with an RHF reference: the spin of the excited states, `singlet` or `triplet` (spin-adapted; triplet oscillator strengths are zero). Spinor references (DHF, X2CAMF) give all states together and ignore it. |
| `cvs` | str |  | Core-valence separation: the core orbitals, numbered from 1 in energy order as in the orbital printout (spinors for DHF / X2CAMF), e.g. `1`, `1-2` or `1,3`; they must not be frozen (`fc false` or a smaller `fc_no`). Empty: no CVS. EE-ADC(2) and IP-ADC(2) only. |
| `grad_root` | int | `1` | ADC(2) gradients (EE, IP, EA; task gradient / geomopt): the root whose gradient is computed, numbered from 1 in energy order (at most nroots). IP / EA with spinor references: averaged over its Kramers pair. |
| `spin_orbital` | bool | `False` | qUCCSD / EE-qUCCSD with an RHF reference: run the spin-orbital equations (BAGH 0.x `spinorbital`, set by `spinorbital` on the `!` line) instead of the closed-shell ones; EE-qUCCSD then gives singlets and triplets together. |
| `ucc_spin` | `singlet`, `triplet` | `singlet` | EE-qUCCSD with an RHF reference (closed-shell equations): the spin of the excited states, `singlet` or `triplet`. Spinor references and `spinorbital` give all states together and ignore it. |
| `ucc_convergence` | float | `1e-07` | EE-qUCCSD: convergence of each root energy (Eh) in the Davidson solver. |
| `ucc_convergence_r` | float | `1e-05` | EE-qUCCSD: convergence of the residual norm in the Davidson solver. |
| `ucc_max_cycle` | int | `100` | EE-qUCCSD: maximum number of Davidson iterations. |
| `eom_spin` | `singlet`, `triplet` | `singlet` | EE-EOM-CCSD with an RHF reference (closed-shell equations): the spin of the excited states, `singlet` or `triplet`. Spinor references give all states together and ignore it. |
| `eom_convergence` | float | `1e-08` | EOM-CCSD: convergence of each root energy (Eh) between Davidson iterations. |
| `eomconv_r` | float | `1e-05` | EOM-CCSD: convergence of the residual norm of each root in the (non-Hermitian) Davidson solver. |
| `eom_max_cycle` | int | `100` | EOM-CCSD: maximum number of Davidson iterations. |
| `eom_transition` | `approximate`, `exact`, `none` | `approximate` | EE-EOM-CCSD transition moments and oscillator strengths: `approximate` (default, no cost beyond the excitation energies: Lambda = T-dagger and the left eigenvectors from the pseudo-inverse of the right ones, EOM-CCSD-lin of Dutta, Neese, Izsak, JCP 146, 214111 (2017)), `exact` (the CCSD Lambda equations and the left eigenvectors; `dipole unrelaxed` also selects it) or `none`. |

## Response properties

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `polar` | `none`, `ground`, `excited`, `all` | `none` | Linear response: dipole polarisability alpha(w) of the `ground` state, of the `excited` states (polar_states), `all`, or `none`. Methods: EE-ADC(2) and EE-qUCCSD (ground and excited states), CCSD (LR-CCSD, ground state). Formerly adc_polar (still accepted). See Properties. |
| `polar_freq` | str | `0` | Polarisability (polar): frequencies w (Eh), comma-separated, e.g. `0, 0.0656`. |
| `polar_damping` | float | `0.0` | Polarisability (polar): damping gamma (Eh) of the complex frequency w + i gamma (complex polarisability, absorption from its imaginary part); 0: real alpha. |
| `polar_convergence` | float | `1e-07` | Polarisability (polar): residual norm of the linear equations (relative to the right-hand side; ADC(2) and LR-CCSD: in the C++ solver); the error of alpha is about this times |alpha|. |
| `polar_degenerate` | float | `1e-06` | Excited-state polarisability (polar): roots closer than this (Eh) form one degenerate manifold, averaged over and left out of the sum over states. A larger value, e.g. 1e-3, takes the spin-orbit components of a multiplet as one manifold (multiplet-averaged alpha). |
| `polar_states` | str |  | Excited-state polarisability (polar): the roots, numbered from 1 as in the state table, e.g. `1`, `1-3` or `1,4`; empty: all nroots. |

## Geometry optimisation

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `geom_maxiter` | int | `50` | Geometry optimisation: maximum number of cycles. |
| `geom_trust` | float | `0.3` | Geometry optimisation: initial trust radius (largest step, bohr). |
| `geom_coords` | `internal`, `cartesian` | `internal` | Geometry optimisation: coordinates of the steps. `internal`: redundant internal coordinates (bonds, bends, linear bends, torsions); `cartesian`: Cartesian coordinates. |
| `geom_conv` | `loose`, `normal`, `tight` | `normal` | Geometry optimisation: convergence criteria on the largest and root-mean-square gradient and step (see Gradients and geometry optimisation). |

## Resources (memory, disk, threads)

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `maxcore` | float | `4000` | Memory limit in MB per process. Never exceeded. |
| `incore` | int | `-1` | Incore level (2-5, see Run settings). -1: chosen automatically from `maxcore`. |
| `nthreads` | int | `0` | Number of threads. 0: all cores of the machine. |
| `scratch` | str |  | Scratch directory. Empty: `$BAGH_SCRATCH`, else `./bagh_scratch`. |
| `keep_scratch` | bool | `False` | Keep scratch files after a successful run. |

## Output

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `printlevel` | int | `2` | Amount of output, 0 (errors only) to 5 (debug dumps). |
| `backend` | `cpp`, `py`, `both` | `cpp` | Implementation to run: `cpp`, `py` (Python reference, development only) or `both` (run both and compare). |
| `job_name` | str | `bagh` | Job name; set from the input file name. |
| `molden` | bool | `True` | Write `<job>.molden` (geometry, basis, SCF orbitals, energies, occupations) for Chemcraft, Avogadro, Jmol, ... RHF only: Molden files cannot hold four-component spinors (use `cube` for DHF). |
| `cube` | str |  | Orbitals to write as cube files: comma-separated numbers as in the orbital table and/or `homo`, `lumo`, `homo-N`, `lumo+N`. RHF: the orbital; DHF: the spinor density |psi|^2 (and see `cube_re_im`). Empty: none. |
| `cube_points` | int | `80` | Grid points per direction in cube files. |
| `cube_re_im` | bool | `False` | DHF: also write real and imaginary parts of the large-component alpha and beta parts of each `cube` spinor, phase fixed so the largest coefficient is real and positive. |
<!-- END GENERATED -->
