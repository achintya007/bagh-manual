# Properties

## Dipole moment

The keyword `dipole` computes the electric dipole moment from the densities of
the method. It works with every `task` (with `task energy` no derivative
integrals are computed).

| `dipole` | What is computed |
|---|---|
| `none` (default) | nothing |
| `unrelaxed` | expectation value of the method's one-particle density, without orbital response |
| `relaxed` | with the orbital response: the derivative of the energy with respect to a uniform electric field (equal to the finite-field dipole) |
| `both` | both |

<!-- GENERATED:properties -->
| Method | Reference | Integrals | dipole |
|---|---|---|---|
| HF | RHF, DHF, X2CAMF, UHF | exact, ri | SCF |
| CIS | RHF, DHF, X2CAMF, UHF | exact, ri | unrelaxed, relaxed |
| MP2 | RHF, DHF, X2CAMF, X2CAMF-KS, UHF | exact, ri, cd | unrelaxed, relaxed |
| CCSD | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| CCSD(T) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| EE-ADC(2) | RHF, RKS, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| IP-ADC(2) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| EA-ADC(2) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| QUCCSD | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | unrelaxed |
| EE-QUCCSD | RHF, DHF, X2CAMF, UHF | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd<br>UHF: exact, ri, cd | unrelaxed |
| EE-EOM-CCSD | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| IP-EOM-CCSD | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
| EA-EOM-CCSD | RHF, DHF, X2CAMF, UHF | exact, ri, cd | unrelaxed, relaxed |
<!-- END GENERATED -->

For HF the two are the same (the SCF dipole is printed once). The unrelaxed
density is that of the analytic gradient before the orbital response: for MP2 the
unrelaxed MP2 density, for CCSD the Λ-based (response) density, for CCSD(T) that
density with the (T) terms (the response density of the CCSD(T) Lagrangian). The relaxed
density adds the frozen-core / active block and the Z-vector solution, the same
quantities the nuclear gradient uses, so `dipole relaxed` together with
`task gradient` costs one Z-vector solution. Frozen core is included. RHF and the
spinor references (X2CAMF, DHF) are supported; see the end of this section for
the spinor dipole operators.

```text
! CCSD cc-pvdz
%dipole both

*xyz 0 1
O  0.000000  0.000000  0.117790
H  0.000000  0.755453 -0.471161
H  0.000000 -0.755453 -0.471161
*
```

The dipole is printed in atomic units ($e a_0$) and debye ($1\ e a_0 =
2.541746\ \mathrm{D}$), with its magnitude, and written to the results file as
`results[].properties` (`dipole` for HF, `dipole_unrelaxed`, `dipole_relaxed`;
vectors in a.u.). It is taken about the origin of the input coordinates, which
matters only for ions. With `symmetry` the molecule is moved to the symmetry
frame for the calculation; the dipole (and the nuclear gradient) is given back in
the input frame.

Accuracy: the relaxed dipole is first order in errors of the amplitudes and Λ,
the unrelaxed one too; with the default `cc_convergence_r 1e-8` the CCSD dipoles
are accurate to about $2\times10^{-7}\ e a_0$. Tighten `cc_convergence_r` (and
`scf_conv`) for more digits. Checked against pyscf: unrelaxed MP2, CCSD and CCSD(T) dipoles
against its response densities, relaxed ones against four-point finite-field
derivatives of its energies (agreement about $5\times10^{-9}\ e a_0$ when
converged tightly).

Spinor references (X2CAMF, DHF) use the spinor densities of the gradient
(complex, Hermitian) with these operators:

- X2CAMF: the position operator $\mathbf r$ over the two-component spinor basis,
  without picture-change transformation (as for `sfx2c1e`). The relaxed dipole is
  still the exact derivative of the X2CAMF energy with respect to a field added to
  the two-component Hamiltonian as $\mathbf F\cdot\mathbf r$; it is not the
  derivative of the four-component energy, from which it differs by the
  picture-change error (small for light elements, growing with the nuclear charge).
