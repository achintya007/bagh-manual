# Keywords

Every keyword can be given as a one-line `%keyword value` or inside any
`%block ... end` (see [Input format](format.md)). Names are case-insensitive.

<!-- GENERATED:keywords -->

## Calculation

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `method` | str | `HF` | Method, given on the `!` line (e.g. `MP2`). |
| `task` | `energy`, `gradient`, `geomopt`, `frequencies`, `opt_freq`, `finite_field` | `energy` | What to compute: `energy`; `gradient` (analytic nuclear gradient, also `! GRAD`); `geomopt` (geometry optimisation with analytic gradients, also `! GEOMOPT` or `! OPT`); `frequencies` (harmonic frequencies and IR intensities from analytic gradients, also `! FREQ`); `opt_freq` (geometry optimisation, then frequencies, also `! OPT FREQ`); `finite_field` (dipole moment and / or polarisability as derivatives of the energy in electric fields with orbital relaxation, every method; also `! FF`, see ff_property). See Gradients and geometry optimisation, and Properties. |
| `dipole` | `none`, `unrelaxed`, `relaxed`, `both` | `none` | Dipole moment (HF, MP2, CCSD, CCSD(T); qUCCSD and EE-qUCCSD unrelaxed only, with the dipoles of the excited states and oscillator strengths; EE-EOM-CCSD unrelaxed: transition moments and oscillator strengths; ADC(2): the state grad_root, EE with RHF or RKS also the ground state): `unrelaxed` (expectation value of the method's density, no orbital response), `relaxed` (with the orbital response: the energy derivative, as finite field), `both`, or `none`. Works with every task. See Properties. |
| `basis` | str | `sto-3g` | Orbital basis set, given on the `!` line. |
| `basis_file` | str |  | Basis set library in CFOUR's GENBAS format. Basis names are looked up there first, then in pyscf. Sets named `...-SO` hold separate contractions for j = l - 1/2 and j = l + 1/2 (j-adapted spinors); they need the X2CAMF reference. |
| `element_basis` | str |  | Orbital basis of single elements in place of the one on the `!` line, e.g. `H cc-pvtz, Br PVTZ-SO`. |
| `basis_input` | str |  | Basis sets in ORCA's style. Written as a `%basis ... end` block and as `NewGTO ... end` after an atom, which fill this keyword; see Input format. |
| `df` | bool | `False` | Density fitting with an auxiliary basis (RI): DF-SCF (with `jkbasis`) and RI for the correlated method (with `auxbasis`). Also `! DF` or `! RI`. |
| `auxbasis` | str |  | Auxiliary basis for density fitting. Empty: chosen automatically for the orbital basis. `AutoAux`: generated from the orbital basis. `AutoAux` on the `!` line sets this and `jkbasis`. |
| `jkbasis` | str |  | Auxiliary basis for DF-SCF. Empty: chosen automatically. `AutoAux`: generated from the orbital basis. Also on the `!` line (`...jkfit`). |
| `cd` | bool | `False` | Cholesky decomposition of the two-electron integrals for the correlated method (no auxiliary basis; SCF follows `df`). Also `! CD`. |
| `cd_threshold` | float | `1e-05` | Cholesky decomposition threshold: largest remaining diagonal (Eh). |
| `fc` | bool | `True` | Freeze core orbitals (standard chemical core; twice as many spinors for DHF). On by default (BAGH 0.x: off); `fc false` or `! NOFC` for all-electron. |
| `fc_no` | int | `-1` | Number of frozen core orbitals (spinors for DHF); overrides `fc`. -1: not set. |
| `reference` | `rhf`, `uhf`, `rohf`, `rks`, `dhf`, `x2camf`, `x2camf-ks` | `rhf` | Reference wavefunction: `rhf` (closed shells), `uhf` or `rohf` (open shells, also `! UHF`, `! ROHF`; the determinant is converted to GHF and the spinor code runs on it), `rks` (closed-shell Kohn-Sham for double hybrids, keyword `functional`; also `! RKS`), `dhf` (four-component Dirac-Hartree-Fock; also `! DHF`, or `! SPINOR` as in BAGH 0.x) or `x2camf` (two-component spinor HF with the X2CAMF Hamiltonian; also `! X2CAMF`, or `! SOC-X2CAMF` as in BAGH 0.x) or `x2camf-ks` (two-component Kohn-Sham spinors for double hybrids, closed and open shells; also `! X2CAMF` with the name of a functional). |
| `hamiltonian` | `auto`, `nonrel`, `sfx2c1e`, `dirac-coulomb`, `x2camf`, `x2camf_sd`, `x2camf_axr`, `x2camf_au`, `x2cmp`, `sfmp`, `x2cmp_x1e`, `dirac_amf`, `cq_amf`, `1e_amf`, `atm_fock`, `atm_x2e`, `1e`, `sf1e` | `auto` | Hamiltonian. RHF, UHF, ROHF, RKS: `nonrel` or `sfx2c1e` (spin-free exact two-component, one-electron; also `! SFX2C1E` or `x2c true`). DHF: `dirac-coulomb`. X2CAMF reference: set the X2C level with `x2c_type` instead. `auto`: the default for the reference. |
| `x2c_type` | `x2camf`, `x2camf_sd`, `x2camf_axr`, `x2camf_au`, `x2cmp`, `sfmp`, `x2cmp_x1e`, `dirac_amf`, `cq_amf`, `1e_amf`, `atm_fock`, `atm_x2e`, `1e`, `sf1e` | `x2camf` | X2C level for the X2CAMF (two-component) reference; see the X2C levels table. |
| `gaunt` | bool | `False` | Include the Gaunt interaction: in the atomic mean field (X2CAMF reference) or in the SCF mean field (DHF; correlated methods keep Coulomb integrals). |
| `breit` | bool | `False` | Include the full Breit interaction (Gaunt + gauge term), as `gaunt`: X2CAMF or DHF reference. |
| `light_speed` | float | `0.0` | Speed of light (a.u.) for DHF and X2CAMF. 0: the standard value (137.036). |
| `nucmod` | `point`, `gaussian` | `point` | Nuclear charge distribution in the SCF (every reference): `point` or `gaussian` (also `G`; radii of Visscher and Dyall, as DIRAC). Relevant for heavy elements with a relativistic Hamiltonian, and recommended with `qed`. |
| `qed` | `none`, `uehling`, `fg`, `pz`, `uehling+fg`, `uehling+pz` | `none` | Effective QED potentials in the one-electron Hamiltonian of the SCF (as DIRAC's \*EFFQED operators): `uehling` (vacuum polarisation), `fg` (Flambaum-Ginges self-energy), `pz` (Pyykko-Zhao self-energy, Z = 29-83), `uehling+fg` (also `! QED`) or `uehling+pz`. Needs a relativistic Hamiltonian (DHF, X2CAMF, SFX2C1e); no analytic gradients. See Reference wavefunctions and Hamiltonians. |
| `qed_min_charge` | int | `19` | Nuclei with a smaller nuclear charge carry no QED potential (`qed`); 19 as DIRAC, 1: all atoms. |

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

## Kohn–Sham reference and double hybrids

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `functional` | str |  | RKS reference: the double-hybrid functional, `pbe-p86`, `pbe-p86-smooth`, `dsd-pbep86`, `pbe0-2`, `pbe-qidh`, `b2plyp`, `b2gpplyp`, `rs-pbe-p86`, `rs-pbe-p86-scs`, `rs-pbe-p86-sos` or `custom` (then `xc`, `dh_os`, `dh_ss`); also as a word on the `!` line (`! PBE-P86`, which selects RKS). Empty: `pbe-p86`. |
| `xc` | str |  | `functional custom`: the Kohn-Sham part as `exchange,correlation` in libxc's names, e.g. `0.53*HF+0.47*B88,0.73*LYP` (the coefficient of `HF` is the exact exchange). |
| `dh_os` | float | `-1.0` | Double hybrids: factor of the opposite-spin second-order terms. -1: the functional's. |
| `dh_ss` | float | `-1.0` | Double hybrids: factor of the same-spin second-order terms (0: scaled opposite spin, SOS). -1: the functional's. |
| `dh_mu` | float | `-1.0` | Range-separated double hybrids: the parameter mu (1/bohr) of the operator [a + (1 - a) erf(mu r)] / r of the exact exchange and the second-order terms, a the coefficient of `HF`; the functionals of `xc` are then their short-range parts. -1: the functional's; `functional custom`: 0 (global). |
| `dh_laplace` | bool | `False` | Double hybrids without same-spin terms (`dh_ss` 0, SOS): excitation energies, oscillator strengths, dipole moments, gradients and polarisabilities in O(N^4) steps, with the Laplace transform of the denominators. Needs `df` or `cd`. |
| `laplace_tol` | float | `1e-05` | Largest relative error of the energy denominators with `dh_laplace` and in the SOS-ADC(2) methods (1e-7 to 0.01); sets the number of quadrature points. |
| `grid_level` | int | `5` | RKS reference: size of the integration grid of the SCF, 0 (coarse) to 9 (fine). |
| `kernel_grid_level` | int | `3` | RKS reference: size of the grid of the exchange-correlation kernel in the excitation energies (and of its derivative in the relaxed densities), 0 to 9. |

## CASSCF

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `ncas` | int | `0` | CASSCF: number of active orbitals (spinors: Kramers pairs are counted once, so the active space has 2 ncas spinors). |
| `nelecas` | int | `0` | CASSCF: number of active electrons. |
| `cas_states` | str |  | CASSCF: the states, averaged over all of them, as `multiplicity [irrep] [roots]` separated by commas: `singlet A1 2, triplet B1`. Empty: the lowest `cas_nroots` states with the multiplicity of the input and the irrep of the SCF determinant. Spinors: `[irrep] [roots]`, e.g. `0g 3`; empty: the lowest `cas_nroots` states of any symmetry. |
| `cas_nroots` | int | `1` | CASSCF: number of states when `cas_states` is empty. |
| `cas_weights` | str |  | CASSCF: weights of the states in the order of `cas_states`, e.g. `2, 1, 1` (normalised to 1). Empty: equal weights. |
| `cas_active` | str |  | CASSCF: the starting active orbitals by their numbers in the SCF orbital table, e.g. `17, 20-22, 24` (spinors: one number of each Kramers pair or both). Empty: the orbitals around the Fermi level, or `cas_irreps`. |
| `cas_irreps` | str |  | CASSCF: active orbitals per irrep, e.g. `A1 3 B1 1 B2 2`; needs symmetry. They follow the inactive orbitals of each irrep. |
| `cas_closed` | str |  | CASSCF: inactive (doubly occupied) orbitals per irrep, e.g. `A1 2`; needs symmetry. Empty: the lowest orbitals of the SCF. |
| `cas_guess` | `mvo`, `hf` | `mvo` | CASSCF: starting virtual orbitals when `cas_active` is empty: `mvo` (modified virtual orbitals, canonical in the field of the inactive electrons only: valence-like) or `hf` (the SCF virtuals). |
| `cas_guess_charge` | str |  | CASSCF: start from the SCF orbitals of the ion with this charge, e.g. `6`, or `6 1` with its multiplicity (default: the one of `multiplicity` if possible, else 1 or 2). E.g. a closed-shell ion for a lanthanide with an open 4f shell. |
| `cas_guess_cycles` | int | `0` | CASSCF: stop the SCF that makes the starting orbitals after this many iterations, converged or not. For ions whose converged SCF takes electrons from the ligands: `1` keeps the atomic occupations of the initial guess. 0: converge. |
| `cas_guess_file` | str |  | CASSCF: start from the inactive and active orbitals of an earlier CASSCF, its file `<job>.casscf.npz`. The basis set and the geometry may differ. |
| `cas_optimizer` | `second_order`, `superci_pt` | `second_order` | CASSCF: orbital optimisation. `second_order`: few macro-iterations, each with a model Hessian. `superci_pt`: perturbative super-CI steps with DIIS, cheaper and with less memory per iteration. |
| `cas_kramers` | bool | `True` | CASSCF with spinors: rotate only pairs of time-reversed spinors together (Kramers-restricted orbitals). `false`: every spinor by itself. |
| `cas_conv_tol` | float | `1e-09` | CASSCF: convergence of the energy (Eh). |
| `cas_conv_tol_grad` | float | `1e-05` | CASSCF: convergence of the norm of the orbital gradient. |
| `cas_max_cycle_macro` | int | `100` | CASSCF: maximum number of macro-iterations. |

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
| `sos_ct` | float | `1.3` | SOS-ADC(2): the factor c_T of the opposite-spin MP1 amplitudes in the second-order singles block. |
| `sos_cc` | float | `1.17` | SOS-ADC(2): the factor c_c of each opposite-spin block between singles and doubles (the energies depend on its square). |
| `adc_spin` | `singlet`, `triplet` | `singlet` | CIS and EE-ADC(2) with an RHF reference: the spin of the excited states, `singlet` or `triplet` (spin-adapted; triplet oscillator strengths are zero). Spinor references (DHF, X2CAMF) give all states together and ignore it. |
| `cvs` | str |  | Core-valence separation: the core orbitals, numbered from 1 in energy order as in the orbital printout (spinors for DHF / X2CAMF), e.g. `1`, `1-2` or `1,3`; they must not be frozen (`fc false` or a smaller `fc_no`). Empty: no CVS. EE-ADC(2) and IP-ADC(2) only. |
| `grad_root` | int | `1` | ADC(2) and EOM-CCSD gradients (EE, IP, EA; task gradient / geomopt): the root whose gradient is computed, numbered from 1 in energy order (at most nroots). IP / EA with spinor references: averaged over its Kramers pair. EE-ADC(2): 0 is the ground state (MP2, or the double hybrid). |
| `spin_orbital` | bool | `False` | qUCCSD / EE-qUCCSD with an RHF reference: run the spin-orbital equations (BAGH 0.x `spinorbital`, set by `spinorbital` on the `!` line) instead of the closed-shell ones; EE-qUCCSD then gives singlets and triplets together. |
| `ucc_spin` | `singlet`, `triplet` | `singlet` | EE-qUCCSD with an RHF reference (closed-shell equations): the spin of the excited states, `singlet` or `triplet`. Spinor references and `spinorbital` give all states together and ignore it. |
| `ucc_convergence` | float | `1e-07` | EE-qUCCSD: convergence of each root energy (Eh) in the Davidson solver. |
| `ucc_convergence_r` | float | `1e-05` | EE-qUCCSD: convergence of the residual norm in the Davidson solver. |
| `ucc_max_cycle` | int | `100` | EE-qUCCSD: maximum number of Davidson iterations. |
| `eom_spin` | `auto`, `singlet`, `triplet`, `doublet`, `quartet` | `auto` | EE-EOM-CCSD, EE-EOM-CC3, IHFSCCSD and STEOM-CCSD (EE, DIP, DEA), DIP-IHFSCCSDT and DIP-STEOM-CCSDT with an RHF reference (spin-adapted equations): the spin of the excited, doubly ionised or doubly attached states, `singlet` or `triplet`; triple electron attachment (TEA methods): `doublet` or `quartet`. `auto`: singlet, TEA doublet. Spinor references give all states together and ignore it. |
| `eom_convergence` | float | `1e-08` | EOM-CCSD: convergence of each root energy (Eh) between Davidson iterations. EOM-CC3: of w against the eigenvalue at w. |
| `eomconv_r` | float | `1e-05` | EOM-CCSD, EOM-CC3: convergence of the residual norm of each root in the (non-Hermitian) Davidson solver. |
| `eom_max_cycle` | int | `100` | EOM-CCSD: maximum number of Davidson iterations (EOM-CC3: also of the folded iterations). |
| `max_space` | int | `60` | EOM-CCSD / EOM-CCSDT: size of the Davidson subspace at which it restarts from the lowest Ritz vectors (raised when the start vectors and the followed roots need more). A larger space takes fewer iterations and more memory (or disk at incore 4). |
| `eom_hbar` | `ccsdt`, `ccsd` | `ccsdt` | IP / EA / DIP / DEA-EOM-CCSDT: the ground state of the similarity-transformed Hamiltonian. `ccsdt` (default): the CCSDT amplitudes. `ccsd`: CCSD amplitudes (T3 = 0) and their Hbar, with the target-state triples (3h2p, 3p2h, 4h2p, 4p2h) kept, as EA-EOM-CCSD(3p-2h) (Gour, Piecuch, JCP 125, 234107 (2006)) and DEA-EOM-CCSD(4p-2h) (Shen, Piecuch, JCP 141, 244104 (2014)). The ground state then costs as CCSD and stores no triples amplitudes. |
| `fs_nactv` | int | `0` | Fock-space CC / STEOM-CC: number of active virtual orbitals, the lowest ones, counted in the orbitals of the reference (spinors for DHF / X2CAMF, spatial orbitals for RHF). 0: 6 spinors or 3 spatial orbitals. |
| `fs_nacto` | int | `0` | Fock-space CC / STEOM-CC: number of active occupied orbitals, the highest ones, counted as fs_nactv. 0: 2 spinors or 1 spatial orbital. |
| `fs_act` | str |  | Fock-space CC / STEOM-CC: the active virtual orbitals as a list instead of fs_nactv, e.g. `10,11` or `10-13`: numbered from 0 over the correlated orbitals, occupied ones first (as in BAGH 0.x). |
| `fs_acto` | str |  | Fock-space CC / STEOM-CC: the active occupied orbitals as a list instead of fs_nacto, numbered as fs_act. |
| `eom_transition` | `approximate`, `exact`, `none` | `approximate` | EE-EOM-CCSD transition moments and oscillator strengths: `approximate` (default, no cost beyond the excitation energies: Lambda = T-dagger and the left eigenvectors from the pseudo-inverse of the right ones, EOM-CCSD-lin of Dutta, Neese, Izsak, JCP 146, 214111 (2017)), `exact` (the CCSD Lambda equations and the left eigenvectors; `dipole unrelaxed` also selects it) or `none`. |

## Response properties

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `polar` | `none`, `ground`, `excited`, `all` | `none` | Linear response: dipole polarisability alpha(w) of the `ground` state, of the `excited` states (polar_states), `all`, or `none`. Methods: EE-ADC(2) and EE-qUCCSD (ground and excited states), CCSD (LR-CCSD, ground state). Formerly adc_polar (still accepted). See Properties. |
| `efield` | str | `0 0 0` | Static homogeneous electric field F (three numbers, a.u.; 1 a.u. = 5.142e11 V/m) added to the one-electron Hamiltonian of the SCF, so the orbitals relax in it: H + F . r for the electrons and - F . sum_A Z_A R_A for the nuclei, origin (0, 0, 0) (DHF: the small component carries (sigma.p) r (sigma.p) / 4c^2; X2CAMF and SFX2C1e: no picture change, as the analytic dipoles). Every method, task energy and finite_field (the field the derivatives are taken at), symmetry none. |
| `ff_property` | `dipole`, `polar`, `both` | `dipole` | task finite_field: `dipole` (mu = -dE/dF), `polar` (static polarisability alpha = -d2E/dF2, the full tensor) or `both`. Ground state only (e_total of the method; excited-state methods: their ground state). |
| `ff_step` | float | `0.002` | task finite_field: field step h (a.u.). The energies must be converged far below h^2 |alpha| (polar) or h |mu| (dipole): tighten scf_conv and the method's convergence keywords. |
| `ff_points` | int | `5` | task finite_field: points of the central differences per direction, 3 (error O(h^2)) or 5 (O(h^4)); off-diagonal alpha from the directions e_c + e_d. |
| `polar_freq` | str | `0` | Polarisability (polar): frequencies w (Eh), comma-separated, e.g. `0, 0.0656`. |
| `polar_damping` | float | `0.0` | Polarisability (polar): damping gamma (Eh) of the complex frequency w + i gamma (complex polarisability, absorption from its imaginary part); 0: real alpha. |
| `polar_convergence` | float | `1e-07` | Polarisability (polar): residual norm of the linear equations (relative to the right-hand side; ADC(2) and LR-CCSD: in the C++ solver); the error of alpha is about this times |alpha|. |
| `polar_degenerate` | float | `1e-06` | Excited-state polarisability (polar): roots closer than this (Eh) form one degenerate manifold, averaged over and left out of the sum over states. A larger value, e.g. 1e-3, takes the spin-orbit components of a multiplet as one manifold (multiplet-averaged alpha). |
| `polar_static` | `auto`, `isr`, `relaxed` | `auto` | Polarisability (polar) of EE-ADC(2) with RHF or RKS: the static limit. `isr`: that of the response of the ADC matrix, without orbital relaxation; `relaxed`: the energy derivative, from orbital-relaxed dipole moments in a field (13 more SCF and ADC(2) calculations), with the dispersion of the response added; `auto`: relaxed for double hybrids (RKS), isr otherwise. |
| `polar_step` | float | `0.002` | Polarisability with polar_static relaxed: field step h (a.u.) of the four-point derivative of the dipole moments. |
| `polar_states` | str |  | Excited-state polarisability (polar): the roots, numbered from 1 as in the state table, e.g. `1`, `1-3` or `1,4`; empty: all nroots. |

## Frozen natural orbitals (FNO / FNS)

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `fno` | `none`, `ground`, `perturbed`, `state_specific` | `none` | Frozen natural orbitals (RHF) or spinors (DHF, X2CAMF): `ground` truncates the virtual space to the natural virtuals of the MP2 ground-state density before the method runs (also the method prefixes `FNO-` and `FNS-`, e.g. `! FNS-CCSD(T)`); `perturbed` (FNO++ / FNS++, prefixes `FNO++-`, `FNS++-`; CCSD and CC3 with `polar`) uses the density of the MP2 first-order response to the dipole at the `polar_freq` frequencies instead; `state_specific` (prefixes `SS-FNO-`, `SS-FNS-`; EE, EA and DEA methods) gives each state its own space from its ADC(2), CIS(D) or pp-TDA(D) density (fno_state_density, fno_states); `none` uses all virtuals. Energies and polarisabilities only (no gradients, dipoles or finite fields). See Frozen natural orbitals. |
| `fno_add_ground` | `auto`, `true`, `false` | `auto` | Add the MP2 ground-state density to the density whose natural virtuals are kept: `auto` (state-specific: yes, as BAGH 0.x; FNO++ / FNS++: no), `true` or `false`. |
| `fno_state_density` | `adc2`, `cis(d)`, `pp-tda(d)` | `adc2` | State-specific FNO / FNS: the density of each state, from the ADC(2) of the target's sector (`adc2`: EE-, EA- or DEA-ADC(2); the doubles built in batches, never stored), `cis(d)` (EE: CIS vector and CIS(D) doubles) or `pp-tda(d)` (DEA: pp-TDA vector and first-order 3p1h doubles). The same method gives the state correction. |
| `fno_states` | str | `all` | State-specific FNO / FNS: the states (1-based, of the state-density method in all virtuals) that get their own truncated space: `all` (1 to nroots), `2`, `1,3`, `1-3`. |
| `fno_ss_extra` | int | `2` | State-specific FNO / FNS: roots solved in each truncated space beyond nroots (RHF EE / EA targets in spin orbitals, EE- and EA-EOM-CCSDT: 4 times as many), so that the state of the space is among them; it is chosen by overlap. |
| `fno_density` | `mp2` | `mp2` | FNO: the ground-state density whose natural virtuals are kept: `mp2`. |
| `fno_correction` | `auto`, `mp2`, `none` | `auto` | FNO: correction for the dropped virtuals added to the correlation energy, E(MP2, all virtuals) - E(MP2, kept virtuals): `auto` (= `mp2`; state-specific: also w(all virtuals) - w(kept virtuals) of the state-density method, ADC(2) or CIS(D), added to each excitation energy), `mp2` (ground state only) or `none`. |
| `fnothresh` | float | `1e-05` | FNO / FNS (every mode: ground, FNO++ / FNS++, state-specific): keep the natural virtuals with occupation above this; the default rule, used when nvir_act, povo and pct_occ are not set. |
| `pct_occ` | float | `0.0` | FNO: keep the fewest natural virtuals whose occupations add up to at least this fraction (0-1) of the total virtual occupation (0: not used; before fnothresh). |
| `povo` | float | `0.0` | FNO: keep this percentage of the virtual orbitals (0: not used; before pct_occ). |
| `nvir_act` | int | `-1` | FNO: keep this number of natural virtuals (-1: not used; first rule checked). |
| `fno_degen_tol` | float | `1e-08` | FNO: natural occupations equal within this relative tolerance form a degenerate set (Kramers pairs, degenerate irreps) that is never split: the cut moves to keep the whole set. |

## Geometry optimisation

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `geom_maxiter` | int | `50` | Geometry optimisation: maximum number of cycles. |
| `geom_trust` | float | `0.3` | Geometry optimisation: initial trust radius (largest step, bohr). |
| `geom_coords` | `internal`, `cartesian` | `internal` | Geometry optimisation: coordinates of the steps. `internal`: redundant internal coordinates (bonds, bends, linear bends, torsions); `cartesian`: Cartesian coordinates. |
| `geom_conv` | `loose`, `normal`, `tight` | `normal` | Geometry optimisation: convergence criteria on the largest and root-mean-square gradient and step (see Gradients and geometry optimisation). |

## Harmonic frequencies

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `freq_step` | float | `0.005` | Frequencies: displacement of the atoms (bohr) in the central differences of the gradient. |
| `temperature` | str | `298.15` | Thermochemistry (printed with frequencies): temperatures (K), comma-separated, e.g. `298.15, 500`. |
| `pressure` | float | `1.0` | Thermochemistry: pressure (atm). |
| `symmetry_number` | int | `0` | Thermochemistry: rotational symmetry number. 0: from the geometry. |
| `degeneracy` | int | `0` | Thermochemistry: degeneracy of the electronic state. 0: the spin multiplicity of the state (see Frequencies and IR spectra). |

## Resources (memory, disk, threads)

| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `maxcore` | float | `4000` | Memory limit in MB per process. Never exceeded. |
| `incore` | int | `-1` | Incore level (2-5, see Run settings). -1: chosen automatically from `maxcore`. |
| `nthreads` | int | `0` | Number of threads. 0: all cores of the machine. |
| `scratch` | str |  | Scratch directory. Empty: `$BAGH_SCRATCH`, else `./bagh_scratch`. |
| `keep_scratch` | bool | `False` | Keep scratch files after a successful run. |
| `checkpoint` | bool | `False` | Write the checkpoint `<job name>.chk.h5` (coupled-cluster amplitudes, EOM and Fock-space roots) while running. |
| `restart` | bool | `False` | Start from the checkpoint of an earlier run of this job. |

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
