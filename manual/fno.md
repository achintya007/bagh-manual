# Frozen natural orbitals (FNO / FNS)

Most of the cost of a correlated calculation grows steeply with the number of virtual
orbitals. Frozen natural orbitals keep only the virtuals that matter: the virtual space
is rotated to the natural orbitals of the MP2 ground-state density, the weakly occupied
ones are dropped, and the method runs in the smaller space. An MP2 correction puts back
most of what the dropped virtuals contributed.

For a spinor reference (DHF, X2CAMF) the same procedure gives frozen natural spinors
(FNS). BAGH chooses the name from the reference; `FNO-` and `FNS-` are interchangeable.

```{literalinclude} examples/water_fno_ccsd_t.inp
:language: text
```

## How it works

1. MP2 in all virtuals gives the correlation energy E(MP2, all) and the
   virtual-virtual density P_ab.
2. P is diagonalised. Its eigenvectors are the natural virtuals and its eigenvalues
   their occupations.
3. The natural virtuals with the largest occupations are kept (see below). They are
   rotated among themselves so that the Fock matrix is diagonal (semicanonical), which
   gives them orbital energies.
4. The method runs with these virtuals, which gives E(method, kept).
5. Correction: E_corr = E(method, kept) + [E(MP2, all) − E(MP2, kept)].

Any correlated method can be used: MP2, CCSD, CCSD(T), CC3, CCSDT, qUCCSD, and the
ADC(2), EOM-CCSD, EOM-CCSDT and EE-qUCCSD excited states, and the LR-CCSD and LR-CC3
polarisabilities (best with FNO++, below). Write the prefix before the
method (`! FNO-CCSD(T)`, `! FNS-EE-EOM-CCSD`) or set `fno ground`. Every reference,
integral kind (exact, RI, Cholesky) and incore level works. RI and Cholesky factors are
built only once per job.

For excited-state methods the ground-state correlation energy is corrected. The
excitation, ionisation and attachment energies are those of the kept space. This includes
the ionisation methods IP-ADC(2), IP- and DIP-EOM-CCSD and IP- and DIP-EOM-CCSDT
(`! FNS-DIP-EOM-CCSD`), and [Fock-space CC and STEOM-CC](methods/fscc.md) in every sector
(`! FNO-EE-STEOM-CCSD`), with or without symmetry.

## Choosing the kept virtuals

The first of these rules that is set is used:

| Keyword | Keeps |
|---|---|
| `nvir_act N` | N natural virtuals |
| `povo X` | X % of the virtual orbitals |
| `pct_occ f` | the fewest natural virtuals whose occupations add up to at least the fraction f (0–1) of the total |
| `fnothresh t` (default 1e-5) | the natural virtuals with occupation above t |

A degenerate set is never split: a Kramers pair (spinors), or a π set of a linear
molecule. If the rule would cut through such a set, the whole set is kept, and the
output says so. The occupations are equal within the relative tolerance
`fno_degen_tol`.

With `fnothresh 0` (or `povo 100`) every virtual is kept, and the result equals the
calculation without FNO.

## Symmetry

FNO works with `symmetry auto`. Each natural virtual belongs to one irrep (or one m_j
block for spinors), so the method's symmetry kernels run in the truncated space. The
output lists how many natural virtuals are kept and dropped in each irrep. The kept
virtuals and the energies are the same as with `symmetry none`.

## Output and results file

The FNO section prints the MP2 energy in all virtuals, the rule, how many virtuals are
kept and dropped, the smallest kept and the largest dropped occupation. With
`printlevel 3` it also prints every occupation. The method's results then show:

| Energy (results file key) | Meaning |
|---|---|
| `e_corr_truncated` | correlation energy of the method in the kept virtuals |
| `e_fno_correction` | E(MP2, all) − E(MP2, kept) (0 with `fno_correction none`) |
| `e_corr`, `e_total` | corrected correlation and total energies |

The `metadata.fno` entry of the results file has the rule, the numbers of kept and
total virtuals, both MP2 energies and all natural occupations.

## Polarisabilities: FNO++ / FNS++

The MP2 ground-state density favours virtuals that correlate the ground state. A
polarisability also needs the diffuse virtuals that the dipole operator reaches, and
ground-state FNO drops many of them. Perturbation-aware natural orbitals (FNO++, Kumar
and Crawford, J. Phys. Chem. A 121, 708 (2017)) use a different density. It is the
virtual-virtual density of the MP2 first-order response to the dipole, at the
frequencies `polar_freq`, averaged over x, y and z. The rest works as described above.

Write `FNO++-` or `FNS++-` before CCSD or CC3 (the BAGH 0.x name `FNOPP-` also works), or
set `fno perturbed`. Set `polar ground` too:

```{literalinclude} examples/water_fnopp_lr_ccsd.inp
:language: text
```

