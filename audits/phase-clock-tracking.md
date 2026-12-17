# Phase-Clock — Tracking / Explicit P Exploration

Date 2026-12-17. Domenic: take Claude's skepticism seriously,
do not close it, see where it can go. Analytic + script
phase_clock_tracking.py / JSON. No inserted time function,
no retuning to rescue, no publication. Claude stops 1-5 kept.

## 1. The premise Claude missed
Dispersion (kinetic test): omega^2/k^2 ~= c_phi^2 - lambda/s
+ 2 lambda M0^2 k^2/(s F), s=2+3lambda.
- If c_phi^2 > lambda/s (0.00493 at lambda=1e-2, 0.00050 at
  1e-3): **every F>0 is gradient-healthy.** F need not track
  M0^2H^2 at all.
- If c_phi^2 below: F is bounded **above**, not below.
- And F=(e+p)/c_phi^2: a subdominant clock with small sound
  speed has F=O(M0^2H^2) automatically, without order-one
  enthalpy. Claude's "F tracking H^2 => e+p=O(M0^2H^2) =>
  tuned function" chain is false in both links.
Lower F only raises superluminal k^4 term / lowers kinetic
normalization — strong coupling is the real lower bound,
not stability.

## 2. Explicit shift-symmetric candidates (no time function)
Shift symmetry => conserved current P_X dPhi (+J_kh), exact
scaling solutions, constant w for power laws. This is
standard k-essence, not a fitted F(t).

### A. P ~ X^n  (w = c_phi^2 = 1/(2n-1), e ~ a^-3(1+w))
Computed (Omega0 named tuning, like Omega_c):
- n=10, Omega0=0.005-0.01: w=c2=0.053, F=0.30-0.60 M0^2H^2,
  BBN clock/radiation ~1e-6, recombination clock/matter
  0.048-0.096, omega^2/k^2 (lambda=1e-2) 0.08, 3.3, 328 at
  k/H=1,10,100. Healthy all scales.
- n=20, Omega0=0.01: w=0.026, F=1.2, rec 0.055, BBN 5e-7,
  dispersion 0.029/0.84/82. Healthier, less superluminal.
- n=50: w=0.010 > 0.0049 still healthy, rec 0.039.
- n<=5 needs Omega0<=1e-3 (recombination fraction grows
  as 1100^3w); n=2 BBN/rec excluded at 1e-4. Window is
  n ~ 10-50, Omega0 ~ 0.003-0.01 — a smooth (Jeans-large)
  percent component, CMB/growth must test it, not assumed
  safe. Separate CDM+Lambda still required.
Postulates: n, scale (sets Omega0, named), lambda, radial
stiffness/frozen rho, CDM, Lambda. Current nonzero: P_X>0.

### B. Ghost-condensate-nearby dark energy
P=-X+X^2/(2M^4) class, w~-1, clock IS dark energy (no
separate Lambda — postulate saved), negligible at BBN/rec
(rec ratio 2e-9). Exact condensate P_X=0 = vanishing current,
relabel stop; nearby c2=0.01, F=4: dispersion positive all
k (0.0075/0.25/25). c2=0, F=16: negative only k<~3H,
Gamma<~0.07H horizon-scale — slow, needs exact H-term check,
not claimed healthy. Viable-looking if displacement from
condensate is dynamical/named, not inserted per era. Known
literature issues (strong coupling ~ (M H)^1/2 class,
caustics) owed, cited check next audit.

### C. DBI-like: w=-c2 snapshot healthy (c2=0.01-0.1,
rec 0.004-0.026 at Omega0=0.01), but w evolves; full
background owed. Backup only.
### D. Canonical stiff: dead as Claude said (BBN requires
Omega0 <~1e-23, absurd k^4/strong coupling). Closed subcase.

## 3. Strong coupling / Cherenkov (honest status)
Superluminal scalar in preferred foliation: no vacuum
Cherenkov for matter (that needs mode slower than light;
c_T=1). Kinetic normalization M0^2 sF/(lambda F+2s M0^2H^2)
is O(0.1 M0^2) in window A, not tiny. Cubic clock
self-interaction cutoff NOT computed here — for X^n it is
set by clock scale/omega, a named parameter, and is the
next real kill test, with 1PN. Not claimed passed.

## 4. Falsifiability retained
Lambda G-mismatch 1+3lambda/2 (1.5% H^2 at 1e-2) is
framework-level, independent of clock fraction. Plus percent
smooth component (A) or clock dark energy w/c2 (B), scalar
k^4 dispersion, growth suppression. Lambda=0 relabel point
unchanged; window is not at lambda=0.

## Verdict vs Claude stops
1. F tracking without time function: **passed** (X^n scaling;
   actually tracking not even required). 2. BBN: passed A/B.
3. Cutoff: open, next audit. 4. P_X=0: avoided A, nearby-B
   must show dynamical displacement. 5. 1PN: still owed.
**Phase-clock stays open with a concrete viable window:
P~X^n, n=10-50, Omega_clock~0.003-0.01 (or ghost-condensate
DE), lambda=1e-3-1e-2.** Not a working cosmology yet:
next = cubic strong coupling + 1PN + CMB/growth percent
component test (CAMB-class or linear ODE), stops fixed.
Skepticism earned the window; it did not close the framework.