- DHF: the four-component operator, $\mathbf r$ for the large and
  $(\boldsymbol\sigma\cdot\mathbf p)\,\mathbf r\,(\boldsymbol\sigma\cdot\mathbf p)/(4c^2)$
  for the small component; the relaxed dipole includes the negative-energy rotations of
  the gradient's orbital response.

Relaxed spinor dipoles agree with four-point finite-field derivatives of BAGH
energies (field added to the SCF one-electron Hamiltonian) to about
$3\times10^{-8}\ e a_0$ (water/cc-pVDZ; HF, MP2, CCSD, CCSD(T)).

Not yet: the picture-change correction of the dipole operator for `sfx2c1e` and
X2CAMF (the untransformed operator is used), other properties.

## Finite electric fields

`efield Fx Fy Fz` (atomic units; $1$ a.u. $= 5.142\times10^{11}$ V/m) puts the molecule
in a static homogeneous electric field. The field is added to the one-electron
Hamiltonian of the SCF, so the orbitals relax in it, and every method then runs as
usual on those orbitals: the energy in the field is

$$E(\mathbf F) = \langle H_0 + \mathbf F\cdot\mathbf r\rangle
  - \mathbf F\cdot\textstyle\sum_A Z_A \mathbf R_A ,$$

with the origin at $(0, 0, 0)$ of the input coordinates. The operator is the one of
the analytic dipoles: $\mathbf r$ for RHF and SFX2C1e, $\mathbf r$ over the
two-component spinor basis for X2CAMF (no picture change), and for DHF $\mathbf r$ in
the large and $(\boldsymbol\sigma\cdot\mathbf p)\,\mathbf r\,(\boldsymbol\sigma\cdot\mathbf p)/(4c^2)$
in the small component. Every method, reference and integral type works in a field;
fields need `symmetry none` (a field lowers the symmetry) and cannot be combined with
nuclear gradients.

`task finite_field` (also `FF` on the `!` line) computes the dipole moment
$\mu_c = -\partial E/\partial F_c$ and / or the static polarisability
$\alpha_{cd} = -\partial^2 E/\partial F_c\partial F_d$ from energies in fields
around `efield` (default zero). Since the field is in the SCF these are the
orbital-relaxed quantities: the relaxed dipole of the `dipole` keyword, and the
orbital-relaxed polarisability (the linear-response polarisabilities above are
unrelaxed). The derivative is that of the method's total energy, `e_total`; for
excited-state methods this is their ground state.

| Keyword | Default | Meaning |
|---|---|---|
| `ff_property` | `dipole` | `dipole`, `polar` (full tensor) or `both` |
| `ff_step` | `0.002` | field step $h$ (a.u.) |
| `ff_points` | `5` | central differences with 3 (error $O(h^2)$) or 5 (error $O(h^4)$) points per direction |

The energies needed: the field at `efield` itself, $\pm h$ (and $\pm 2h$ with 5 points)
along x, y and z, and for the polarisability the same along $\mathbf e_c+\mathbf e_d$
for the off-diagonal elements: 13 calculations for the dipole, 25 for the
polarisability with 5 points (7 and 13 with 3).

```{literalinclude} examples/hno_finite_field.inp
:language: text
```

Accuracy: a dipole from energies with error $\delta E$ has error about
$\delta E/h$, a polarisability $\delta E/h^2$, so converge the SCF and the method far
below $h^2 |\alpha|$: `scf_conv 1e-12` and the method's tightest convergence
keywords, as in the example. The SCF orbital gradient is converged as for a gradient
run. Spinor SCF energies (X2CAMF, DHF) are accurate to about $10^{-10}$ Eh at best, so
do not use steps much below $10^{-3}$ a.u. With the defaults the finite-field dipoles
agree with the analytic relaxed dipoles to about $10^{-8}\ e a_0$ (HF, MP2, CCSD,
CCSD(T); RHF, X2CAMF, DHF), and the polarisabilities with derivatives of analytic
dipoles to a few $10^{-6}$ a.u.

The energies at each point, the dipole and the polarisability are printed at the end
and written to the results file (`finite_field`, see [Results file](results_file.md)).

Not yet: unrelaxed finite fields (the field in the correlated method only, at frozen
orbitals: this needs non-canonical Fock matrices with an occupied-virtual block in the
methods), fields with symmetry, derivatives of excited-state energies.

