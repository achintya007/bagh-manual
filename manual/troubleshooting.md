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
