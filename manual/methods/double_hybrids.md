# Double-hybrid functionals: DH-ADC(2) excitation energies

## What it computes

Excitation energies and oscillator strengths with global and range-separated double-hybrid
density functionals: **EE-ADC(2)** on Kohn–Sham orbitals (reference RKS). The Kohn–Sham part of the functional
is treated in the Tamm–Dancoff approximation (TDA), and the second-order (MP2) part of the
functional through ADC(2), following Mester and Kállay. Singlets, or triplets with
`adc_spin triplet`; closed shells; exact, RI and Cholesky integrals; with or without
symmetry. The ground-state energy printed is the double-hybrid energy.

Compared with TDA double hybrids that add a perturbative (D) correction to each root, the
doubles enter the eigenvalue problem itself, so nearly degenerate states mix correctly and
transition moments include the second order.

## Theory and references

The energy of a global double hybrid is

$$
E = E_\mathrm{KS}[a_x] + c_\mathrm{OS}\,E^\mathrm{OS}_\mathrm{MP2}
  + c_\mathrm{SS}\,E^\mathrm{SS}_\mathrm{MP2},
$$

with the MP2 part evaluated on the converged Kohn–Sham orbitals. The states solve the folded
[ADC(2)](adc2.md) equation with Kohn–Sham orbital energies everywhere and

$$
M^{(0+1)}_{ia,jb} = (\varepsilon_a-\varepsilon_i)\,\delta_{ij}\delta_{ab}
 + 2\,(ia|jb) - a_x\,(ij|ab) + 2\,(ia|f_\mathrm{xc}|jb)
$$

in place of the first-order block (triplets: without $2(ia|jb)$, and with the triplet
kernel). Every second-order term (the second-order singles block, the coupling through the
doubles, the transition density) is multiplied by $c_\mathrm{OS}$ or $c_\mathrm{SS}$
according to the spins of the two electrons. The limits are exact: $a_x=c_\mathrm{OS}=
c_\mathrm{SS}=1$ without DFT terms is ADC(2), and $c_\mathrm{OS}=c_\mathrm{SS}=0$ is TDA.

Different factors for the two spins do not treat the three components of a triplet alike;
the triplet energies are those of the $M_S=0$ component, the usual choice.

- D. Mester, M. Kállay, *J. Chem. Theory Comput.* **18**, 865 (2022) (ADC(2)-based
  double hybrids, spin scaling, transition moments, PBE-P86).

### Range separation

`RS-PBE-P86` and its spin-scaled variants (and `dh_mu` with `functional custom`) split the
Coulomb operator. One attenuated operator

$$
g_X(r) = \frac{a_x + (1-a_x)\,\mathrm{erf}(\mu r)}{r}
$$

takes the place of $a_x/r$ in the exact exchange and of $1/r$ in **every** second-order term;
the exchange and correlation functionals are replaced by their short-range parts. At long
range the exchange is then exact, which repairs charge-transfer and Rydberg states. The
Coulomb terms, in the SCF and in the TDA matrix ($2(ia|jb)$), keep $1/r$. The short-range
functionals are those of the uniform electron gas (exchange: Savin; correlation: Paziani et
al.), carried over to the gradient-corrected functional by the local ratio of short-range to
full energy density. The limits are again exact: $\mu\to0$ is the global functional with
$a_x$ and $a_x^2c$, and $\mu\to\infty$ is ADC(2) on Hartree–Fock orbitals. All properties
below, gradients included, are available.

This is the RS form of Mester and Kállay. Their long-range-corrected (LC) functionals, with
$1/r$ in the second-order terms, are not implemented.

- D. Mester, M. Kállay, *J. Chem. Theory Comput.* **17**, 927 (2021) (range separation).
- S. Paziani, S. Moroni, P. Gori-Giorgi, G. B. Bachelet, *Phys. Rev. B* **73**, 155111
  (2006).

### Scaled opposite spin in $O(N^4)$ steps

Without same-spin terms ($c_\mathrm{SS}=0$), RI or Cholesky factors $L^P$ and the Laplace
transform of the denominators,

