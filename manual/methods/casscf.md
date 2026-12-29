# CASSCF

## What it computes

Complete active space self-consistent field: a full configuration interaction of `nelecas`
electrons in `ncas` active orbitals, with all orbitals optimised for it. Use it when one
determinant is not enough: stretched bonds, biradicals, open d and f shells, and as the first
step for several states of similar energy. It contains little dynamic correlation, so energy
differences are usually qualitative.

- RHF and ROHF: spatial orbitals, states of a given multiplicity and irrep.
- X2CAMF: two-component spinors. Spin–orbit coupling enters the orbitals and the
  configuration interaction on the same footing, and the states are fine-structure levels.

One state or an average over several is optimised. Energies only.

## Theory and references

The energy $E = \sum_I w_I \langle I|\hat H|I\rangle$ is minimised over the orbital rotations
$\mathbf C \to \mathbf C\,e^{\boldsymbol\kappa}$ and the CI vectors. In each macro-iteration
the CI problem is solved for the current orbitals. The orbital step uses a second-order model:
integrals with two or more active indices are treated exactly, the rest through Fock matrices.
What the model leaves out, the response of the CI vectors and of the core Fock matrix, is
learned from earlier gradients (L-BFGS).

With `cas_optimizer superci_pt` the orbital step is that of the perturbative super-CI method:
first order in the Dyall Hamiltonian, with ionisation and attachment energies of the active
space as active orbital energies. It needs no Hessian, only Fock matrices, and is accelerated by
DIIS. The rotations solve the first-order equations,

$$
\kappa_{at} = -\sum_\lambda C^*_{t\lambda}\,
\frac{(\mathbf C^\dagger \mathbf G)^*_{\lambda a}}{\epsilon_\lambda - f_{aa}},
\qquad \mathbf K \mathbf C = \boldsymbol\gamma\,\mathbf C\,\boldsymbol\epsilon,
\qquad \mathbf C^\dagger \boldsymbol\gamma\,\mathbf C = \mathbf 1 ,
$$

without the further factor $\boldsymbol\gamma$ (inactive–active: $\mathbf 1 -
\boldsymbol\gamma$) of eqs. 25 and 26 of Guo and Dutta, which makes the steps small for weakly
occupied (nearly full) active orbitals. The converged energy is the same. The DIIS coefficients
are real, so Kramers pairs stay degenerate.

Spinors are Kramers restricted by default (`cas_kramers`): only rotations that commute with time
reversal are made, $\boldsymbol\kappa = \mathbf T \boldsymbol\kappa^* \mathbf T^\dagger$ with
$T_{pq} = \langle p|\hat K q\rangle$. For an odd number of electrons one state then has the same
energy as the average over its Kramers pair. With `cas_kramers false` the spinors of a single state
of a pair can polarise; the energy is lower and the pair is no longer degenerate.

The two-electron integrals are density fitted (`RI`, with the JK-fitting basis `jkbasis`) or
Cholesky decomposed (`CD`), blocked by symmetry.

- H.-J. Werner and P. J. Knowles, *J. Chem. Phys.* **82**, 5053 (1985).
- P. J. Knowles and H.-J. Werner, *Chem. Phys. Lett.* **115**, 259 (1985).
- Super-CI-PT: C. Kollmar, K. Sivalingam, B. Helmich-Paris, C. Angeli and F. Neese,
  *J. Comput. Chem.* **40**, 1463 (2019); with spinors: Y. Guo and A. K. Dutta,
  *J. Chem. Theory Comput.* **22**, 7154 (2026).

## Supported cases

<!-- GENERATED:method:CASSCF -->
|  |  |
|---|---|
| References | RHF, ROHF, X2CAMF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>ROHF: nonrel, sfx2c1e<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e |
| Integrals | RHF: ri, cd<br>ROHF: ri, cd<br>X2CAMF: ri, cd |
| Incore levels | 5 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel<br>RHF: ri, cd<br>ROHF: ri, cd<br>X2CAMF: ri, cd<br>(others: symmetry-adapted orbitals, C1) |
<!-- END GENERATED -->

## Keywords used

All keywords of the group *CASSCF* in [Keywords](../input/keywords.md), and `jkbasis`,
`cd_threshold`, `symmetry` and `maxcore`.

### The active space

By default the inactive orbitals are the lowest ones and the active orbitals come next in
energy. The virtual orbitals are first made canonical in the field of the inactive electrons
only, which makes the lowest ones valence-like (`cas_guess mvo`). To choose yourself:

- `cas_irreps` with `symmetry auto`: active orbitals per irrep, e.g. `Ag 1 B1u 1 B2g 1`.
- `cas_active`: numbers in the orbital table of the SCF.

### The starting orbitals

They come from the SCF of the molecule. Two other starts are possible:

- **An ion** (`cas_guess_charge`): the SCF is that of the molecule with another charge, best a
  closed shell with the inactive orbitals filled. For $\mathrm{Nd}^{3+}$ ($4f^3$) use
  `cas_guess_charge 6`: with `cas_guess mvo` the $4f$ spinors are then the active ones. A highly
  charged ion with ligands has no useful converged SCF, because electrons move from the ligands
  to the metal; `cas_guess_cycles 1` stops after the first iteration, before that happens. The
  SCF energy in the output is that of the ion. Spatial orbitals with symmetry also need
  `cas_states`.
- **An earlier CASSCF** (`cas_guess_file name.casscf.npz`): every CASSCF, also one that did not
  converge, writes its inactive and active orbitals to `<job>.casscf.npz`. The basis set and the
  geometry may differ, e.g. along a potential curve or to enlarge the basis, and orbitals of an
  RHF or ROHF calculation can start an X2CAMF one. The numbers of inactive and active orbitals
  and the orientation of the molecule must be the same.

