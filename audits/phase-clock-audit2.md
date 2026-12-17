# Phase-Clock Audit 2 — Candidate A (P ∝ X^20)

Date 2026-12-17. Claude spec, Domenic: run the audit.
Grid fixed: n=20, Omega_clock,0=0.01 (named tuning),
lambda {1e-3,1e-2}, alpha=beta=0, separate CDM+Lambda,
G3 inputs (Omega_m=0.3138, Omega_r=9.20e-5, H0=67.36,
z_drag=1059.93). Flatness: Lambda reduced by clock fraction
in "fixed" arm. Script phase_clock_audit2.py + JSON verified.
No retuning, no publication. Approximation levels stated;
this is not a CAMB likelihood.

## 1. Cubic strong-coupling cutoff — PASS, by enormous margin
w=c_phi^2=1/39=0.0256, c_phi=0.160, F=(e+p)/c^2=1.20 M0^2H0^2.
Clock cubic derived, not estimated from superluminality:
Phi=omega t+pi, P=A X^20 gives cubic
  247 (P_X/omega) pi_dot^3 - 19 (P_X/omega) pi_dot (grad pi)^2
with kinetic 39 P_X. Canonically normalizing and rescaling
space by c_phi (small-c_s penalty included, c^-7/2 on the
gradient operator): cutoff is omega-independent,
  Lambda_dot3 ~ 1.4e29 H0,  Lambda_dot-grad2 ~ 7.9e28 H0
  (~1e-4 eV, mm-class UV completion scale).
Khronometric lambda cubic, naive ADM operator
M0^2 lambda (grad^2 pi)(grad pi)^2 / F^{3/2}:
k_strong ~ 6e20-1.3e21 H0. Method caveat: naive dimensional
/ isotropic-rescaling estimate, O(1)-O(10) factors uncomputed,
nonlinear caustics not tested. But claimed scales k<=1000H0
sit 17+ orders below the lowest cutoff. **Superluminal k^4
(omega^2/k^2=82 at k=100H0, lambda=1e-2) is not strong
coupling. Claude's expected kill does not bite.**

## 2. 1PN PPN — PASS at 1PN order-counting derivation
Static: exact, not indicative. Phi=omega t in a static metric
has spatial current zero and time-independent J^t, so clock
equation satisfied with pi=0; u=static normal, K=0, lambda
K^2 term and its first variation vanish. Metric is GR +
uniform clock density (~1e-2 critical, utterly negligible
locally): gamma=1, G_N=G0.
Moving sources / preferred frame: lambda-only khronometric
enters through K^2. K for a 1PN system is O(v^3/r) class
(time derivative of Newtonian potential / divergence of
O(v^3) shift), so M0^2 lambda K^2 is beyond 1PN action;
alpha=beta=0 removes the O(v^2) preferred-frame operators
(a_i^2, shear of u) that generate alpha1, alpha2 in standard
khronometric (both proportional to alpha-2beta there).
Clock stress corrections ~ Omega_clock (H0/k)^2.
**alpha1=alpha2=0, gamma=1 at 1PN.** Honest scope: order-
counting + exact static solution, not a full 1.5/2PN moving-
source computation; preferred-frame effects will appear at
higher PN order suppressed by lambda v^2 class, owed if the
framework survives cosmology. It does not, at this grid:

## 3. Background / CMB / growth — STOP at Omega_clock=0.01
Fractions (exact shift-symmetric scaling, see sec.4):
BBN clock fraction 5.4e-7 (pass); equality 2.9%;
recombination 4.0% of total, 5.5% of matter. That last
number is the problem: a smooth percent component at
recombination, not the BBN fraction.
Clock clustering: c_eff^2 = 0.84-82 at k=10-100H0
(lambda=1e-2), Jeans scale horizon-class, so subhorizon
clock is smooth — growth ODE (CDM delta, smooth clock,
Poisson source (3/2)(1+3lambda/2) Omega_m(a) H^2, i.e.
G_N/G_c included; z=200 start, stated approximation):

Fixed arm (Omega_m kept, Lambda reduced):
- r_drag -1.41%, D_A(z*) -1.48%, theta* +0.072%
  (Planck theta* precision ~0.03% indicative: ~2-sigma class,
  and peak heights/early-ISW from 4% smooth component not
  yet counted — they will not help)
- f sigma8, primordial normalization: -9.0 to -9.8%
  (lambda=1e-3), -4.8 to -6.0% (lambda=1e-2; G_N/G_c
  enhancement partly compensates), z=0-1.
Refit arm (CDM reduced so matter+clock at recombination
matches LCDM, Omega_m=0.2967): r_drag -0.09% but theta*
-0.74% and f sigma8 -8 to -13%. Degeneracy does not rescue:
matching the background makes clustering worse, because the
clock gravitates in H(a) but does not cluster.
Sanity analogue: Omega=0.01 smooth is massive-neutrino-class
~0.4 eV equivalent, against ~0.1 eV class bounds — same
conclusion, independent route. Indicative errors: sigma8
~1% (Planck), f sigma8 3-5% (surveys); -5 to -13% shifts
with no compensating degeneracy in either arm exceed them.
Uniform G_c alone: H -0.74% at lambda=1e-2 at fixed physical
densities, theta* cancels, Delta N_eff-equivalent ~ -0.11;
not itself the kill. The clock fraction is.

## 4. Attractor / initial data
Shift symmetry: a^3 P_X Phi_dot = const exactly, so X^n
scaling e ~ a^-3(1+w) is the exact solution for any initial
charge, not an attractor assumption. Initial datum is one
number (charge, equivalently Omega_clock,0=0.01 named).
Radial/frozen-rho sector assumed stiff as scoped; if rho
moves, this audit does not apply.

## Verdict
**Boundary result at the stated grid. Stop 4 triggered
(growth/CMB smooth component), stops 1-2 passed cleanly,
stop 3 BBN passed / recombination percent component is the
mechanism of stop 4, stop 5 not triggered (lambda=1e-2 is
very distinguishable — that is the problem).**
Cutoff and PPN, the expected kills, are fine. Candidate A
with Omega_clock=0.01 is excluded-class by structure growth.
No retuning performed. Untaken, needs explicit re-scope and
Domenic/Claude decision, not assumed viable: (i) smaller
Omega_clock (~1e-3 class would scale growth shift to ~1%
but F drops 10x, k^4 superluminality rises 10x, and lambda
G-mismatch becomes the only signature — triviality pressure);
(ii) candidate B clock dark energy (negligible at
recombination by construction, so this specific kill does
not apply; displacement/cutoff/horizon checks owed);
(iii) emergent route. Phase-clock class is not closed by
this audit; A at 0.01 is.