$$
\frac{1}{D-\omega}\approx\sum_z w_z\,e^{\omega t_z}e^{-Dt_z},
$$

reduce every step from $O(N^5)$ to $O(N^4)$ (`dh_laplace true`). With $B=L_{ov}$,
$\Delta_{ia}=\varepsilon_a-\varepsilon_i$ and
$R^P_{ia}=\sum_b L^P_{ab}x_{ib}-\sum_j L^P_{ij}x_{ja}$, the doubles contribute

$$
\sigma = -c_\mathrm{OS}\,R^{T}\!\!\sum_z w_z e^{\omega t_z}e^{-\Delta t_z}
\sum_Q\left[V_{PQ}R^Q_{ia}\pm W_{PQ}B^Q_{ia}\right],\quad
V=B\,e^{-\Delta t}B^T,\; W=B\,e^{-\Delta t}R^T
$$

(upper sign singlets, lower sign triplets), and the second-order singles block, the MP2 energy
and the transition density follow from the same intermediates. The exchange–correlation
kernel acts on vectors on the grid. Nothing of size $o^2v^2$ is formed or stored.

| Step | Cost | How often |
|---|---|---|
| MP2 energy, $V$, one-particle intermediates | $n_z\,ovX^2$ | twice |
| first-order terms and $f_\mathrm{xc}$ | $ov^2X + oN N_\mathrm{grid}$ | per vector |
| second-order singles block | $o^2vX + n_z\,ovX$ | per vector |
| doubles | $ov^2X + n_z\,ovX^2$ | per vector |
| oscillator strength | $n_z\,(ovX^2 + ov^2X)$ | per state |
| densities for dipole moments and gradients | $n_z\,(ovX^2 + ov^2X)$ | per state |
| polarisabilities: right-hand sides | $n_z\,(ovX^2 + ov^2X)$ | per state and frequency |
| polarisabilities: linear equations | as the root search | per trial vector, all frequencies together |
| polarisabilities: products of two doubles vectors | $n_z^2\,ovX^2$ | per state |

$N$ is the number of basis functions, $X$ that of auxiliary functions and $n_z$ the number of points (about 6 to 12),
chosen so that the relative error of the denominators stays below `laplace_tol`. The largest
arrays are $v^2X$.

Relaxed dipole moments and gradients of these functionals need no amplitudes either. At fixed
singles vector the state energy is an explicit function of the factors and of the Fock matrix;
the doubles, for example, contribute

$$
-c_\mathrm{OS}\sum_z w_z e^{\omega t_z}\left[\mathrm{tr}(VU)\pm\mathrm{tr}(WW)\right],
\qquad U=R\,e^{-\Delta t}R^T .
$$

Its derivative with respect to $L^P$ is the two-particle density
$\Gamma^P_{pq}=\sum_{rs}\Gamma_{pqrs}L^P_{rs}$, and that with respect to the Fock matrix the
one-particle density, where $e^{-t f}$ gives divided differences of
$e^{-t\varepsilon_p}$ and $e^{-t\varepsilon_q}$. The quadrature points are held fixed, which leaves an
error of the order of `laplace_tol`. The orbital response and the derivative integrals are those
of the next sections.