The [last example](#a-lanthanide-complex) uses the first of these.

```{warning}
CASSCF has many local minima. If an active orbital is not the one you want, the calculation
usually still converges, to a higher solution. Look at the active natural orbitals in the
output: occupations very close to 2 or 0 (spinors: 1 or 0) point to a badly chosen active
space, and BAGH warns about them. With `symmetry auto` the number of active orbitals per irrep
is fixed by the starting orbitals, so try other `cas_irreps`: for water with 4 electrons in 4
orbitals (6-31G) the default is 37 mEh above `cas_irreps A1 2 B2 2`. With `symmetry none` the energy can be
lower than with symmetry, because the orbitals may mix the irreps.
```

### The optimiser

`second_order` (default) needs the fewest macro-iterations. `superci_pt` needs more, but each
one is cheaper, and it is often faster in total for spinors without symmetry. Both converge to
the same energy when they find the same minimum; with a difficult active space they need not.

### The states

- RHF, ROHF: `cas_states singlet A1 2, triplet B1` averages three states. The weights
  are equal unless `cas_weights` gives them.
- X2CAMF: `cas_nroots` takes the lowest states of any symmetry. `cas_states` picks them by
  symmetry: the projection $M_J$ of the total angular momentum, with g or u, e.g.
  `3/2, 1/2`. Without a sign both $+M_J$ and $-M_J$ are included. In groups without a linear
  axis $M_J$ is defined modulo 2.

With spinors, average over whole multiplets, for example all six states of a $^2P$ atom. BAGH
warns when the average cuts through a degenerate level: the orbitals then lose symmetry.

For open shells with X2CAMF the starting SCF spreads the unpaired electrons evenly over their
Kramers pairs.

## Example

```{literalinclude} ../examples/nitrogen_casscf.inp
:language: text
```

The fine structure of an atom, with spinors:

```{literalinclude} ../examples/chlorine_x2camf_casscf.inp
:language: text
```

### A lanthanide complex

The crystal-field levels of $[\mathrm{Nd(H_2O)_8}]^{3+}$, which Guo and Dutta (reference
above, section 4.5) use to choose basis sets: 3 electrons in the 7 Kramers pairs of the $4f$ shell,
averaged over the 52 states of the $^4I$ term. The starting spinors are those of the closed-shell $6+$ ion after one SCF iteration,
so no spinors have to be chosen or swapped by hand.

```{literalinclude} ../examples/large/neodymium_water_casscf.inp
:language: text
```

Check in the output that the seven starting active pairs lie close together (here $-3.27$ to
$-3.24$ Eh): these are the $4f$ spinors. All states are Kramers doublets, grouped by the $J$ of the
free ion. Energies in cm⁻¹ from the lowest doublet of each group, with the published values (Table
S11 there, dyallv2z/SVP):

| Level | Lowest doublet (Eh) | Splittings |
|---|---|---|
| $^4I_{9/2}$ | −10213.443172 | 58.1, 259.3, 262.0, 309.4 |
| published | −10213.443251 | 58.4, 260.1, 262.5, 309.0 |
| $^4I_{11/2}$ | −10213.434757 | 43.9, 46.2, 93.9, 118.3, 221.0 |
| published | −10213.434833 | 44.3, 45.9, 94.1, 118.2, 220.0 |
| $^4I_{13/2}$ | −10213.426115 | 7.2, 73.6, 79.3, 134.8, 195.5, 234.8 |
| published | −10213.426190 | 7.1, 73.5, 79.4, 134.9, 195.5, 233.7 |
| $^4I_{15/2}$ | −10213.417375 | 58.6, 105.8, 254.8, 269.9, 315.9, 350.2, 478.5 |
| published | −10213.417452 | 59.1, 106.2, 255.9, 271.1, 315.0, 351.6, 480.0 |

The splittings agree within 1.5 cm⁻¹, the total energies within 0.1 mEh. `nucmod gaussian` matters
for the total energy: with point nuclei it is 0.5 Eh lower, and the splittings stay the same. The
run took about one and a half minutes with 8 threads on a Mac and 3.1 GB of memory. No fitting
basis exists for this Nd basis set, so BAGH generates one. The run also writes
`neodymium_water_casscf.casscf.npz`, from which `cas_guess_file` can start a calculation with a
larger basis set.

## Cost and practical advice

The work outside the CI grows as $N^3$ times the number of active orbitals. The number of
determinants limits the active space; without symmetry a spinor CI has
$\binom{2n}{N}$ determinants, many more than the spatial one of the same space. Use
`symmetry auto` whenever the molecule has symmetry.

Memory: the factors stay in memory if they take less than 40 % of `maxcore`, otherwise on disk
and are read once per macro-iteration, with the same result. What must fit are the integrals
with one active index and the Coulomb matrices of the active pairs, which grow as the square
of the active space. BAGH prints the estimate and stops at the start if `maxcore` is too small.
The integral library itself can take several tens of MB more than `maxcore`.
The SCF before it is not limited by `maxcore` in every step: the X2CAMF Hamiltonian of a heavy atom
can need more memory than the CASSCF. Its fitting integrals are freed before the CASSCF starts.

The optimised orbitals are written to `<job>.casscf.molden` (RHF, ROHF).

## Limitations

- No gradients, dipole moments or dynamic correlation (NEVPT2, CASPT2) yet.
- No DHF or UHF reference. No frozen core: every inactive orbital is optimised.
- Exact four-centre integrals are not available, only `RI` and `CD`.
- No restricted active spaces.
