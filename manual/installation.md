# Installation

BAGH 1.0 is distributed to licensed users as a ready-to-run package for Linux.
Nothing has to be compiled, and no administrator rights are needed.

## Requirements

- Linux on a 64-bit Intel or AMD processor (x86_64) with AVX2: Intel Haswell (2013),
  AMD Zen, or newer;
- glibc 2.17 or newer, for example CentOS 7, Rocky or Alma Linux 8 and 9,
  Ubuntu 14.04 or Debian 8, and later versions;
- about 1 GB of disk space, plus scratch space for the calculations.

Python and all libraries are included, among them PySCF and, for X2CAMF
calculations, socutils with its X2CAMF library. A Python installation or conda
environment that you already have is neither used nor changed.

There is no macOS or Windows package.

## Obtaining a licence

BAGH is not open source. To obtain it, register and accept the licence agreement,
which allows academic, non-commercial use. The program and its download link may
not be passed on to others. Commercial use requires a separate licence.

1. Sign in to the Google account you want to use for the download, and fill in the
   [registration form](https://docs.google.com/forms/d/1WHoTwv9bWcXqVRvakSsn-tJl-ZFe6QZADy60LOW4K2Y/viewform).
   It contains the full licence agreement.
2. A PDF copy of the agreement is sent to you by email.
3. Registrations are checked by hand. Once yours is approved, you receive a second
   email with the download link.

The download folder is on Google Drive and opens only for the account you registered
with. For a commercial licence or questions about registration, write to
<achintya@chem.iitb.ac.in>.

## Installing

1. Sign in to Google with the registered account, open the download folder and
   download `bagh-linux-x86_64.tar.gz` and `SHA256SUMS`.

2. Put both files in the same directory and check the download:

   ```bash
   sha256sum -c SHA256SUMS
   ```

   This must print `bagh-linux-x86_64.tar.gz: OK`. If it does not, download the
   package again.

3. Unpack it where you want to keep the program, for example in your home directory:

   ```bash
   tar -xzf bagh-linux-x86_64.tar.gz -C ~
   ```

   This creates the directory `bagh-1.0.0-linux-x86_64`. It can be moved anywhere,
   but its contents must stay together.

4. Add its `bin` directory to `PATH`, by putting this line in `~/.bashrc`:

   ```bash
   export PATH="$HOME/bagh-1.0.0-linux-x86_64/bin:$PATH"
   ```

5. Open a new terminal and check the installation:

   ```bash
   bagh --version
   ```

   This prints `Bagh 1.0.0`.

## Testing the installation

Copy an example input from the package to a directory of your own and run it:

```bash
mkdir ~/bagh_test
cd ~/bagh_test
cp ~/bagh-1.0.0-linux-x86_64/examples/water_mp2.inp .
bagh water_mp2.inp > water_mp2.out
grep "total energy" water_mp2.out
```

The job takes a few seconds. The RHF total energy must be -75.989796 Eh and the MP2
total energy -76.202026 Eh. [Getting started](getting_started.md) explains the input
and the output.

## Clusters and shared machines

- Install BAGH in a directory that all compute nodes can read. One copy is enough
  for all users covered by the licence.
- BAGH uses **all cores of the machine** unless the input says otherwise. Set
  `nthreads` to the number of cores you requested from the queue, and limit the
  linear-algebra library too (`OPENBLAS_NUM_THREADS` or `MKL_NUM_THREADS`,
  see [Run settings](run_settings.md#threads-nthreads)).
- Set `maxcore` to fit the memory you requested, and put `scratch` on a fast local
  disk (see [Run settings](run_settings.md)).

A SLURM job script for a calculation with `%nthreads 8` in the input:

```bash
#!/bin/bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8

export PATH="$HOME/bagh-1.0.0-linux-x86_64/bin:$PATH"
export OPENBLAS_NUM_THREADS=$SLURM_CPUS_PER_TASK
bagh water_mp2.inp > water_mp2.out
```

## Updating

The download link and the file names stay the same for every version; new versions
are announced on the BAGH users group. Download and unpack the package again: each
version unpacks into its own directory. Then change the version number in the `PATH`
line. `VERSION.txt` gives the version of a package and `CHANGELOG.txt` what changed.

## Removing BAGH

Delete the directory and the `PATH` line. BAGH installs nothing elsewhere.

## Help

Write to the BAGH users group, <bagh-users@googlegroups.com>. Give the output of
`bagh --version`, your Linux version, the input file, the exact command and the
complete error message. Posts are moderated, so yours may take a while to appear.
Do not attach the BAGH package.