The [polarisabilities](#polarisabilities) use the same factorisation. The right-hand sides
$Q$ of the linear equations contain a dipole operator acting on one electron–hole pair of a
doubles vector $Z\sim(D-\omega_f)^{-1}RB^T$, and their denominators differ in that pair only, so
one quadrature with divided differences is enough:

$$
\frac{\mu_{ab}}{(D_{ia,jc}-z)(D_{ib,jc}-\omega_f)}\approx
\mu_{ab}\sum_z w_z\,e^{-t_z\Delta_{jc}}\,
\frac{e^{-t_z(\Delta_{ib}-\omega_f)}-e^{-t_z(\Delta_{ia}-z)}}{(\Delta_{ia}-z)-(\Delta_{ib}-\omega_f)} .
$$

The product $\langle Q|(z-D)^{-1}|Q\rangle$ has the two operators on different pairs and needs two
quadratures. It is quadratic in the interaction, so both are fitted to 100 times
`laplace_tol` (at most 0.01). With `polar_damping` the points also hold for the complex
denominators.

- J. Almlöf, *Chem. Phys. Lett.* **181**, 319 (1991); Y. Jung, R. C. Lochan, A. D. Dutoi,
  M. Head-Gordon, *J. Chem. Phys.* **121**, 9793 (2004).

### Relaxed densities and dipole moments

`dipole relaxed` gives the dipole moments of the ground state and of the state `grad_root` as
derivatives of their energies with respect to an electric field. The unrelaxed densities are
those of the [EE-ADC(2) gradient](../gradients.md) with every second-order term scaled as
above. The orbital response differs from that of ADC(2) in two places. The closed-shell
response operator contains the functional,

$$
G[P] = 2J[P] - a_x K[P] + 2\int f_\mathrm{xc}\,\rho_P ,
$$

and the kernel term $2\iint \rho_T f_\mathrm{xc}\,\rho_T$ of the excitation energy, with
$\rho_T=\sum_{ia} x_{ia}\phi_i\phi_a$, depends on the orbitals both through $\rho_T$ and
through the ground-state density in $f_\mathrm{xc}$. It adds to the orbital Lagrangian

$$
X_{ri} \mathrel{+}= 4\sum_a V_{ra}x_{ia} + 8\,W_{ri},\qquad
X_{ra} \mathrel{+}= 4\sum_i V_{ri}x_{ia},\qquad
V=\int f_\mathrm{xc}\,\rho_T,\quad W=\int g_\mathrm{xc}\,\rho_T\rho_T ,
$$

with $g_\mathrm{xc}$ the third derivative of the functional, on the grid of the kernel.

### Nuclear gradients

`task gradient` and `task geomopt` give the gradient and the optimised structure of the state
`grad_root`; `grad_root 0` is the ground state of the double hybrid. At fixed density matrices
the functional contributes the derivative of

$$
E_\mathrm{xc}[\rho_0] + \int v_\mathrm{xc}\,\rho_P + 2\iint \rho_T f_\mathrm{xc}\,\rho_T ,
$$

with $\rho_P$ the relaxed density of the second-order terms and the excitation. The motion
of the grid points with their atoms and the derivatives of the weights are included, so the
gradient is the derivative of the energy as computed and the forces add up to zero. The other
terms are those of the [EE-ADC(2) gradient](../gradients.md), with the fraction $a_x$ of
exact exchange.

### Polarisabilities

`polar` gives the [polarisabilities](../properties.md) of the ground state and of the
excited states, singlets or triplets, static and at the frequencies `polar_freq`:

$$
\boldsymbol\alpha(\omega)=\boldsymbol\alpha_\mathrm{relaxed}(0)
+\boldsymbol\alpha_\mathrm{ISR}(\omega)-\boldsymbol\alpha_\mathrm{ISR}(0).
$$

The static limit is the second derivative of the double-hybrid energy of the state, from
relaxed dipole moments in a field. The dispersion is the response of the double-hybrid
matrix, so the poles are the excitation energies (for an excited state, their differences).
`polar_static isr` leaves out the first correction. In this response

- every amplitude of a double excitation, in the ground state and in the excited states,
  carries $\sqrt{c_{OS}}$ or $\sqrt{c_{SS}}$, so that products of two of them carry $c$, as in
  the matrix. State-to-state transition moments follow from the ADC(2) expressions with
  these amplitudes.
- the ground-to-excited moments have the correlation of first order from the Kohn–Sham
  kernel instead of from the MP1 amplitudes,

$$
F_{ia}=\sqrt2\,\mu_{ia}-\sqrt2\sum_{jb}\frac{B_{ia,jb}\,\mu_{jb}}
{\Delta_{ia}+\Delta_{jb}}+\dots,\qquad
B_{ia,jb}=2(ia|jb)-a_x(ib|ja)+2(ia|f_\mathrm{xc}|jb),
$$

  with $\Delta_{ia}=\varepsilon_a-\varepsilon_i$. This is the leading de-excitation term of
  time-dependent DFT, and with exact exchange alone it is the ADC(2) term. The printed
  oscillator strengths follow the published definition (second-order term from the scaled
  amplitudes), so the residues of $\boldsymbol\alpha(\omega)$ differ slightly from them.

With Hartree–Fock exchange, no correlation functional and $c_{OS}=c_{SS}=1$ all this is
ADC(2).

### Ground states with spin–orbit coupling (X2CAMF)

`! X2CAMF B2PLYP MP2` (reference `x2camf-ks`) runs the double hybrid on two-component
Kohn–Sham spinors: energies, relaxed and unrelaxed dipole moments, nuclear gradients and
geometry optimisation, for closed and open shells. The second-order energy is

$$
E_2 = \tfrac{1}{2}(c_\mathrm{OS}+c_\mathrm{SS})\,E_\mathrm{dir} + c_\mathrm{SS}\,E_\mathrm{ex},\quad
E_\mathrm{dir}=\tfrac12\sum_{ijab}\frac{|(ia|jb)|^2}{D_{ijab}},\quad
E_\mathrm{ex}=-\tfrac12\,\mathrm{Re}\sum_{ijab}\frac{(ia|jb)^*(ib|ja)}{D_{ijab}} .
$$

Without spin–orbit coupling and for a closed shell this is exactly
$c_\mathrm{OS}E^\mathrm{OS}+c_\mathrm{SS}E^\mathrm{SS}$. With spin–orbit coupling the two
spins are not separable, and the expression is the definition used. For an open shell the
separation does not exist, so functionals with $c_\mathrm{OS}\neq c_\mathrm{SS}$ are refused.

A closed shell has no magnetisation and uses the functional of the density. An open shell
(multiplicity above 1) has a magnetisation vector $\mathbf m(\mathbf r)$ whose direction
varies in space. It uses the multicollinear functional, the average of the collinear one over
all spin directions, whose energy does not depend on the orientation of the molecule. The
orbital response of the gradient contains its complete kernel,

$$
G[P] = J[P]-a_xK[P]+\int f_\mathrm{xc}^{\mathrm{mc}}\,(\rho_P,\mathbf m_P).
$$

The multiplicity gives the number of open Kramers pairs of the initial guess; the spinors are
not eigenfunctions of the spin.

- Z. Pu, H. Li, N. Zhang, H. Jiang, Y. Gao, Y. Xiao, Q. Sun, Y. Zhang, S. Shao, *Phys. Rev.
  Research* **5**, 013036 (2023) (multicollinear functionals).

### Functionals

<!-- GENERATED:functionals -->
| Functional | Kohn–Sham part (exchange,correlation) | $c_{OS}$ | $c_{SS}$ | $\mu$ (bohr$^{-1}$) | Reference |
|---|---|---|---|---|---|
| `PBE-P86` | `0.68*HF+0.32*PBE,0.65*P86` | 0.35 | 0.35 | – | Mester, Kállay, J. Chem. Theory Comput. 18, 865 (2022) |
| `PBE-P86-SMOOTH` | `0.68*HF+0.32*PBE,0.65*P86-0.65*PZ+0.65*PZ_MOD` | 0.35 | 0.35 | – | PBE-P86 with Perdew-Zunger parameters without the energy jump at r_s = 1, for consistent numerical derivatives; not a published functional |
| `DSD-PBEP86` | `0.70*HF+0.30*PBE,0.43*P86` | 0.53 | 0.25 | – | Kozuch, Martin, Phys. Chem. Chem. Phys. 13, 20104 (2011); no dispersion correction |
| `PBE0-2` | `0.793700525984*HF+0.206299474016*PBE,0.5*PBE` | 0.5 | 0.5 | – | Chai, Mao, Chem. Phys. Lett. 538, 121 (2012) |
| `PBE-QIDH` | `0.693361274351*HF+0.306638725649*PBE,0.666666666667*PBE` | 0.3333 | 0.3333 | – | Brémond et al., J. Chem. Phys. 141, 031101 (2014) |
| `B2PLYP` | `0.53*HF+0.47*B88,0.73*LYP` | 0.27 | 0.27 | – | Grimme, J. Chem. Phys. 124, 034108 (2006) |
| `B2GPPLYP` | `0.65*HF+0.35*B88,0.64*LYP` | 0.36 | 0.36 | – | Karton et al., J. Phys. Chem. A 112, 12868 (2008) |
| `RS-PBE-P86` | `0.5*HF+0.5*PBE,0.75*P86` | 1 | 1 | 0.7 | Mester, Kállay, J. Chem. Theory Comput. 18, 865 (2022) |
| `RS-PBE-P86-SCS` | `0.5*HF+0.5*PBE,0.75*P86` | 1.24 | 0.64 | 0.7 | Mester, Kállay, J. Chem. Theory Comput. 18, 865 (2022) |
| `RS-PBE-P86-SOS` | `0.5*HF+0.5*PBE,0.75*P86` | 1.69 | 0 | 0.7 | Mester, Kállay, J. Chem. Theory Comput. 18, 865 (2022) |
<!-- END GENERATED -->

A functional is chosen by its name on the `!` line, which also selects the RKS reference, or
with `%functional`. `dh_os` and `dh_ss` replace its second-order factors: `%dh_ss 0`
together with a larger `dh_os` gives a scaled-opposite-spin (SOS) variant. The `RS-`
functionals have $\mu=0.7$ bohr$^{-1}$. Any other
hybrid with a second-order part can be written out:

```
%functional custom
%xc 0.53*HF+0.47*B88,0.73*LYP
%dh_os 0.27
%dh_ss 0.27
```

## Keywords used

`functional`, `xc`, `dh_os`, `dh_ss`, `dh_mu`, `dh_laplace`, `laplace_tol`, `grid_level`, `kernel_grid_level`, and those of
[EE-ADC(2)](adc2.md): `nroots`, `adc_spin`, `adc_convergence`, `adc_convergence_r`,
`adc_max_cycle`, `df`, `cd`, `fc`, `symmetry`, `dipole`, `task gradient` and
`task geomopt` with `grad_root`, and `polar` with `polar_freq`, `polar_damping`,
`polar_states`, `polar_static`, `polar_step`.

## Example

```{literalinclude} ../examples/water_dh_adc2.inp
```

Relaxed dipole moments of the ground state and of the second singlet:

```{literalinclude} ../examples/water_dh_dipole.inp
```

Optimisation of the ground state (`grad_root 1` for the first singlet):

```{literalinclude} ../examples/water_dh_opt.inp
```

Static and dynamic polarisabilities of the ground state and of the first singlet:

```{literalinclude} ../examples/water_dh_polar.inp
```

A range-separated SOS functional with the $O(N^4)$ algorithm:

```{literalinclude} ../examples/water_rs_dh_laplace.inp
```

Gradient and relaxed dipole moment of its first singlet:

```{literalinclude} ../examples/water_rs_dh_laplace_grad.inp
```

and polarisabilities with it:

```{literalinclude} ../examples/water_rs_dh_laplace_polar.inp
```

Gradient and relaxed dipole moment of the OH radical with spin–orbit coupling:

```{literalinclude} ../examples/oh_x2camf_dh_grad.inp
```

## Accuracy checks

X2CAMF double hybrids: gradients agree with finite differences to $10^{-8}\ E_h$/bohr (HCl, OH,
NH₂, SH and triplet O₂ with B2PLYP or PBE-QIDH, RI). Without spin–orbit coupling
(`x2c_type sf1e`) energies and gradients agree with the RKS code to $10^{-10}$. Turning the OH
radical from $z$ to $x$ changes the energy by less than $10^{-9}\ E_h$.

Total energies (ground state plus third excitation) of water in aug-cc-pVDZ agree with
the reference values distributed with MRCC to $3\times10^{-6}\,E_h$ for DSD-PBEP86 singlets
and triplets, its SOS variant, and a spin-scaled B2PLYP; the programs use different
integration grids.

With RS-PBE-P86 the ground state of water agrees to $10^{-8}\ E_h$ and the third triplet to
$5\times10^{-7}\ E_h$. The third singlet lies 0.5 meV higher than MRCC's (also with the SOS
variant). The cause is the exchange–correlation kernel of closed-shell singlets: in bagh it is
the exact second derivative of the short-range functional (checked against numerical derivatives),
in MRCC half of the cross terms from the local scaling is missing; leaving them out here
too reduces the difference to below $10^{-6}\ E_h$. Libxc's functional `LDA_C_PMGB06` was not
used: it is right for equal spin densities only, which would shift triplets.

