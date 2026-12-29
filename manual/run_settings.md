# Run settings: memory, disk, threads, output

These settings control *how* a calculation runs, not *what* it computes. They
never change the results beyond about $10^{-10}$ $E_h$ (this is tested).

<!-- GENERATED:run-settings-keywords -->
| Keyword | Type / values | Default | Meaning |
|---|---|---|---|
| `maxcore` | float | `4000` | Memory limit in MB per process. Never exceeded. |
| `incore` | int | `-1` | Incore level (2-5, see Run settings). -1: chosen automatically from `maxcore`. |
| `nthreads` | int | `0` | Number of threads. 0: all cores of the machine. |
| `scratch` | str |  | Scratch directory. Empty: `$BAGH_SCRATCH`, else `./bagh_scratch`. |
| `keep_scratch` | bool | `False` | Keep scratch files after a successful run. |
| `checkpoint` | bool | `False` | Write the checkpoint `<job name>.chk.h5` (coupled-cluster amplitudes, EOM and Fock-space roots) while running. |
| `restart` | bool | `False` | Start from the checkpoint of an earlier run of this job. |
| `printlevel` | int | `2` | Amount of output, 0 (errors only) to 5 (debug dumps). |
| `backend` | `cpp`, `py`, `both` | `cpp` | Implementation to run: `cpp`, `py` (Python reference, development only) or `both` (run both and compare). |
| `job_name` | str | `bagh` | Job name; set from the input file name. |
| `molden` | bool | `True` | Write `<job>.molden` (geometry, basis, SCF orbitals, energies, occupations) for Chemcraft, Avogadro, Jmol, ... RHF only: Molden files cannot hold four-component spinors (use `cube` for DHF). |
| `cube` | str |  | Orbitals to write as cube files: comma-separated numbers as in the orbital table and/or `homo`, `lumo`, `homo-N`, `lumo+N`. RHF: the orbital; DHF: the spinor density |psi|^2 (and see `cube_re_im`). Empty: none. |
| `cube_points` | int | `80` | Grid points per direction in cube files. |
| `cube_re_im` | bool | `False` | DHF: also write real and imaginary parts of the large-component alpha and beta parts of each `cube` spinor, phase fixed so the largest coefficient is real and positive. |
<!-- END GENERATED -->

## Memory (`maxcore`)

The memory, in MB per process, that BAGH may use. BAGH never uses more. If a step
cannot fit, BAGH stops with a message giving the memory needed and the memory
available; then raise `maxcore` or lower `incore`.

## What is kept in memory (`incore`)

Large quantities are kept in memory or on disk depending on the **incore level**.
Higher levels are faster and need more memory:

<!-- GENERATED:incore-levels -->
| incore | What is kept on disk (everything else is in memory) |
|---|---|
| `5` | On disk: 3-centre factors in the AO basis (RI integrals or Cholesky vectors). |
| `4` | On disk: 3-centre factors in the AO basis (RI integrals or Cholesky vectors); Davidson space of EOM-CCSD and CIS; two-electron integrals of the SCF (CIS; exact ones are recomputed); vvvv integrals; amplitudes of rank higher than doubles (triples and beyond). |
| `3` | On disk: 3-centre factors in the AO basis (RI integrals or Cholesky vectors); Davidson space of EOM-CCSD and CIS; two-electron integrals of the SCF (CIS; exact ones are recomputed); density-fitted derivative arrays of the SCF (CIS); vvvv integrals; ovvv integrals; amplitudes of rank higher than doubles (triples and beyond). |
| `2` | On disk: 3-centre factors in the AO basis (RI integrals or Cholesky vectors); Davidson space of EOM-CCSD and CIS; two-electron integrals of the SCF (CIS; exact ones are recomputed); density-fitted derivative arrays of the SCF (CIS); vvvv integrals; ovvv integrals; ovov integrals; ovvo integrals; vv block of the MO 3-centre factors (L_vv); all amplitudes. |
<!-- END GENERATED -->

By default BAGH estimates the memory each level needs and **chooses the highest
level that fits in `maxcore`**. Set `incore` to force a level. The chosen level is
printed in the output. Not every method supports every level; see the method's
page.

## Scratch files (`scratch`, `keep_scratch`)

Temporary files go to a job directory inside `scratch` (default: the
`BAGH_SCRATCH` environment variable, else `./bagh_scratch`). Put it on a fast
local disk. It is deleted after a successful run and kept after a failure (the
path is printed). Set `keep_scratch true` to always keep it.

## Restart (`checkpoint`, `restart`)

With `checkpoint true` a coupled-cluster job writes `<job name>.chk.h5` in the working
directory: the orbitals, the amplitudes (and Lambda) and the EOM-CCSD, Fock-space or STEOM
roots of the last iterations. The file is renewed at most once a minute, less often when
writing takes long, and always when a set of equations has converged. A job that was killed
leaves a complete file.

Run the same input with `restart true` to go on. The SCF is repeated; its orbitals are then
replaced by those of the checkpoint, and the stored vectors start the iterations. The results
do not depend on it, they converge to the same thresholds. All keywords that define the
calculation must be the same; resources (`maxcore`, `incore`, `nthreads`), convergence
thresholds, iteration limits and the number of roots may change. So a finished job can also be
continued with tighter thresholds or more roots.

`task energy` with the C++ backend only, not with `fno`. EOM-CC3 roots and the methods that
are not coupled cluster (ADC) start again from the beginning.

## Threads (`nthreads`)

Number of CPU threads of BAGH's own parallel loops and of the integral code (default:
all cores). Results do not depend on it, apart from rounding in the SCF (about 1e-13 Eh).
Large matrix products outside these loops use the number of threads of the
linear-algebra library, by default all cores. To limit them too, for example in a
queue, set `MKL_NUM_THREADS` or `OPENBLAS_NUM_THREADS` (macOS:
`VECLIB_MAXIMUM_THREADS`) to the same number before starting BAGH.

## Output detail (`printlevel`)

| Level | Output |
|---|---|
| 0 | errors only |
| 1 | final results only |
| 2 | normal output (default) |
| 3 | + iterations, timings, memory use, batch sizes |
| 4 | + debugging information |
| 5 | + intermediate dumps to scratch (developers) |
