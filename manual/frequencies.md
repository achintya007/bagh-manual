# Frequencies and IR spectra

BAGH computes harmonic vibrational frequencies, normal modes, infrared (IR) intensities and
thermochemistry (enthalpy, entropy, Gibbs energy) for
**every method with analytic gradients** (the table in
[Gradients and geometry optimisation](gradients.md)), for ground, excited, ionised and
electron-attached states, with every reference and integral kind of the gradient.

| `task` | `!` line | What is computed |
|---|---|---|
| `frequencies` | `FREQ` | frequencies and IR intensities at the input geometry |
| `opt_freq` | `OPT FREQ` | geometry optimisation, then frequencies at the optimised geometry |

```{literalinclude} examples/water_mp2_opt_freq.inp
:language: text
```

Harmonic frequencies have a meaning only at a stationary point **of the same method and basis
set**. Use `OPT FREQ`, best with `geom_conv tight`, or `FREQ` at a geometry optimised that way.
BAGH prints a warning if the largest gradient component is above $4.5\times10^{-4}\ E_h/a_0$. If
the optimisation of `OPT FREQ` does not converge, no frequencies are computed.

## How it works

The Hessian is the central difference of the analytic gradient for displacements of the atoms
by `freq_step` (bohr). The same calculations give the relaxed dipole moment, and its
derivatives give the intensities. The total cost is one gradient calculation for each
displaced geometry: $6N$ of them for $N$ atoms without symmetry.

The mass-weighted Hessian is diagonalised after translations and rotations have been projected
out ($3N-6$ modes, $3N-5$ for a linear molecule). The masses are those of the most abundant
isotopes. The IR intensity of a mode with mass-weighted coordinate $Q$ is

$$
A = \frac{N_A}{12\,\varepsilon_0 c^2}\left|\frac{\partial\boldsymbol\mu}{\partial Q}\right|^2
$$

in km/mol (double-harmonic approximation).

<!-- GENERATED:frequencies-keywords -->
| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `freq_step` | float | `0.005` | Frequencies: displacement of the atoms (bohr) in the central differences of the gradient. |
| `temperature` | str | `298.15` | Thermochemistry (printed with frequencies): temperatures (K), comma-separated, e.g. `298.15, 500`. |
| `pressure` | float | `1.0` | Thermochemistry: pressure (atm). |
| `symmetry_number` | int | `0` | Thermochemistry: rotational symmetry number. 0: from the geometry. |
| `degeneracy` | int | `0` | Thermochemistry: degeneracy of the electronic state. 0: the spin multiplicity of the state (see Frequencies and IR spectra). |
<!-- END GENERATED -->

## Symmetry

With `symmetry auto` (or `SYM` on the `!` line) only the symmetry-unique displacements are
computed, and the others follow from the operations of the point group:

- one atom of every set of equivalent atoms is displaced;
- only along the directions that symmetry does not relate to each other;
- only to one side where an operation turns the displacement round.

For closed-shell ground states all operations of the point group are used, also those of
non-Abelian groups. Open shells, excited, ionised and attached states can be one component of a
degenerate state, so for them BAGH uses only the Abelian group of the orbitals. The same holds
when a group is given by name (`symmetry c2v`).

| Molecule | Point group | Displaced geometries | without symmetry |
|---|---|---|---|
| water | C2v | 8 | 18 |
| ammonia | C3v | 8 | 24 |
| CO₂ | D∞h | 4 | 18 |
| methane | Td | 4 | 30 |
| benzene | D6h | 6 | 72 |

Each displaced geometry also runs in the symmetry that it keeps (C2v, C2, Cs or none), printed
with the energies. The keyword `occupation` cannot be used with frequencies.

## Output

The output has a table with the frequency (cm⁻¹), IR intensity (km/mol), reduced mass (amu) and
force constant (mdyn/Å) of every mode, and the zero-point energy. An **imaginary frequency is
shown as a negative number**: the geometry is a saddle point, not a minimum, along that mode.

The frequencies of the translations and rotations before the projection are printed too. They
should be close to zero (some tens of cm⁻¹); large values mean that the geometry is not
stationary, or that the gradients are not accurate enough.

### Thermochemistry

Every frequency run ends with the thermodynamic functions of the ideal gas in the
rigid-rotor / harmonic-oscillator approximation, at each `temperature` (default 298.15 K; a list
is allowed) and `pressure` (default 1 atm):

```text
%temperature 298.15, 500
%pressure 1.0
```

The translational, rotational, vibrational and electronic contributions to the internal energy
and entropy are printed, then $U$, $H = U + k_BT$, $S$, $G = H - TS$ and the heat capacity $C_V$.
The vibrational energy includes the zero-point energy. The electronic energy is that of the
method, for excited, ionised and attached states that of `grad_root`.

- **Rotational symmetry number**: from the geometry (within 0.01 bohr, also with
  `symmetry none`); set it with `symmetry_number`.
- **Electronic degeneracy**: the multiplicity of the reference; for states of a closed-shell
  reference 2 for ionised and attached states and 1 or 3 for singlets and triplets. States of
  open-shell references and single spin-orbit components count as 1. Low-lying electronic states
  are not included. Set `degeneracy` where this is not right.
- **Imaginary modes** are left out, with a warning.
- **Modes below about 100 cm⁻¹** (hindered rotations, weak complexes) have a harmonic entropy
  that is far too sensitive to the frequency; BAGH prints a note.

### Avogadro and Chemcraft

Two files with the geometry, the normal modes, the frequencies and the IR intensities are
written:

| File | Format |
|---|---|
| `<job>.freq.molden` | Molden format (`[FREQ]`, `[FR-COORD]`, `[FR-NORM-COORD]`, `[INT]`) |
| `<job>.freq.g98` | the layout of a Gaussian 98 frequency output |

- **Avogadro**: File → Open, `<job>.freq.molden`. The vibrations window lists the modes,
  animates them and draws the IR spectrum.
- **Chemcraft**: File → Open, either file.

The files contain no orbitals, so they are written for spinor references (X2CAMF, DHF) too. The
orbitals are in `<job>.molden` (see [Visualising orbitals](visualisation.md)). `<job>.freq.g98`
is written by BAGH and only copies the layout, for programs that do not read vibrations from
Molden files.

The results file has everything, including the Hessian and the dipole derivatives, under
`vibrations` (see [Results file](results_file.md)).

## Accuracy

- The error of the central differences goes with the square of `freq_step`. With the default,
  HF frequencies of small molecules agree with an analytic Hessian to about 0.1 cm⁻¹.
- Excited states can have strongly anharmonic surfaces; halve `freq_step` to check.
- With Cholesky integrals the energy changes slightly when the pivots change with the geometry;
  use `cd_threshold 1e-6` or smaller, or `df true`.
- X2CAMF and SFX2C1e intensities use the dipole operator without picture change, as the
  [dipole moments](properties.md) do.

**Excited states.** The state is `grad_root` at the undisplaced geometry, and the displaced
geometries take the root of the same number. At every displaced geometry BAGH compares the change
of the energy with the gradients; if they disagree, another state (or another SCF solution) was
found, and a warning says not to trust the frequencies. This happens when two states lie close
together. The frequencies of one component of a degenerate state are not well defined.

## Limitations

- Harmonic only; no anharmonic corrections or Raman intensities, no treatment of hindered
  rotations in the thermochemistry.
- Most abundant isotopes only (the Hessian is in the results file for other masses).
- The displaced geometries run one after the other; a stopped run starts from the beginning.