The $O(N^4)$ algorithm agrees with the $O(N^5)$ one to $10^{-9}\ E_h$ in energies and
oscillator strengths with `laplace_tol 1e-7`, and to $10^{-7}\ E_h$ with the default. Its
gradients agree to $5\times10^{-9}\ E_h$/bohr and its dipole moments to $10^{-8}$ a.u. with
`laplace_tol 1e-7`. Its polarisabilities (ground and excited states, static, dynamic and
damped, water, HNO and ammonia in small basis sets) agree to $10^{-7}$ of the largest element
with `laplace_tol 1e-7`, and to about $10^{-5}$ with the default.

Relaxed dipole moments of both states agree with numerical derivatives of the energies in
a field to better than $10^{-7}$ a.u. for LDA, GGA and meta-GGA double hybrids, singlets and
triplets. Static polarisabilities agree with second derivatives of the energies to
$5\times10^{-5}$ a.u., and the response with a sum over all states of the double-hybrid matrix
to $10^{-9}$. Nuclear gradients agree with finite differences to $2\times10^{-7}\ E_h$/bohr, and
without second-order terms with pyscf's Kohn–Sham gradient (with grid response) to
$2\times10^{-9}$. Functionals with P86 are an exception, see below.

## Cost and practical advice

- The cost is that of EE-ADC(2) (see [there](adc2.md)) plus one evaluation of
  $(ia|f_\mathrm{xc}|jb)$, $O(o^2v^2N_\mathrm{grid})$, and its $(ov)^2$ storage. The
  kernel therefore has its own, smaller grid: `kernel_grid_level` (default 3) instead of
  `grid_level` (default 5, for the SCF). For the lowest singlet and triplet of benzene
  (cc-pVDZ) this changes the excitation energy by less than $10^{-5}$ eV and takes a third
  of the time.