For water in aug-cc-pVDZ with 20 of 37 virtuals, LR-CCSD α_xx at 0.0773 Eh is 13.71 a.u.
with FNO++ and 9.28 a.u. with FNO. The value with all virtuals is 13.53 a.u.

- The polarisabilities are those of the kept space; no correction is added to them. The
  energy gets the MP2 correction as in the ground mode.
- `fno_add_ground true` adds the MP2 ground-state density to the response density.
- Every reference, integral kind, incore level and `symmetry auto` work. The response
  density is totally symmetric, so the symmetry kernels run in the kept space.
- Ground-state FNO (`FNO-CCSD` with `polar`) also runs, but needs many more virtuals for
  the same accuracy.

## Excited states: state-specific FNO / FNS

Ground-state natural virtuals are chosen for the ground state. An excited, attached or
doubly attached state needs other virtuals, often more diffuse ones. State-specific
natural orbitals (SS-FNO / SS-FNS) give every state its own truncated space, built
from that state's density. Write `SS-FNO-` or `SS-FNS-` before the method, or set
`fno state_specific`:

```{literalinclude} examples/water_ssfno_ee_eom_ccsd.inp
:language: text
```

1. A cheap low-level method of the same sector runs in all virtuals (keyword
   `fno_state_density`):

   | Sector | `adc2` (default) | other choices |
   |---|---|---|
   | EE | EE-ADC(2) (RHF: singlets or triplets, as the target) | `cis(d)`: CIS vector and CIS(D) doubles |
   | EA | EA-ADC(2) | |
   | DEA | DEA-ADC(2) | `pp-tda(d)`: pp-TDA vector and first-order 3p1h doubles |

   The virtual-virtual density of each state comes from its singles and doubles. The
   doubles are rebuilt in batches of occupied orbitals, so they are never stored whole.
   RI and Cholesky integrals work, as do every reference and incore level.
2. Each state's density, plus the MP2 ground-state density (`fno_add_ground`, default
   on), gives the natural virtuals of that state. They are truncated with the rules
   above (`fnothresh` 1e-5 by default).
3. The target method runs in that space with `nroots + fno_ss_extra` roots (default 2
   extra). The root reported is the one whose singles overlap most with the low-level
   state, transformed into the kept space. The overlap is printed. Below 0.5 a warning
   is printed: the state may have changed character.
4. Correction: ω = ω(target, kept) + [ω(low, all) − ω(low, kept)], where the low-level
   state in the kept space is found by the same overlap. With the target's own low-level
   method (`SS-FNO-EE-ADC(2)`) the result equals the canonical one for any truncation.
   `fno_correction none` turns the state correction off. The ground-state energy gets
   the MP2 correction of the first space.

States of one degenerate set (energies within 1e-5 Eh: spatial degeneracy, spin–orbit
multiplets, Kramers pairs) share one space built from their averaged density. This
keeps the space symmetric, so `symmetry auto` works and gives the same states as
`symmetry none`. `fno_states` (`1-3`, `2,4`; default all) chooses which of the `nroots`
states are computed.

The sectors are EE (EE-ADC(2), EE-EOM-CCSD, EE-qUCCSD, EE-EOM-CCSDT), EA (EA-ADC(2),
EA-EOM-CCSD, EA-EOM-CCSDT) and DEA (DEA-ADC(2), DEA-EOM-CCSD, DEA-EOM-CCSDT). Targets that
run RHF in spin orbitals (EE- and EA-EOM-CCSDT, everything DEA) are handled: their
singlets and triplets, or their spin-orbital pairs, are matched the same way.

For water in aug-cc-pVDZ with 50 % of the virtuals (18 of 37) kept, the two lowest
EE-EOM-CCSD singlets come out at 6.397 and 8.174 eV with SS-FNO. The values with all
virtuals are 6.417 and 8.181 eV.

A summary table after the spaces lists each state: kept virtuals, matched root, overlap,
the energy in the kept space, the correction and the corrected energy. In the results
file each state carries `energy_truncated`, `fno_correction`, `fno_n_kept`,
`fno_overlap`, `fno_low_full` and `fno_low_truncated`. `metadata.fno.state_density`
names the low-level method.

## Not available yet

FNO cannot be combined with gradients, geometry optimisation, dipole moments or finite
fields. Natural orbitals of a CCSD density are not available. State-specific spaces are
not available for IP / DIP or CVS states, and there is no state-averaged FNO (one space
for all states).

## Keywords

`fno`, `fno_density`, `fno_correction`, `fno_add_ground`, `fno_state_density`,
`fno_states`, `fno_ss_extra`, `fnothresh`, `pct_occ`, `povo`, `nvir_act`, `fno_degen_tol`; see [Keywords](input/keywords.md).
