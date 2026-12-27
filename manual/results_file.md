# Results file

Every run writes `<job>.results.json` next to the input. Read this file from
scripts instead of parsing the text output, whose layout may change.

```text
{
  "schema_version": 1,
  "program": "bagh",
  "input":   {"method": "MP2", "basis": "cc-pvdz", "df": false},
  "scf":     {"reference": "RHF", "energy": -75.98979, "natm": 3, "nao": 24, ...},
  "results": [
    {"method": "MP2", "backend": "cpp",
     "energies": {"e_corr_os": ..., "e_corr_ss": ..., "e_corr": ..., "e_total": ...},
     "metadata": {"incore_level": 5, "batch_size": 5, "n_batches": 1,
                  "peak_memory_mb": 0.07, "wall_time_s": 0.02}}
  ]
}
```

With density fitting, `scf.auxiliary_basis` records the auxiliary basis per
element for the SCF (`scf`) and the correlated method (`correlation`), how each
was chosen (`input`, `matching`, `fallback`, `generated`) and the number of
auxiliary functions (`naux`).

`files` lists the files written for visualisation (Molden, cube; see
[Visualising orbitals](visualisation.md)) and, for geometry optimisations, the
trajectory `<job>.opt.xyz`.

`input.task` is `energy`, `gradient`, `geomopt` or `finite_field`; `input.efield` the
field of keyword `efield` (a.u.). With `task gradient` (and for the
last cycle of `task geomopt`) each result has `gradient`: the nuclear gradient
$dE/dR$ in hartree/bohr, one `[x, y, z]` row per atom in input order (in the
input frame, also with `symmetry`). With `dipole` each result has `properties`:
`dipole` (HF) or `dipole_unrelaxed` / `dipole_relaxed`, `[x, y, z]` in $e a_0$
(see [Properties](properties.md)). With `polar` an EE-ADC(2) result has
`polarizabilities`, one entry per state: `state` (`"ground"` or the root number),
`energy` (excited states, Eh), `frequencies` (Eh), `damping` (Eh), `alpha`
(`[frequency][3][3]`, a.u.), `alpha_imag` (with damping), and `degenerate_roots` when
averaged over a degenerate set. With the orbital-relaxed static limit (`polar_static`)
there are also `alpha_isr` (the response without it), `alpha_isr_static` and
`alpha_relaxed_static` (both `[3][3]`, $\omega=0$): `alpha` = `alpha_isr` +
`alpha_relaxed_static` − `alpha_isr_static`. A geometry optimisation adds

```text
"optimization": {"converged": true, "cycles": 5, "convergence": "normal",
                 "energies": [...], "max_gradient": [...],
                 "final_geometry_angstrom": [["O", x, y, z], ...]}
```

with `scf` and `results` those of the final geometry.

`task finite_field` adds

```text
"finite_field": {"property": "both", "points": 5, "step": 0.002, "relaxed": true,
                 "field0": [0, 0, 0],
                 "energies": [{"displacement": "x+h", "field": [0.002, 0, 0],
                               "energy": ...}, ...],
                 "dipole": [x, y, z], "polarizability": [[...], [...], [...]]}
```

(dipole in $e a_0$, polarisability in a.u.), with `scf` and `results` those of the
calculation at `field0`.

Energies are in hartree. `schema_version` changes only when existing fields
change meaning or are removed.
