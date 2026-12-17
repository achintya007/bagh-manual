# Installation

## Obtaining a licence

BAGH is not open source. It is distributed under a restricted licence (similar
to CFOUR's): to obtain the program, a research group signs a licence agreement
with the BAGH developers, and then receives the installable package. The
licence allows academic, non-commercial use by the licensed group; the program
may not be passed on to others. Commercial use requires a separate licence.

To request a licence, write to <achintya@chem.iitb.ac.in>.

## Installing

<!-- TODO: fill in when the first release is distributed to licensees. -->

```bash
pip install bagh-<version>-<platform>.whl
```

Runtime dependencies (installed automatically): numpy, h5py, pyscf, pyyaml.
X2CAMF calculations also need socutils (with its bundled X2CAMF library).

Installing puts the `bagh` command on the `PATH` (if you install into a virtual
environment, add its `bin` directory to `PATH`). Every calculation is then run with
that command and an input file, as with ORCA:

```bash
bagh water_mp2.inp > water_mp2.out
```

See [Getting started](getting_started.md).
