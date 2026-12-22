# Using BAGH from Python

Calculations are run with the `bagh` command ([Getting started](getting_started.md));
nothing on this page is needed for that. For scripted workflows (loops over
molecules, basis sets or settings) the driver can also be called from Python:

```python
from bagh.frontend.input_parser import parse_text
from bagh.frontend.driver import run

opts = parse_text(open("water_mp2.inp").read(), job_name="water_mp2")
scf, results = run(opts)
print(scf["energy"], results[0].energies["e_corr"])
```

Run the script with the Python that comes with BAGH, not with the system's Python:

```bash
~/bagh-1.0.0-linux-x86_64/bin/python3.11 my_script.py
```

`results` is a list of `Result` objects with `energies`, `metadata` and (for
developers) `intermediates`. A loop over molecules, basis sets or settings is
ordinary Python.
