# Phase-Clock Cosmology — Model B (clock dark energy)

Date 2026-12-17. Domenic: proceed to a cosmological model;
Claude's skepticism kept as stop conditions. Script
phase_clock_b_model.py + JSON verified. No publication.
Status: **complete benchmark model passing stated stops at
analytic/linear-ODE scope — not CAMB likelihood, not proven.**

## The correction that shapes B
P=-X+X^2/(2M^4), X=-(dPhi)^2/2, y=X/M^4. Current conservation
exactly: a^3 (y-1) sqrt(y) = Q (one named number, R1-stated
like Omega_c; Claude stop 1 triggers only if unnamed).
Early times Q!=0 forces y>>1: clock is radiation-like
(w=1/3), NOT negligible by construction. Displacement today
delta0=y0-1=0.02 gives clock/radiation=112 early (dead);
1e-3 gives 2.2; 1e-4 gives 0.104; **benchmark delta0=1e-5
gives 0.0048** (Delta N_eff ~0.03 class). Clock then rolls
dynamically to condensate y->1+, P_X>0 always, current
nonzero, never reaches P_X=0 in finite time. Displacement
is initial charge + exact dynamics, no per-era insertion.

## Action / parameters
Einstein + khronometric lambda K^2 term (u from dPhi,
alpha=beta=0, signs per audit1) + P(X) phase clock
(frozen radial rho, U(1) current P_X dPhi+J_kh) + CDM +
baryons + photons/neutrinos. No Lambda.
Named tunings: M^4=2 rho_DE class (same coincidence debt as
Lambda, not solved), Q i.e. delta0=1e-5, lambda in
{1e-3,1e-2}, Omega_m=0.3138, Omega_r=9.2e-5, H0=67.36,
radial stiffness. Beta=0 observationally forced.

## Background (computed)
Clock fraction: BBN 0.48%, equality 0.24%, recombination
0.12%, z=10 0.17%, today 68.6%. w: 1/3 early, -0.949 at
z=10, -0.9989 z=2, -0.99996 today. H(z)/LCDM (H0 refit):
+0.003% z=1, +0.059% z=1100. D_A(z*) ratio 0.99995.
r_drag shift sub-0.1% class. Eras pass; w(z) itself is
indistinguishable from Lambda at late times — stated, the
signature is elsewhere.

## Perturbations / local gravity
c_phi^2=5e-6 today, F=16.5 M0^2H0^2. Mixed dispersion:
negative only k<2.9H, Gamma_max=0.10H (lambda=1e-2),
0.032H (1e-3) — slow horizon Jeans mode, stop 3 (>~H) not
triggered; exact ISW/CMB of this mode owed at CAMB stage.
Subhorizon positive k^4. No ghost. Growth (mu=1+3lambda/2):
D0 +3.6% / f0 +0.9% at lambda=1e-2 fixed primordial
(As refit absorbs most of D; f shift remains), +0.34%/+0.09%
at 1e-3. Cubic cutoff estimate >> claimed 1e3 H0 (class
estimate, caustics untested). 1PN as audit2: static exact,
alpha1=alpha2=0, gamma=1; c_T=1.

## Falsifiable vs LCDM (relabel test)
1. G_c/G_N: Friedmann 1+3lambda/2, growth mu=1.015 at
   lambda=1e-2 — Euclid/DESI-class f sigma8 + lensing test.
2. Early clock radiation 0.48% (Delta N_eff~0.03, delta0
   dependent) + w=1/3 to -1 transition z~10-100.
3. Horizon scalar Jeans mode Gamma=0.1H, k^4 dispersion.
Lambda=0 + delta0->0 is exact LCDM relabel point; benchmark
is not there, but lambda=1e-3 is close to indistinguishable.

## Limits / owed
No origin/inflation (R1-stated only), no isotropization
claim, CDM identity separate, M coincidence unsolved,
delta0=1e-5 tuning named, CAMB-class CMB (ISW, peaks),
nonlinear caustics, higher PN, radial sector frozen assumed.
Next decisive step: Boltzmann implementation or linear
CMB transfer with horizon mode, likelihood vs Planck/DESI.
