# Custom CLASS Stage 2 — built, background + lambda=0 perturbations

CLASS v3.4.5 built (Domenic approved). Patch in class-beam/
source/background.c (BEAM_CLOCK env): exact a^3(y-1)sqrt(y)=Q,
delta0=1e-5, w=(y/2-1)/(3y/2-1), analytic rho integral.
Solver bug caught and fixed (Newton in log(y-1); first version
gave w0=-1.005, age wrong — discarded).
Perturbations.c: fluid cs2=(y-1)/(3y-1) from w, local/thread-safe.
This is EXACT lambda=0 k-essence clock, NOT lambda khronometric
sector. tol_initial_Omega_r=0.02 (clock radiation not in rho_r).

## LCDM control vs CAMB arm1
CLASS: r_drag 147.097 (CAMB 147.103), age 13.7972 (13.7969),
z_drag 1059.888 (1059.932), 100theta_s 1.041850 (CAMB theta*
def 1.041198; definitions/recombination differ, shifts compare).

## Clock fixed params
r_drag 146.919 (CAMB 146.925; shift -0.178 Mpc both codes),
100theta_s 1.040627 (shift -0.117%, CAMB -0.117%),
age 13.7968, z_rec 1088.798. Background cross-code validated.

## lambda=0 exact perturbations (fluid cs2)
TT vs LCDM fixed: l=2 -0.004%, 10 +0.029%, 30 +0.068%,
100 +0.069%, 220 +0.186%, 500 -0.009%. P(k): k=.01 -0.02%,
0.1 -1.02%, 0.94 -1.75% (early clock suppression, consistent
direction CAMB sigma8 -0.42%). No instability.

## Not done
lambda=2e-3 khronometric sigma DOF, k4 dispersion, mu=Sigma
in code, horizon mode exact Cl. Stage 3: vary stage1 quadratic
action into CLASS Newtonian conventions, new DOF, three-limit
in-code tests (lambda->0 must reproduce above). No fake
lambda Cl claimed.