- `dh_laplace` pays from about 100 basis functions on and always saves memory. One singlet
  of a chain of water molecules (cc-pVDZ, 96 and 192 basis functions, RI, 8 threads, time and
  peak memory of the ADC(2) step; the gradient with its orbital response and derivative
  integrals):

  | Molecules | Energy, $O(N^5)$ | Energy, $O(N^4)$ | Gradient, $O(N^5)$ | Gradient, $O(N^4)$ |
  |---|---|---|---|---|
  | 4 | 4 s, 125 MB | 3 s, 51 MB | 10 s, 344 MB | 8 s, 99 MB |
  | 8 | 104 s, 1.8 GB | 19 s, 0.36 GB | 130 s, 4.8 GB | 58 s, 0.79 GB |

  The largest part of the $O(N^4)$ energy is the exchange–correlation kernel on the grid,
  evaluated once per new direction of the root search.

  Excitation energy and polarisabilities of the ground state and of this state at two
  frequencies (`polar all`, `polar_freq 0, 0.05`, `polar_static isr`), same system:

  | Molecules | $O(N^5)$ | $O(N^4)$ |
  |---|---|---|
  | 4 | 8 s, 0.39 GB | 11 s, 0.10 GB |
  | 8 | 166 s, 5.9 GB | 74 s, 0.75 GB |

  More frequencies add little: all share one set of trial vectors. The relaxed static limit
  uses the $O(N^4)$ dipole moments.
