# Fock-space CC and STEOM-CC (EE, DIP, DEA, TEA; DIP with triples)

## What it computes

Excitation energies (`EE-IHFSCCSD`, `EE-STEOM-CCSD`), double ionisation energies
(`DIP-IHFSCCSD`, `DIP-STEOM-CCSD`), double electron attachment energies
(`DEA-IHFSCCSD`, `DEA-STEOM-CCSD`) and triple electron attachment energies
(`TEA-IHFSCCSD`, the same as `TEA-STEOM-CCSD`) from a CCSD ground state and the IP- and EA-EOM-CCSD
states of a few *active* orbitals. Both methods transform the CCSD Hamiltonian
$\bar H = e^{-T} H e^{T}$ a second time, which moves most of the effect of the
2h2p, 3h1p, 3p1h or 4p1h determinants into a small matrix:

| Sector | Matrix over | Active orbitals used |
|---|---|---|
| EE | 1h1p determinants | occupied and virtual |
| DIP | 2h determinants | occupied |
| DEA | 2p determinants | virtual |
| TEA | 3p determinants | virtual |

- **IHFSCCSD** is Fock-space CCSD in the intermediate-Hamiltonian form. Only the columns of
  the *model determinants* (every orbital active) are transformed.
- **STEOM-CCSD** transforms every column, with zero amplitudes for the inactive orbitals. If
  all orbitals are active the two methods are the same.

In the TEA sector both methods give the same matrix. `TEA-EOM-CCSD` leaves the second
transformation out: it diagonalises $\bar H$ in the 3p determinants, needs no active orbitals
and is less accurate, because nothing describes the relaxation and the correlation of the three
added electrons with the others.

The steps are: CCSD; the IP and EA states of the active orbitals; the amplitudes $S$ from
their eigenvectors; the transformed matrix; its eigenvalues.

## Double ionisation with triples

`DIP-IHFSCCSDT` and `DIP-STEOM-CCSDT` use a CCSDT ground state, the IP-EOM-CCSDT states of the
active occupied orbitals and a matrix over the 2h **and** 3h1p determinants. They describe the
three-electron correlation that the CCSD versions miss, at a much higher price: the ground state
scales as the eighth power of the system size.

- With DHF and X2CAMF one run gives singlets, triplets and their spin-orbit components.
- With RHF choose `eom_spin singlet` (the default) or `eom_spin triplet`; a triplet is listed once.
  The ground state and the IP states are computed in spin orbitals, so the time of the CCSDT part
  is not that of a spin-adapted program; the final matrix is solved for one spin only.

- The 4h2p and 5h3p determinants are not in the matrix; the $S_1$, $S_2$ and $S_3$ amplitudes bring
  in their effect. DIP-EOM-CCSDT has the 4h2p determinants in its matrix instead.
- A root is again reported if its weight on the 2h determinants with two active holes is at least
  0.2. States of mainly 3h1p character (satellites) are therefore left out.
- `model wt.` is below one also for good states, because part of the vector is 3h1p.

## Active space

`fs_nacto` and `fs_nactv` give the number of active occupied (highest) and virtual (lowest)
orbitals; `fs_acto` and `fs_act` give them as lists, numbered from 0 over the correlated
orbitals. They count the orbitals of the reference: spinors for DHF and X2CAMF, where a Kramers
pair counts as two, and spatial orbitals for RHF, so `fs_nacto 4` with spinors is `fs_nacto 2`
with RHF. Choose complete shells: the output warns when the active space cuts a degenerate set, which splits multiplets.

Each active orbital gets the IP or EA state that belongs to it (Koopmans order), not simply the
lowest states: satellites are skipped, and correlation may reorder the states. The output lists
the orbital, its Koopmans and EOM-CCSD energies and three weights: of $r_1$ on that orbital
(`own`), of the whole $r_1$ (`r1`) and the share of the active orbitals in $r_1$ (`active`).
An orbital without a dominant state, typical for inner valence orbitals, gives a warning; leave
it out of the active space.

The number of roots is at most the number of model determinants. A root is reported if its
weight on the model determinants (`model wt.`) is at least 0.2. A state with a small weight is
poorly described: enlarge the active space.

