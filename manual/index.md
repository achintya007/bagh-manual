# BAGH 1.0

BAGH is a quantum chemistry program for correlated electronic-structure methods
(coupled cluster, EOM-CC, ADC, perturbation theory), from non-relativistic to
two- and four-component relativistic Hamiltonians.

## How to read this manual

- New users: [Installation](installation.md) → [Getting started](getting_started.md).
- Looking up a keyword: [Keywords](input/keywords.md) (complete, generated from the code).
- Choosing a method: [Methods overview](methods/index.md) shows which method works
  with which reference, integral approximation and property.
- Forces and optimised structures: [Gradients and geometry optimisation](gradients.md).
- Running large jobs: [Run settings](run_settings.md) (memory, disk, threads).

```{toctree}
:maxdepth: 2
:caption: User manual

installation
getting_started
input/format
input/keywords
run_settings
references
integrals
symmetry
methods/index
gradients
properties
visualisation
results_file
python_api
troubleshooting
developer
```

## Citing BAGH

<!-- TODO: citation -->

## Licences

- **The BAGH program** is distributed under a **restricted licence**, similar to
  that of CFOUR: it is not open source, and it may be used only under a signed
  licence agreement with the BAGH developers. Academic, non-commercial use;
  no redistribution of source or binaries; commercial use needs a separate
  licence; publications must cite BAGH. To request a licence, write to
  <achintya@chem.iitb.ac.in>; see also [Installation](installation.md).
- **This manual** is licensed under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That licence covers the
  manual only, not the program.
