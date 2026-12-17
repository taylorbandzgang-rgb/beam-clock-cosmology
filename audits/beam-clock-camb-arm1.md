# Beam Clock CAMB Arm 1 (background only)

Date 2026-12-17. CAMB 2.0.5, script beam_clock_camb_arm1.py,
table beam_clock_rho_w_table.csv (899 points, a=1e-8..1,
exact Eq.(1) delta0=1e-5, counted once as tabulated w(a),
DarkEnergyEqnOfState spline, cs2=1 smooth), JSON verified.
mu=1: cannot validate 1.5% G mismatch or horizon mode.
Inputs: ombh2=.02237 omch2=.1200 H0=67.36 T=2.7255
Neff=3.044 mnu=.06 As=2.1e-9 ns=.9649 tau=.0544.
Planck indicative errors: 100theta* +-0.0003 (0.03%),
r_drag +-0.26 Mpc, H0 +-0.54, sigma8 +-0.006.

## Results
| | LCDM | clock fixed | clock H0+As refit |
|---|---|---|---|
|100theta*|1.041198|1.039975|1.041196|
|r_drag Mpc|147.103|146.925|146.922|
|z*|1089.907|1089.922|1089.923|
|sigma8|0.81102|0.80763|0.81102|
|H0|67.36|67.36|67.777|
|age|13.797|13.797|13.759|

Fixed: theta* -0.117% (~4sigma indicative), r_drag
-0.121% (-0.178 Mpc, 0.7sigma), sigma8 -0.42%.
Early radiation-like clock shrinks sound horizon more
than analytic sub-0.1% estimate — CAMB correction recorded.
Refit (omb/c fixed, H0 floated to theta*, As to sigma8):
H0=67.78 (+0.42, 0.8sigma Planck), As +0.57%, r_drag
still -0.12% (0.7sigma), low-l TT +0.7-1.2% (l=2..30,
far below cosmic variance; smooth-DE ISW only, NOT
horizon Jeans mode). f sigma8: sigma8 matched by refit,
f shift background-only ~sub-percent (mu arm owed).

## Stops
1. >3sigma after refit: NOT triggered. Fixed-parameter
4sigma theta* is absorbed by 0.8sigma H0 shift — same
degeneracy as Neff/early DE; H0 moves toward local
measurements slightly, not claimed as Hubble solution
(+0.42 only).
5. Indistinguishable/relabel: arm1 alone near-degenerate
after refit (residual r_drag 0.7sigma, low-l <1.2%) —
relabel pressure real at background level; distinguishing
power must come from arm2 mu=1.015 growth/lensing and
arm3 horizon mode, as spec said.
No numerical instability.

Verdict: **Arm 1 PASS (necessary, not sufficient).**
Background survives CAMB with named refit; model not
validated. Next arm2 MG mu/Sigma derivation.
No publication.
