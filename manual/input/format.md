# Input format

BAGH 1.0 reads the same input format as BAGH 0.x:

```text
! MP2 cc-pvdz DF Bohr        # method, basis set and flags
%maxcore 2000                # one keyword on one line ...
%cc                          # ... or several in a block (block name is free)
  fc     true
  incore 3
end
*xyz 0 1                     # charge and spin multiplicity
O  0.000  -0.143  0.000
H  1.638   1.137  0.000
H -1.638   1.137  0.000
*
```

- Everything after `#` is a comment.
- **`!` line:** the method name, the orbital basis set and any of these flags:
  `Bohr`, `Angstrom` (default), `DF` or `RI` (density fitting), `CD` (Cholesky),
  `DHF` (four-component reference), `SFX2C1E`, `FC` / `NOFC` (frozen core on / off;
  **on by default**, unlike BAGH 0.x).
  A word ending in `-ri` (e.g. `cc-pvdz-ri`) sets the RI auxiliary basis
  (`auxbasis`); a word ending in `jkfit` (e.g. `ccpvdzjkfit`) sets the DF-SCF basis
  (`jkbasis`); `AutoAux` generates both from the orbital basis.
- **Basis sets from a file:** `%basis_file GENBAS` names a library in CFOUR's GENBAS
  format; basis names are then looked up there first (`! X2CAMF CCSD PVTZ-SO`).
  `%element_basis H cc-pvtz, Br PVTZ-SO` gives single elements their own basis.
- **Basis sets as in ORCA:** a `%basis ... end` block, and `NewGTO ... end` after an atom;
  see [below](#basis-sets-in-orcas-style).
- **`%` lines and blocks:** any keyword from the [keyword list](keywords.md).
  Unknown keywords are an error, so typing mistakes are caught.
- **`*xyz charge multiplicity`** starts the geometry; a line with only `*` ends it.

## Basis sets in ORCA's style

```{literalinclude} ../examples/water_basis_block.inp
```

The `%basis` block takes these words (upper or lower case; `=` after a word is allowed):

| Word | Meaning |
|---|---|
| `Basis "name"` | orbital basis of all atoms; wins over the `!` line |
| `AuxJK "name"` | fitting set of the SCF (keyword `jkbasis`) |
| `AuxC "name"` | fitting set of the correlated method (keyword `auxbasis`) |
| `GTOName "file"` | orbital basis of all elements from a file |
| `GTOAuxJKName`, `GTOAuxCName` | the same for the fitting sets |
| `NewGTO El ... end` | replaces the set of an element (symbol or nuclear charge) |
| `AddGTO El ... end` | adds functions to the set of an element |
| `NewAuxJKGTO`, `AddAuxJKGTO`, `NewAuxCGTO`, `AddAuxCGTO` | the same for the fitting sets |
| `ECP "name"` | potentials of the named family for all elements that have one |
| `NewECP El ... end` | effective core potential of an element; see [below](#effective-core-potentials) |
| `DelECP El` | no potential: all electrons |
| `Decontract true` | uses the primitives of all sets |
| `DecontractBas`, `DecontractAuxJK`, `DecontractAuxC` | the same for one kind of set |

- **Contents of `NewGTO` and `AddGTO`:** the name of a set in quotes, shells, or both. A shell
  is its letter and number of primitives, then one line `number exponent coefficient` for
  each. `L` (or `SP`) is an s and a p shell with common exponents and two coefficients.
- **`"AutoAux"`** as the name of a fitting set (`AuxJK "AutoAux"`, `AuxC "AutoAux"`,
  `NewAuxCGTO Br "AutoAux" end`) generates it from the orbital basis; see
  [Integrals](../integrals.md).
- **One atom:** the same words without the element, after the coordinates or on the next lines.
  They win over the set of the element; `AddGTO` of the element is still added. Such atoms
  carry their number in the output (`H3`); atoms of one element with the same input share the
  number of the first.
- **Names on the `!` line** can be ORCA's: `! MP2 RI def2-TZVP def2/JK def2-TZVP/C`.
- **Files** are in the GAMESS-US format, which ORCA uses: `$DATA`, then for each element its
  full name (`OXYGEN`), its shells and a blank line, and `$END`. The Basis Set Exchange writes
  it. The path is relative to the directory of the run. Every element of the molecule must be
  in the file or have a `NewGTO`.
- An element without any basis is an error: there is no default set once `%basis` or `NewGTO`
  changes the orbital basis and no name is given.
- `AuxJ` is not available; Coulomb and exchange use one set, `AuxJK`.

The output lists the set of every element and special atom under "Orbital basis sets".

## Effective core potentials

```{literalinclude} ../examples/hi_ecp.inp
```

Basis sets made for an effective core potential (ECP) get it automatically: def2 sets beyond
Kr, `cc-pVnZ-PP`, `LANL2DZ`, `Stuttgart`, `SBKJC`, ... The output lists the potentials under
"Effective core potentials". Electrons, total energies and the frozen core count only the
electrons outside the potential.

To choose another one, in the `%basis` block or after an atom (then without the element):

```text
%basis
  NewECP I "def2-ECP" end     # by name
  NewECP Au                   # written out
    N_core 60
    lmax f                    # the local part
    s 2
      1  13.205100  426.709840  2     # number, exponent a, coefficient, power n
      2   6.602550   35.938820  2     #   c r^(n-2) exp(-a r^2)
    ...
    f 2
      ...
  end
end
```

- A `$ECP` group in a `GTOName` file is used for the elements of that file.
- If `NewGTO` replaces a set that has a potential by written-out shells, say what goes with
  them: `NewECP`, or `DelECP` for an all-electron set. Without it the job stops.
- Energies, properties and gradients work as without a potential, with RHF, UHF, ROHF and
  Kohn-Sham references.
- Only the scalar (spin-averaged) potential is used. ECPs contain the relativistic effects of
  the core, so they cannot be combined with `DHF`, `X2CAMF`, `SFX2C1E` or `qed`, nor with
  Gaussian nuclei; use all-electron relativistic sets (`dyall-v2z`, `ano-rcc`) there.
- pyscf's library has the def2 `/C` fitting sets up to Kr only. For heavier elements leave
  `AuxC` out: they get an automatic (even-tempered) set.