- With `dh_laplace` the root of a dipole or gradient run is converged to a residual of
  $10^{-7}$ even if `adc_convergence_r` is larger, since errors of the vector enter the
  densities linearly.

- Relaxed dipole moments add the densities of two states and two sets of Z-vector equations
  (benzene cc-pVDZ, RI, 8 threads: 27 s, against 16 s for the energies alone).
- `polar` costs little more than the energies with `polar_static isr` (benzene cc-pVDZ, RI,
  ground state and one singlet: 23 s). The relaxed static limit (the default) adds 13 SCF and
  relaxed-dipole calculations: 8.5 minutes for the same run.
- Prefer `DF` for anything but small molecules.
- `P86` correlation (PBE-P86, DSD-PBEP86) contains the Perdew–Zunger local functional (PZ81).
  With its published, rounded parameters the energy per electron jumps by $3\times10^{-5}\ E_h$
  at $r_s=1$, and the potential too. The energy as computed is then not strictly
  differentiable: analytic derivatives and finite differences differ by about $10^{-5}$
  $E_h$/bohr (gradients), $3\times10^{-6}$ a.u. (dipole moments) and $10^{-3}$ a.u.
  (polarisabilities). This does not matter for geometries. For consistent
  derivatives use `! PBE-P86-SMOOTH`, the same functional with the parameters without the
  jump (libxc's `PZ_MOD`). It is not the published functional: name it when reporting
  results, and do not mix the two in energy differences. A small step in the
  kernel remains, so second derivatives of excited-state energies still scatter slightly
  (water, $\alpha=21$ a.u.: $5\times10^{-4}$). The analytic dipole moments and relaxed polarisabilities of `PBE-P86` itself are hardly affected (water: $4\times10^{-5}$ a.u.).
  Excitation energies change by less than 0.1 meV and total energies by $10^{-4}\ E_h$ (water
  and formaldehyde, aug-cc-pVDZ), and gradients agree with finite differences to
  $5\times10^{-7}\ E_h$/bohr.
- `P86VWN` is not a substitute: it is another functional for triplets. PZ81 interpolates
  between the unpolarised and the fully polarised electron gas, VWN has a fitted spin stiffness,
  and the correlation kernel of triplets is 11 to 20 % smaller. In formaldehyde
  (aug-cc-pVDZ) triplets are 5 to 38 meV lower than with `P86`, singlets 2 to 3 meV higher.
  Programs differ in which one they call P86; bagh follows MRCC (PZ81).
- Gradients need little more time than relaxed dipole moments (benzene cc-pVDZ, RI: 26 s).
  The integration grid moves with the atoms but does not turn with the molecule, so energies
  and gradients depend slightly on its orientation (HNO: $5\times10^{-7}\ E_h$/bohr), as with
  every grid of this kind.

- X2CAMF, open shells: the multicollinear functional is evaluated for many spin directions at
  every grid point, and this dominates the time for small molecules (OH gradient, cc-pVDZ,
  `grid_level 3`, 3 threads: 29 s).

## Limitations

- X2CAMF spinors: `MP2` only (ground states), without `symmetry`, `fno`, `dh_laplace` and range
  separation. The cost of the second-order part is that of [MP2](mp2.md), $O(N^5)$.
- No long-range-corrected functionals with $1/r$ in the second-order terms (ωB2PLYP,
  LC-PBE-P86, ...), no non-local or dispersion terms. Excited states: closed
  shells (RKS), scalar Hamiltonians.
- Dipole moments: the ground state and one excited state (`grad_root`) per run; such a run
  prints no oscillator strengths.
- `dh_laplace`: SOS functionals ($c_\mathrm{SS}=0$) with `df` or `cd`; energies, oscillator
  strengths, dipole moments, gradients and polarisabilities. Symmetry is not used
  to save time. All roots, and for polarisabilities the energy of the highest root plus the
  highest frequency, must lie below twice the HOMO–LUMO gap.
- No core excitations (`cvs`), frozen natural orbitals (`fno`) or `adc_tdm_t2`.
- `EE-ADC(2)` is the only method that accepts the RKS reference, `MP2` the only one for
  X2CAMF spinors.