## qUCCSD and EE-qUCCSD properties

With `QUCCSD` and `EE-QUCCSD`, `dipole unrelaxed` gives first-order properties as in
BAGH 0.x, from the qUCCSD amplitudes and (EE-qUCCSD) eigenvectors through the
intermediate state representation (ISR) of ADC(2):

- the ground-state dipole from the qUCCSD one-particle density (singles and doubles
  amplitudes, terms to fourth order; Hermitised);
- EE-qUCCSD: for every state the transition moment $\langle 0|\mathbf r|n\rangle$ and
  the oscillator strength $f_n = \tfrac23\omega_n|\langle0|\mathbf r|n\rangle|^2$ (length
  gauge), from the ADC(2) transition density with the qUCCSD $t_1$ and $t_2$ in place of
  the perturbative amplitudes;
- EE-qUCCSD: the dipole of every state, $\boldsymbol\mu_n = \boldsymbol\mu_0 -
  \langle n|\mathbf B^{\mathbf r}|n\rangle$, with $\mathbf B$ the ISR(2) matrix of
  $\mathbf r - \langle 0|\mathbf r|0\rangle$ (its expectation value is the change of
  $\langle\mathbf r\rangle$ on excitation; BAGH 0.x's ISR(2) difference density).

No orbital response (qUCCSD has no gradient yet): `relaxed` and `both` are input
errors. The results file has `dipole_unrelaxed` (ground state), `dipole_root_<k>` and
the oscillator strengths in the state table; the output also prints
$|\langle0|x|n\rangle|$, $|\langle0|y|n\rangle|$, $|\langle0|z|n\rangle|$. RHF
(singlets or triplets; triplet oscillator strengths are zero) and spinor references
(X2CAMF, DHF), exact, RI and Cholesky integrals.

`polar` (next section) gives EE-qUCCSD polarisabilities the same way as for
EE-ADC(2): the same ISR moments and state-to-state matrix, but with the full EE-qUCCSD
matrix $\mathbf M$ (its doubles-doubles block is not diagonal, so nothing is folded) in
the linear equations. They are solved in the full singles and doubles space by a
minimum-residual method on one subspace shared by all right-hand sides and frequencies,
started from the computed eigenvectors (`bagh.core.linear_response`).

The ISR state-to-state matrix is that of EE-ADC(2) (next section): the ISR of
$\mathbf r-\langle0|\mathbf r|0\rangle$, as BAGH 0.x (`bmatrix`) and adcc.

Differences from BAGH 0.x, where it is in error (the numbers here are the corrected
ones): its excited-state dipoles (`ADC_EXDM`) add to an intermediate in place before
using it again (errors up to $2\times10^{-3}\,ea_0$ for water/STO-3G); its excited-state
polarisability takes the dipole component $B$ for both moments of $\alpha_{AB}$ and the
MP2 $t_1^{(2)}$ in one of its two state-to-state matrices; its ground-state
polarisability stops with an error in its sum-over-states parser. Its ground-state
density is written for real orbitals; here every term carries the conjugations of
complex spinors.

Checks: against BAGH 0.x (water/STO-3G, spin orbitals) the correlation dipole to
$10^{-8}\,ea_0$ and the oscillator strengths to its printed digits; the state dipoles
against BAGH 0.x's difference density without its error (to $10^{-10}$); ground- and
excited-state polarisabilities against sums over all eigenstates of the dense qUCCSD
matrix (spin orbitals and X2CAMF; static, dynamic, damped, degenerate states); RHF
singlets and triplets equal the spin-orbital equations; spinor results do not change
under random spinor phases.

RHF references run closed shell: singlets and triplets in their own spin-adapted
spaces, with the same results as the spin-orbital equations (`spinorbital`). For a
triplet run the ground-state polarisability comes from the singlet space, since the dipole
operator excites singlets only.

For excited-state polarisabilities the computed roots are first refined together in
their own span (Rayleigh-Ritz). Every root outside the state's degenerate set is then
taken out of the linear equations and its term added exactly, as
$\langle u_n|\mathbf B f\rangle/(\omega_n-\omega_f\mp z)$. This changes no result, but
roots close to $\omega_f$ would otherwise leave $\mathbf M-\omega_f$ nearly singular.
Roots within $10^{-3}$ Eh of the state are listed with their part of
$\alpha_\mathrm{iso}$. If the last root lies that close, the output warns that a
partner beyond `nroots` may be missing; raise `nroots` then. The residual of the
equations is measured on the complement of these roots, since their small eigenvector
error would otherwise set a floor above the tolerance.

With `backend cpp` the properties come from the C++ qUCCSD kernels, right after the
roots and while the EE-qUCCSD matrix is still set up. Nothing is solved twice, and RI,
Cholesky and symmetry (one irrep at a time) work as for the energies. `backend both`
also runs the Python reference and stops if the two differ.

## ADC(2) and EE-qUCCSD polarisabilities

With EE-ADC(2) and EE-qUCCSD the keyword `polar` computes dipole polarisabilities
by linear response in the intermediate state representation (ISR) of strict ADC(2)
(Trofimov and Schirmer 1995; Schirmer and Trofimov 2004): `ground` (the ground state),
`excited` (the excited states of `polar_states`, default all `nroots`), or `all`.
What follows describes EE-ADC(2); for EE-qUCCSD see the section above (same keywords,
the qUCCSD amplitudes and matrix).

| Keyword | Meaning |
|---|---|
| `polar` | `none` (default), `ground`, `excited`, `all` |
| `polar_freq` | frequencies $\omega$ in Eh, comma-separated (default `0`) |
| `polar_damping` | damping $\gamma$ in Eh (default 0); $\gamma>0$ gives the complex $\alpha(\omega+i\gamma)$ |
| `polar_states` | excited states, numbered as in the state table: `1`, `1-3`, `1,4` |
| `polar_convergence` | residual of the linear equations relative to the right-hand side (default $10^{-7}$) |
| `polar_static` | static limit, EE-ADC(2): `auto`, `isr`, `relaxed` (see below) |
| `polar_step` | field step of `relaxed` (default 0.002 a.u.) |

These keywords were called `adc_polar`, `adc_polar_freq`, ... before CCSD response was
added. The old names are still accepted.

The ground-state polarisability is

$$\alpha_{AB}(\omega) = \mathbf F_A^\dagger(\mathbf M-z)^{-1}\mathbf F_B
+ \mathbf F_B^\dagger(\mathbf M+z)^{-1}\mathbf F_A,\qquad z=\omega+i\gamma,$$

with $\mathbf M$ the ADC(2) matrix and $\mathbf F$ the vectors of the ground-to-excited
transition moments (the same transition density as the oscillator strengths, so
`adc_tdm_t2` applies). The equations are solved in the full singles and doubles space
(the doubles folded exactly into the singles), so the sum runs over all states, not only
the `nroots` printed. The excited-state polarisability of state $f$ is

$$\alpha^f_{AB}(\omega) = \sum_{n\neq f}\Big[\frac{\mu^A_{fn}\mu^B_{nf}}{\omega_n-\omega_f-z}
+ \frac{\mu^B_{fn}\mu^A_{nf}}{\omega_n-\omega_f+z}\Big],$$

the sum running over the ground state ($n=0$) and all ADC(2) states, with the
state-to-state dipole matrix of the ISR (singles-singles to second order, singles-doubles
to first, doubles-doubles to zeroth order). This matrix is the ISR of
$\mathbf r-\langle0|\mathbf r|0\rangle$, as in adcc (Schirmer and Trofimov 2004). The
ground-state expectation value is $\delta_{IJ}$ over the whole singles and doubles space,
so it couples no two states. pyscf instead adds the second-order ground-state density
times the overlap of the singles parts, $\langle L_1|R_1\rangle$, which couples distinct
states beyond second order (water/cc-pVDZ: $\alpha$ of the lowest states differs by
about $10^{-4}$ relative). Before this change bagh1 used pyscf's form. For a state with a degenerate partner
(within $10^{-6}$ Eh, e.g. the components of an E state or a spinor $|\Omega|>0$ pair)
the partners are left out of the sum (their terms cancel for $z\neq0$) and the
polarisability is averaged over the degenerate set, which makes it independent of how
the set is mixed; the output notes it. `polar_degenerate` sets the threshold. A
larger value, e.g. $10^{-3}$ Eh, takes all spin-orbit components of a multiplet as one
set and gives the multiplet-averaged polarisability. With the default, a component's own
$\alpha$ can be dominated by its partners, through terms
$|\langle n|\mathbf B|f\rangle|^2/(\omega_n-\omega_f)$.

The computed roots are first refined together in their own span (Rayleigh-Ritz with the
unfolded matrix). Every root outside the state's degenerate set is then taken out of the
right-hand sides, and its term is added exactly. Its singles part is kept in the search
space of the folded equations, which would otherwise be nearly singular close to it.
None of this changes the result. As for EE-qUCCSD (below), roots within $10^{-3}$ Eh of
the state are listed with their part of $\alpha_\mathrm{iso}$, and the output warns
when the last root is one of them.

With `adc_spin triplet` (RHF) the excited states are triplets. The dipole operator is
spin-free, so a triplet couples only to other triplets: the ground-state term is absent,
and the sum runs over the triplet states. The state-to-state matrix for the $M_S=0$
components comes from the spin-orbital ISR terms. The ground-state polarisability
(`ground`, `all`) is the singlet one, as in a singlet run.

```text
! EE-ADC(2) cc-pvdz
%nroots 3
%polar all
%polar_freq 0, 0.0656
%polar_states 1

*xyz 0 1
O  0.000000  0.000000  0.117790
H  0.000000  0.755453 -0.471161
H  0.000000 -0.755453 -0.471161
*
```

The output gives the $3\times3$ tensor (a.u., $e^2a_0^2/E_h$) per frequency and its
isotropic mean, with the imaginary part when $\gamma>0$; the results file has
`results[].polarizabilities` (below). The tensors are in the input frame, also with
`symmetry`. RHF (singlets and triplets) and spinor references (X2CAMF, DHF), exact, RI
and Cholesky integrals; not with `cvs`, and with `task energy` only.

The C++ backend (default) solves each linear system iteratively in the folded singles
space (minimal-residual GCR with the orbital-energy preconditioner), so every iteration
costs one folded ADC(2) sigma vector, as in the excitation-energy solver; a polarisability
takes 3 (static) or 6 (dynamic) solves per frequency, the excited-state one as many per
state. The residual is converged to `polar_convergence` relative to the right-hand
side, which bounds the relative error of $\alpha$ to about the same (benzene/cc-pVDZ, RI:
the symmetry-equivalent $\alpha_{xx}$ and $\alpha_{yy}$ agree to $4\times10^{-7}$; the
ground state and one excited state at two frequencies, 18 solves, take about as long as
the excitation energies). Memory: about 17 arrays of $o^2v^2$ on top of the excitation
energies.

With `symmetry`, the response runs on the symmetry kernels of the excitation energies
(RHF singlets and triplets, X2CAMF and DHF; exact, RI and Cholesky integrals):
- The integrals stay in symmetry blocks.
- Each sigma vector works only on the irreps that the vector occupies.
- The amplitudes of the state-to-state dipole terms are dense, as in C1.

Benzene/cc-pVDZ (RI, D2h), with the settings above:
- With symmetry: peak memory 396 MB against 524 MB in C1, and 23 s in total against 21 s.
- The symmetry excitation energies are faster than the C1 ones, while the response itself
  takes about twice as long. The cause is the small block matrix products at this size.

### Orbital-relaxed static limit

The response of the ADC(2) matrix has the poles and transition moments of ADC(2), but the
orbitals do not respond to the field. Its static limit is therefore not the second
derivative of the ADC(2) energy, and for excited states the difference is large (water
6-31G, $\alpha_{zz}$ of the lowest singlet: 2.35 a.u. from the response, 3.30 from the
energy). `polar_static relaxed` replaces the static limit and keeps the dispersion:

$$\boldsymbol\alpha(\omega+i\gamma)=\boldsymbol\alpha_\mathrm{relaxed}(0)
+\boldsymbol\alpha_\mathrm{ISR}(\omega+i\gamma)-\boldsymbol\alpha_\mathrm{ISR}(0),\qquad
\boldsymbol\alpha_\mathrm{relaxed}(0)=\frac{d\boldsymbol\mu}{d\mathbf F}=-\frac{d^2E}{d\mathbf F^2}.$$

The poles and residues stay those of ADC(2). The correction does not depend on the
frequency. $d\boldsymbol\mu/d\mathbf F$ comes from
analytic orbital-relaxed dipole moments at twelve field points (four-point differences,
step `polar_step`) and one calculation without a field. One set of calculations serves the
ground state and all states of `polar_states`.

| `polar_static` | static limit |
|---|---|
| `auto` (default) | `relaxed` for [double hybrids](methods/double_hybrids.md), `isr` otherwise |
| `isr` | of the ADC(2) response, as described above |
| `relaxed` | the energy derivative; EE-ADC(2) with RHF or RKS, singlets and triplets |

- In the field, states are followed by the overlap of their singles with those of the states
  without a field, and a degenerate set as a whole. The run stops when a state cannot be
  followed (overlap below 0.5).
- The output gives both static values and the asymmetry of $d\mu_c/dF_d$, a measure of the
  numerical error. A state with a large hyperpolarisability needs a smaller `polar_step`.
- The calculations in the field run without symmetry and need the memory of the
  [gradient](gradients.md#memory-and-incore-levels) at the chosen incore level.
- The relaxed values agree with second derivatives of the energies to $3\times10^{-5}$ a.u.
  (water and HNO, STO-3G; ground state and lowest excited state).

With `polar excited` or `all`, the excitation energies are converged to at least
$10^{-10}$ Eh (residual $10^{-7}$). The C++ response then uses those states directly. The
Python reference (`backend py`) solves for the states again, forms the folded singles
matrix densely and solves the equations directly: small molecules only.

Checks: the polarisabilities equal a sum over all eigenstates of the unfolded ADC(2)
matrix (to $10^{-11}$); C++ equals Python to $10^{-7}$ relative (`backend both`); the
symmetry kernels equal the C1 kernel (to $10^{-7}$ of $|\alpha|$); the state-to-state dipole matrix equals adcc's ISR(2)
state-to-state equations (spin orbitals, random amplitudes, to $10^{-11}$) and pyscf's
ADC(2) state-to-state densities without pyscf's ground-state term (RHF, to $10^{-8}$); spinor and RHF results agree with a
spin-free Hamiltonian, for singlets and for triplets (the spinor result averaged over the
three triplet components, to $5\times10^{-8}$).

## Coupled-cluster polarisabilities (LR-CCSD, LR-CC3)

With method CCSD or CC3, `polar ground` computes the ground-state dipole polarisability by
coupled-cluster linear response (Christiansen, Jorgensen and Hattig 1998). The keywords
are those of the section above (`polar_freq`, `polar_damping`, `polar_convergence`).
The response is available for RHF and spinor references (DHF, X2CAMF), with exact, RI or
Cholesky integrals.

The first-order amplitudes $X^B(\omega)$ solve
$(\mathbf{A}-\omega)X^B(\omega) = -\xi^B$, where $\mathbf{A}$ is the CCSD Jacobian and
$\xi^B$ is the dipole operator acting on the CCSD state. One Krylov space serves all
three components and all frequencies, at $+\omega$ and $-\omega$. The response function
uses the CCSD $\Lambda$ amplitudes: the same ones as for CCSD gradients and densities.
It is

$$
\langle\langle A;B\rangle\rangle_\omega = \tfrac12\,C^{\pm\omega}
\left[\eta^A X^B(\omega) + \eta^B X^A(-\omega) + F X^A(-\omega) X^B(\omega)\right],
\qquad \alpha_{AB}(\omega) = -\langle\langle \mu_A;\mu_B\rangle\rangle_\omega .
$$

Here $\eta$ and $F$ are the first and second derivatives of the CCSD Lagrangian. With
damping, $\omega$ becomes $\omega + i\gamma$, and the complex $\alpha$ is reported
(`alpha_imag` in the results file). The orbitals are not relaxed: orbital relaxation
enters through $T_1$, as is usual for LR-CC. The static $\alpha$ is the second
derivative of the CCSD energy in a finite field at fixed orbitals.

```text
! CCSD cc-pvdz X2CAMF
%polar ground
%polar_freq 0, 0.0656
*xyz 0 1
O  0.000000  0.000000  0.117790
H  0.000000  0.755453 -0.471161
H  0.000000 -0.755453 -0.471161
*
```

For RHF references the C++ kernel uses the spin-adapted equations and real arithmetic.
There $F X^B$ is evaluated once per solution vector: it is the $X$-dependent part of the
right-hand side of the perturbed $\Lambda$ equations, so no perturbed $\Lambda$
amplitudes are solved for. With damping the Krylov space is complex, and the real
kernel acts on its real and imaginary parts.

`backend both` runs the Python reference and the C++ kernel and stops if they differ.
The Python reference takes the response from derivatives of the CCSD equations; the
C++ kernel uses the explicit equations.

With `symmetry` on, the $\Lambda$ amplitudes and the response both run in symmetry
blocks (RHF and spinor references, exact, RI and Cholesky integrals). Each dipole
component is split into parts of one symmetry species. In the abelian subgroups of
$D_{2h}$ (RHF) and the spinor double groups with $2m_j \bmod 4$ each component is one
part; for a linear molecule (spinor keys $2m_j$), $x$ and $y$ each split into
$\Delta m_j = +1$ and $-1$ parts. Each part is solved in its own symmetry sector, and
parts of one species share one Krylov space. The response function sums over the
parts, so the tensor is the same as without symmetry, reported in the input frame. For
water in cc-pVDZ the response is about 2 (RHF) to 4 (X2CAMF) times faster than without
symmetry.

### LR-CC3

With method CC3, `polar ground` gives the LR-CC3 polarisability (Christiansen, Koch and
Jorgensen 1995) after the CC3 energy, for the same references and integrals. The
singles and doubles part is that of LR-CCSD, evaluated at the CC3 $t_1$, $t_2$ and with
the CC3 $\Lambda$ amplitudes ([CC3](methods/cc3.md)), solved once. The perturbation
enters the triples equation at zeroth order, so the first-order triples

$$
X_3^B(\omega) = \frac{\langle\mu_3|[\hat H, X_2^B] + [[\hat H, X_1^B], T_2]
 + [\hat\mu_B, T_3] + [[\mu_B, T_2], T_2]/2|0
angle}
{\varepsilon_i + \varepsilon_j + \varepsilon_k - \varepsilon_a - \varepsilon_b
 - \varepsilon_c + \omega}
$$

are eliminated for each frequency. The effective Jacobian then depends on $\omega$, so
each of $\pm\omega$ has its own Krylov space (three components each). The triples
amplitudes, multipliers and first-order triples are never stored: they are built in
slabs of fixed $k$ and $a$ ($o^2 v^2$ numbers each) and used at once, which keeps the
cost of every step at $o^3 v^4$ (one $o^3 v^4$ pass per Jacobian product, and one per
frequency for the response function). The permutational symmetry of the triples moves
the one-body operators onto the indices held in a slab. The response function needs no
perturbed $\Lambda$ amplitudes. With symmetry (closed shell, no damping; exact integrals
at incore level 5, RI or Cholesky also at 4 and 3, the integrals then from the dressed
3-centre factors without a four-virtual array) the slabs, integrals and amplitudes are
kept in symmetry blocks, and each part of a dipole
component of one symmetry is solved in its own symmetry sector; the slabs run in parallel,
and the result does not depend on the number of threads. Damped LR-CC3 and spinor
references use the symmetry-adapted orbitals in the dense kernel.

`backend both` compares the C++ kernel with the Python reference, which takes the
response from derivatives of the CC3 Lagrangian with explicit triples. The static
$\alpha$ equals the second derivative of the CC3 energy in a finite field (the field in
the triples equation too), and the closed-shell and spin-orbital equations agree.
