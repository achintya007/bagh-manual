# Troubleshooting

<!-- One entry per error message a user can see: the message, what it means, what
to do. -->

## "bagh: command not found"

The `bin` directory of the package is not on the `PATH`. Add it as described in
[Installation](installation.md#installing) and open a new terminal.

## "Bagh needs a processor with AVX2 ..."

The processor is older than Intel Haswell (2013) or AMD Zen, or it is a virtual machine
that hides AVX2. Run BAGH on a newer machine; on a cluster, choose a newer node type.

## "version `GLIBC_2.17' not found"

The Linux system is older than BAGH supports (see [Installation](installation.md#requirements)).

## "MemoryError: requested ... MB, available ... MB"

The calculation needs more memory than `max_memory`. Increase `max_memory`, or set
a lower `incore_level` (see [Run settings](run_settings.md)).

## "multiplicity ... needs an open-shell reference"

RHF is for closed shells. Add `! UHF` or `! ROHF` for a molecule with unpaired electrons
(see [UHF and ROHF](references.md)).

## "functional, xc, dh_os, dh_ss and dh_mu belong to the Kohn-Sham reference ..."

Add `! RKS`, or put the name of the functional on the `!` line (`! PBE-P86`; with `! X2CAMF`
the Kohn–Sham spinors); see
[double hybrids](methods/double_hybrids.md). "... is not available with a Kohn-Sham
reference" means that the keyword named has no double-hybrid version.

## "xc = ...: libxc's range-separated and non-local functionals are not available"

Write the functional as a global one (`%xc 0.5*HF+0.5*PBE,0.75*P86`) and give the range
separation with `dh_mu`. "dh_mu needs a functional and a coefficient of HF ..." means that `xc`
has no exact exchange or no DFT part.

## "... roots lie below the lowest 2h1p / 1h2p energy"

SOS-IP-ADC(2) and SOS-EA-ADC(2) find only roots below the lowest energy of their doubles, where
the Laplace transform of the denominators exists; the others are left out. Use IP-ADC(2) or
EA-ADC(2) for higher roots.

## "dh_laplace ..."

The $O(N^4)$ algorithm needs a functional without same-spin terms (`%dh_ss 0`, or
`! RS-PBE-P86-SOS`) and `df true` or `cd true`. "a root starts at ... not below the lowest double
excitation": the Laplace transform exists only below twice the HOMO–LUMO gap. Ask for fewer
roots or set `%dh_laplace false`. "the response at ... is not below the lowest double
excitation" is the same limit for polarisabilities, where the frequency adds to the energy
of the highest root: lower `polar_freq` or `nroots`.
"laplace_tol ... cannot be reached" has the same cause: loosen `laplace_tol`.

## "... with a ROHF reference: not available for correlated methods ..."

Symmetry, frozen natural orbitals and polarisabilities assume Hartree–Fock spin orbitals
($f_{ia}=0$), which ROHF orbitals are not. Use `! UHF`.

## "electric fields (efield, task finite_field) lower the symmetry; use `symmetry none`"

A homogeneous field keeps only the symmetry elements that leave its direction
unchanged, and fields are not combined with symmetry yet. Set `symmetry none` (see
[Finite electric fields](properties.md)).

## "nuclear gradients in an electric field (efield) are not available"

`efield` works with `task energy` and `task finite_field` only.

## "frozen natural orbitals (fno) are available for energies only ..." / "... energies and polarisabilities only ..."

FNO / FNS cannot be combined with gradients, geometry optimisation, dipole moments or
finite fields yet. Run the property without the `FNO-` / `FNS-`
prefix and with `fno none` (see [Frozen natural orbitals](fno.md)).

## "fno perturbed (FNO++ / FNS++) is for linear response ..."

FNO++ / FNS++ natural virtuals come from the response to the dipole, so they need
`polar ground` (and `polar_freq`) with CCSD or CC3. For an energy, use `FNO-` / `FNS-`.

## "nvir_act = N, but there are only M virtual orbitals"

`nvir_act` counts virtual orbitals (spinors for DHF and X2CAMF) after frozen core; give
at most M, or use `povo` / `fnothresh`.

## "the density for the natural orbitals couples virtuals of different symmetry ..."

The MP2 density (or, for state-specific FNO, the averaged density of a degenerate set
of states) should not mix irreps. This happens only when the SCF solution breaks the
symmetry, or when two states that are degenerate by symmetry differ in energy by more
than 1e-5 Eh because they are poorly converged (tighten `adc_convergence_r`). Use
`symmetry none`.

## "fno_state_density cis(d) is for excitations (EE) ..." / "... pp-tda(d) is for double electron attachment (DEA) ..."

The state density must come from a method of the target's sector: `adc2` works for EE,
EA and DEA, `cis(d)` only for EE and `pp-tda(d)` only for DEA (see
[Frozen natural orbitals](fno.md#excited-states-state-specific-fno-fns)).

## "fno_states: state K, but ... has only M states"

`fno_states` numbers the states of the low-level method in all virtuals, from 1 to
`nroots`. Raise `nroots` or choose lower states.

## WARNING: "SS-FNO state K: best overlap of the target states with the ... state is ..."

The overlap is below 0.5: no root of the target in the truncated space looks like the
low-level state the space was built for. The state changes character between the two
methods, or it lies above the roots solved. Raise `fno_ss_extra` (more roots per space) or keep more virtuals.

## "polar_static relaxed: ..."

The orbital-relaxed static limit follows every state through small electric fields
([Properties](properties.md)). "root ... cannot be followed in the field": the field mixes the
state with one close by, so its static polarisability is large and strongly field dependent.
Use a smaller `polar_step` or more `nroots`; `polar_static isr` leaves the relaxation out. "the
degenerate set ... is not complete" or "was not found again": raise `nroots`. "EE-ADC(2) with
RHF or RKS": other methods and references have the response only.

## Finite-field dipoles or polarisabilities look noisy

The derivatives divide energy errors by the step $h$ (dipole) or $h^2$
(polarisability). Tighten `scf_conv` (e.g. `1e-12`) and the method's convergence
keywords, and keep `ff_step` near its default 0.002 a.u.; for X2CAMF and DHF do not
go below about $10^{-3}$ a.u. (see [Finite electric fields](properties.md)).