## Triple electron attachment

The reference is the closed shell with three electrons fewer than the molecule or atom of
interest, e.g. N$^{3+}$ for the nitrogen atom: give the charge and multiplicity of that closed
shell. The roots are energies relative to the reference, so excitation energies of the target are
differences of roots. Make whole shells active: all six 2p spinors for nitrogen, or the three 2p
orbitals with RHF.

- With DHF and X2CAMF all states with three added electrons follow from one run: quartets,
  doublets and their spin-orbit components. At least three virtual spinors must be active.
- With RHF each run gives one spin: `eom_spin doublet` (default) or `eom_spin quartet`. Doublets
  need two active virtual orbitals, quartets three.

In the list of dominant configurations `6,7,8(t)` and `6,7,8(s)` are the two doublets with one
electron in each of three orbitals: the electrons in the first two are coupled to a triplet or to
a singlet. `6,6,7` has two electrons in orbital 6.

## Spin with an RHF reference

With an RHF reference the equations are spin adapted: `eom_spin singlet` (default) or
`eom_spin triplet` selects the states of the EE, DIP and DEA sectors, and each run gives one of the two.
TEA has doublets and quartets instead (previous section); `eom_spin auto`, the default, is singlet
or, for TEA, doublet. The energies are those of all components of the multiplet: a triplet stands
for three states, a doublet for two, a quartet for four. DIP and DEA singlets include the
determinants with both electrons removed from, or added to, the same orbital.

## Theory and references

The $S$ amplitudes follow from the EOM vectors $R$ of the active states by normalising their
active part to the unit matrix (up to the sign convention of holes). The matrices are

$$ H_\mathrm{IH} = P_1 \bar H P_1 + P_1 \bar H (1-P_1) \{e^{S}\} P, \qquad
G_\mathrm{STEOM} = P_1 \bar H \{e^{S_2}\} P_1, $$

where $P_1$ is the space of all 1h1p (2h, 2p, 3p) determinants and $P$ its model part. With
triples $P_1$ holds the 2h and 3h1p determinants, $S = S_1 + S_2 + S_3$, and STEOM is
$P_1 \{e^{S_2+S_3}\}^{-1} \bar H \{e^{S_2+S_3}\} P_1$, because $S_2$ also acts within $P_1$. BAGH's
matrices are checked against these definitions in the full Fock space of a small system. Cite:

- L. Meissner, *J. Chem. Phys.* **108**, 9227 (1998) (intermediate Hamiltonian);
- Y. Lu, Z. Wang, F. Wang, *J. Chem. Phys.* **156**, 114111 (2022) (IHFSCCSD equations);
- M. Nooijen, R. J. Bartlett, *J. Chem. Phys.* **106**, 6441 (1997) (STEOM-CCSD);
- M. Musiał, R. J. Bartlett, *J. Chem. Phys.* **135**, 044121 (2011) (intermediate Hamiltonian
  for double ionisation);
- Y. Hu, Z. Wang, F. Wang, L. Meissner, *J. Phys. Chem. A* **128**, 8279 (2024) (triple
  electron attachment).

## Supported cases

<!-- GENERATED:method:EE-STEOM-CCSD -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd |
| Incore levels | 5 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->

IHFSCCSD, DIP, DEA and TEA support the same cases. DIP-IHFSCCSDT and DIP-STEOM-CCSDT:

<!-- GENERATED:method:DIP-IHFSCCSDT -->
|  |  |
|---|---|
| References | RHF, DHF, X2CAMF |
| Hamiltonians | RHF: nonrel, sfx2c1e<br>DHF: dirac-coulomb<br>X2CAMF: x2camf, x2camf_sd, x2camf_axr, x2camf_au, x2cmp, sfmp, x2cmp_x1e, dirac_amf, cq_amf, 1e_amf, atm_fock, atm_x2e, 1e, sf1e |
| Integrals | RHF: exact, ri, cd<br>DHF: exact, ri, cd<br>X2CAMF: exact, ri, cd |
| Incore levels | 5, 4 |
| Properties | none yet |
| Analytic gradients | not yet |
| Symmetry | symmetry kernel |
<!-- END GENERATED -->
 The references are closed shells: UHF and
