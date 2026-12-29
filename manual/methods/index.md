# Methods overview

What each method computes, and with which reference wavefunctions, Hamiltonians,
integral approximations and incore levels.

- Properties: `dipole` is the dipole moment from the method's densities (keyword
  `dipole`; [Dipole moment](../properties.md#dipole-moment)), with the references and
  integrals of the method's analytic gradient unless marked unrelaxed.
  Polarisability: the dipole polarisability $\alpha(\omega)$ by linear response
  (keyword `polar`), for the states in parentheses, with every reference and integral
  approximation of the method (exceptions, e.g. no `cvs`, in
  [Properties](../properties.md)). EE-ADC(2) prints oscillator strengths and IP- and
  EA-ADC(2) pole strengths with every run; EE-qUCCSD its oscillator strengths with
  `dipole unrelaxed`.
- Analytic gradients (`task gradient`, `geomopt`): the references and integral
  approximations (ADC(2): of the state `grad_root`); the incore levels and details are
  in [Gradients](../gradients.md#which-methods-have-gradients).
- Hamiltonians belong to the reference: a method that supports a reference takes all of
  its Hamiltonians.

<!-- GENERATED:methods -->
**What each method computes**

| Method | Description | Properties | Analytic gradients |
|---|---|---|---|
| HF | SCF only (no correlated method). | dipole | RHF, DHF, X2CAMF, UHF: exact, ri |
| [CIS](cis.md) | Configuration interaction singles excitation energies (RHF: singlets or triplets), with oscillator strengths. | dipole | RHF, DHF, X2CAMF, UHF: exact, ri<br>(excited state `grad_root`) |
| [CASSCF](casscf.md) | Complete active space SCF, state specific or state averaged, second-order orbital optimisation with density-fitted or Cholesky integrals. | - | - |
| [MP2](mp2.md) | Second-order Moller-Plesset perturbation theory. | dipole | RHF, DHF, X2CAMF, X2CAMF-KS, UHF: exact, ri, cd |
| [CCSD](ccsd.md) | Coupled cluster with single and double excitations. | dipole, [polarisability](../properties.md#coupled-cluster-polarisabilities-lr-ccsd-lr-cc3) (ground) | RHF, DHF, X2CAMF, UHF: exact, ri, cd |
| [CCSD(T)](ccsd_t.md) | CCSD with the perturbative triples correction (T). | dipole | RHF, DHF, X2CAMF, UHF: exact, ri, cd |
| [CC3](cc3.md) | Coupled cluster with iterative approximate triples (CC3), triples built on the fly. | [polarisability](../properties.md#lr-cc3) (ground) | - |
| [CCSDT](ccsdt.md) | Coupled cluster with full triples (CCSDT), unique triples amplitudes stored. | - | - |
| [CCSDT(Q)](ccsdt_q.md) | CCSDT with the perturbative quadruples correction (Q). | - | - |
| [EE-ADC(2)](adc2.md) | Folded ADC(2) excitation energies (RHF: singlets or triplets), with oscillator strengths; CVS for core excitations; double-hybrid functionals (RKS). | dipole, [polarisability](../properties.md#adc2-and-ee-quccsd-polarisabilities) (ground, excited) | RHF, RKS, DHF, X2CAMF, UHF: exact, ri, cd<br>(excited state `grad_root`) |
| [IP-ADC(2)](adc2.md) | Folded ADC(2) ionisation energies with pole strengths; CVS for core ionisation. | dipole | RHF, DHF, X2CAMF, UHF: exact, ri, cd<br>(ionised state `grad_root`) |
| [EA-ADC(2)](adc2.md) | Folded ADC(2) electron attachment energies with pole strengths. | dipole | RHF, DHF, X2CAMF, UHF: exact, ri, cd<br>(attached state `grad_root`) |
| [SOS-EE-ADC(2)](adc2.md) | Folded SOS-ADC(2) excitation energies (singlets or triplets) with oscillator strengths, O(N^4) by Laplace transform. | - | - |
| [SOS-IP-ADC(2)](adc2.md) | Folded SOS-ADC(2) ionisation energies with pole strengths, O(N^4) by Laplace transform. | - | - |
| [SOS-EA-ADC(2)](adc2.md) | Folded SOS-ADC(2) electron attachment energies with pole strengths, O(N^4) by Laplace transform. | - | - |
| [DEA-ADC(2)](adc2.md) | Folded ADC(2) double electron attachment energies (2p, 3p1h; strict second order, spin orbitals; RHF through its spin orbitals). | - | - |
| [QUCCSD](quccsd.md) | Quadratic unitary coupled cluster with singles and doubles. | dipole (unrelaxed) | - |
| [EE-QUCCSD](quccsd.md) | Excitation energies from the qUCCSD-based polarization propagator (RHF: singlets or triplets); properties and linear response through the ADC(2) ISR. | dipole (unrelaxed), [polarisability](../properties.md#adc2-and-ee-quccsd-polarisabilities) (ground, excited) | - |
| [EE-EOM-CCSD](eom_ccsd.md) | Equation-of-motion CCSD excitation energies. | dipole | RHF, DHF, X2CAMF, UHF: exact, ri, cd |
| [IP-EOM-CCSD](eom_ccsd.md) | Equation-of-motion CCSD ionisation energies (1h, 2h1p). | dipole | RHF, DHF, X2CAMF, UHF: exact, ri, cd |
| [EA-EOM-CCSD](eom_ccsd.md) | Equation-of-motion CCSD electron attachment energies (1p, 2p1h). | dipole | RHF, DHF, X2CAMF, UHF: exact, ri, cd |
| [DIP-EOM-CCSD](eom_ccsd.md) | Equation-of-motion CCSD double ionisation energies (2h, 3h1p). | - | - |
| [DEA-EOM-CCSD](eom_ccsd.md) | Equation-of-motion CCSD double electron attachment energies (2p, 3p1h). | - | - |
| [EE-IHFSCCSD](fscc.md) | Intermediate-Hamiltonian Fock-space CCSD excitation energies (1h1p). | - | - |
| [EE-STEOM-CCSD](fscc.md) | Similarity-transformed EOM-CCSD excitation energies (1h1p). | - | - |
| [DIP-IHFSCCSD](fscc.md) | Intermediate-Hamiltonian Fock-space CCSD double ionisation energies (2h). | - | - |
| [DIP-STEOM-CCSD](fscc.md) | Similarity-transformed EOM-CCSD double ionisation energies (2h). | - | - |
| [DEA-IHFSCCSD](fscc.md) | Intermediate-Hamiltonian Fock-space CCSD double electron attachment energies (2p). | - | - |
| [DEA-STEOM-CCSD](fscc.md) | Similarity-transformed EOM-CCSD double electron attachment energies (2p). | - | - |
| [TEA-IHFSCCSD](fscc.md) | Intermediate-Hamiltonian Fock-space CCSD triple electron attachment energies (3p). | - | - |
| [TEA-STEOM-CCSD](fscc.md) | Similarity-transformed EOM-CCSD (= TEA-IHFSCCSD) triple electron attachment energies (3p). | - | - |
| [TEA-EOM-CCSD](fscc.md) | Equation-of-motion CCSD triple electron attachment energies (3p). | - | - |
| [DIP-IHFSCCSDT](fscc.md) | Intermediate-Hamiltonian Fock-space CCSDT double ionisation energies (2h, 3h1p). | - | - |
| [DIP-STEOM-CCSDT](fscc.md) | Similarity-transformed EOM-CCSDT double ionisation energies (2h, 3h1p). | - | - |
| [EE-EOM-CC3](eom_cc3.md) | Equation-of-motion CC3 excitation energies (RHF: singlets or triplets), triples built on the fly. | - | - |
| [IP-EOM-CC3](eom_cc3.md) | Equation-of-motion CC3 ionisation energies (1h, 2h1p, 3h2p), triples built on the fly. | - | - |
| [EA-EOM-CC3](eom_cc3.md) | Equation-of-motion CC3 electron attachment energies (1p, 2p1h, 3p2h), triples built on the fly. | - | - |
| [EE-EOM-CCSDT](ccsdt.md) | Equation-of-motion CCSDT excitation energies (spin orbitals). | - | - |
| [IP-EOM-CCSDT](ccsdt.md) | Equation-of-motion CCSDT ionisation energies (1h, 2h1p, 3h2p). | - | - |
| [EA-EOM-CCSDT](ccsdt.md) | Equation-of-motion CCSDT electron attachment energies (1p, 2p1h, 3p2h). | - | - |
| [DIP-EOM-CCSDT](ccsdt.md) | Equation-of-motion CCSDT double ionisation energies (2h, 3h1p, 4h2p). | - | - |
| [DEA-EOM-CCSDT](ccsdt.md) | Equation-of-motion CCSDT double electron attachment energies (2p, 3p1h, 4p2h). | - | - |


**References, integrals and incore levels**

| Method | References | Integrals | Incore levels |
|---|---|---|---|
| HF | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri | - |
| [CIS](cis.md) | RHF, DHF, X2CAMF, UHF | exact, ri | 3, 4, 5 |
| [CASSCF](casscf.md) | RHF, ROHF, X2CAMF | ri, cd | 5 |
| [MP2](mp2.md) | RHF, DHF, X2CAMF, X2CAMF-KS, UHF, ROHF | exact, ri, cd | 2, 3, 4, 5 |
| [CCSD](ccsd.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 2, 3, 4, 5 |
| [CCSD(T)](ccsd_t.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 2, 3, 4, 5 |
| [CC3](cc3.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 4, 3, 2 |
| [CCSDT](ccsdt.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4 |
| [CCSDT(Q)](ccsdt_q.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 4 |
| [EE-ADC(2)](adc2.md) | RHF, RKS, DHF, X2CAMF, UHF | exact, ri, cd | 3, 4, 5 |
| [IP-ADC(2)](adc2.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 3, 4, 5 |
| [EA-ADC(2)](adc2.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 3, 4, 5 |
| [SOS-EE-ADC(2)](adc2.md) | RHF | ri, cd | 5 |
| [SOS-IP-ADC(2)](adc2.md) | RHF | ri, cd | 5 |
| [SOS-EA-ADC(2)](adc2.md) | RHF | ri, cd | 2, 5 |
| [DEA-ADC(2)](adc2.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 4 |
| [QUCCSD](quccsd.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 3 |
| [EE-QUCCSD](quccsd.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 3 |
| [EE-EOM-CCSD](eom_ccsd.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4, 3 |
| [IP-EOM-CCSD](eom_ccsd.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4, 3 |
| [EA-EOM-CCSD](eom_ccsd.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4, 3 |
| [DIP-EOM-CCSD](eom_ccsd.md) | DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4, 3 |
| [DEA-EOM-CCSD](eom_ccsd.md) | DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4, 3 |
| [EE-IHFSCCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [EE-STEOM-CCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [DIP-IHFSCCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [DIP-STEOM-CCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [DEA-IHFSCCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [DEA-STEOM-CCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [TEA-IHFSCCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [TEA-STEOM-CCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [TEA-EOM-CCSD](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5 |
| [DIP-IHFSCCSDT](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5, 4 |
| [DIP-STEOM-CCSDT](fscc.md) | RHF, DHF, X2CAMF | exact, ri, cd | 5, 4 |
| [EE-EOM-CC3](eom_cc3.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 4, 3, 2 |
| [IP-EOM-CC3](eom_cc3.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 4, 3, 2 |
| [EA-EOM-CC3](eom_cc3.md) | RHF, DHF, X2CAMF, UHF | exact, ri, cd | 5, 4, 3, 2 |
| [EE-EOM-CCSDT](ccsdt.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4 |
| [IP-EOM-CCSDT](ccsdt.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4 |
| [EA-EOM-CCSDT](ccsdt.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4 |
| [DIP-EOM-CCSDT](ccsdt.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4 |
| [DEA-EOM-CCSDT](ccsdt.md) | RHF, DHF, X2CAMF, UHF, ROHF | exact, ri, cd | 5, 4 |


**Hamiltonians of each reference** (every method of a reference takes all of them)

| Reference | Hamiltonians (first: default) |
|---|---|
| RHF | `nonrel`, `sfx2c1e` |
| UHF | `nonrel`, `sfx2c1e` |
| ROHF | `nonrel`, `sfx2c1e` |
| RKS | `nonrel`, `sfx2c1e` |
| DHF | `dirac-coulomb` |
| X2CAMF | `x2camf`, `x2camf_sd`, `x2camf_axr`, `x2camf_au`, `x2cmp`, `sfmp`, `x2cmp_x1e`, `dirac_amf`, `cq_amf`, `1e_amf`, `atm_fock`, `atm_x2e`, `1e`, `sf1e` |
| X2CAMF-KS | `x2camf`, `x2camf_sd`, `x2camf_axr`, `x2camf_au`, `x2cmp`, `sfmp`, `x2cmp_x1e`, `dirac_amf`, `cq_amf`, `1e_amf`, `atm_fock`, `atm_x2e`, `1e`, `sf1e` |
<!-- END GENERATED -->

```{toctree}
:maxdepth: 1
:hidden:

cis
casscf
mp2
ccsd
ccsd_t
cc3
ccsdt
ccsdt_q
adc2
double_hybrids
quccsd
eom_ccsd
fscc
eom_cc3
```