ROHF are refused. Transition moments are not available.

## Keywords used

Active space: [`fs_nacto`, `fs_nactv`, `fs_acto`, `fs_act`](../input/keywords.md). Roots:
`nroots`, `eom_spin` (RHF). IP / EA states and large matrices: `eom_convergence`, `eomconv_r`, `eom_max_cycle`,
`max_space`. Ground state: `cc_convergence`, `cc_convergence_r`, `cc_max_cycle`. Frozen core:
`fc`. Integrals: `DF`, `CD` as for CCSD.

## Example

```{literalinclude} ../examples/water_ee_steom_ccsd.inp
:language: text
```

Triplet double ionisation energies with an RHF reference:

```{literalinclude} ../examples/water_dip_steom_ccsd_triplet.inp
:language: text
```

The nitrogen atom from N$^{3+}$ (the 20 states of 2p$^3$):

```{literalinclude} ../examples/nitrogen_tea_ihfsccsd.inp
:language: text
```

Its doublets ($^2$D and $^2$P) without spin-orbit coupling, from RHF:

```{literalinclude} ../examples/nitrogen_tea_ihfsccsd_doublet.inp
:language: text
```

Double ionisation of water with triples:

```{literalinclude} ../examples/water_dip_ihfsccsdt.inp
:language: text
```

Its triplets from RHF, without spin-orbit coupling:

```{literalinclude} ../examples/water_dip_ihfsccsdt_triplet.inp
:language: text
```

## Symmetry

With `symmetry auto` (or a D2h subgroup) the IP and EA states, the $S$ amplitudes and the final
matrix are blocked by the irreducible representations of the double group (RHF: of the point
group), and each symmetry is solved on its own. `nroots` counts the lowest roots over all symmetries; the `sym` column gives
the symmetry of each state. The active space is chosen as without symmetry.

## Frozen natural orbitals

`! FNO-EE-STEOM-CCSD` (spinors: `FNS-`) or `fno ground` runs the ground state, the IP and EA
states and the final matrix with the most important virtual orbitals only
([FNO](../fno.md)). `fs_nactv` and `fs_act` then count the *kept* virtuals, in the order of
their new orbital energies. The kept virtuals are chosen for the ground state, and the roots get
no correction: check the EE, DEA and TEA sectors, where electrons go into virtual orbitals,
against a looser truncation. The state-specific spaces (`SS-FNO`) are not available here.

```{literalinclude} ../examples/water_fno_ee_steom_ccsd.inp
:language: text
```

## Cost and practical advice

The cost is that of CCSD plus one IP and one EA state per active orbital; the final matrix is
small. Up to 1500 determinants (300 with triples) it is diagonalised as a whole; above that a Davidson solver
follows the states with enough weight on the model determinants. The active-state search falls
back to a wider one, which needs more memory, when an orbital has no clear state of its own.

The number of 3p determinants grows as $v^3/6$ with the number of virtual spinors $v$, and one
product of a TEA matrix with a vector scales as $v^5$. The memory of the dressing is about
$3\,n_\mathrm{act} v^3$ complex numbers. With RHF there are $v(v^2-1)/3$ doublets and
$v(v-1)(v-2)/6$ quartets of $v$ virtual orbitals, half as many as spinors, and the numbers are
real: use it when spin-orbit coupling does not matter.

For DIP with triples the memory beyond that of CCSDT is mostly $S_3$: about
$4\,n_\mathrm{act} o^3 v^2$ numbers for $o$ occupied and $v$ virtual spinors (RHF: spin orbitals,
$n_\mathrm{act}$ with both spins; real instead of complex numbers), while the IP
states are searched and the matrix is prepared. One product of the matrix with a vector scales as
$n_\mathrm{act} o^3 v^3$, less than one iteration of CCSDT. If memory is short,
the triples' copies and the four-virtual integrals go to disk (`incore 4`). Use symmetry
whenever the molecule has any.

Check a result by enlarging the active space, and keep the same active space along a potential
curve or when comparing molecules.
