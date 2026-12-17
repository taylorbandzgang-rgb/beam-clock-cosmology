# Beam Clock Stage 5 — QS Switch + C_ell (exact+QS hybrid)

2026-12-17. QS switch implemented, matched against exact no-QS
P(k) within the pre-stated 0.1% gate, then TT/TE/EE + lensing
potential run to l=2000. This is an **exact+QS hybrid, not fully
exact at high k / late times**. Fixed parameters throughout, no
refit, no likelihood, nothing published. Patch:
class-beam/source/perturbations.c + include/perturbations.h
(env `BEAM_QS`, on top of stage-4 `BEAM_LAMBDA`, Newtonian,
`use_ppf=no`). Analysis: class_stage5_analyze.py. Inis:
class-beam/s5_cl_{clock,lam0,lcdm,qsvar}.ini, s5_final_pk.ini.
Outputs: class-beam/output/s5{lamqs,lam0,lcdm,qsvar,final,ok15,ok30,ok60}_00_*.

## Method

Fluid is summed last in `perturbations_total_stress_energy`, so the
non-clock rho_plus_p_theta/shear are available there. When QS is
active the clock is slaved algebraically (state y[delta_fld,
theta_fld] then unused in the physics):

- Sigma = theta_f - 3Hc psi - 3phi' = 0 solved *exactly* for
  theta_f using the stage-4 phi' equation (mu = 1+3lam/2):
  `theta_f = 4.5 mu (a2/k2) RPT_other / [1 - 4.5 mu (a2/k2)(1+w)rho_fld]`.
  This is where the mu growth enhancement enters phi'.
- Euler QS: `delta_f = -(1+w)/cs2 * psi`, psi = phi - mu*4.5(a2/k2)shear,
  cs2 from w as in the BEAM_CLOCK patch. delta_p_fld keeps the stock
  exact-fluid formula applied to the slaved values.
- `perturbations_einstein` uses the slaved theta_f in the
  lam*theta_f/(2mu) term. In derivs the stiff exact clock derivatives
  are replaced by relaxation of the unused state toward the QS values
  at 10 Hc (keeps y synced; no discontinuity in phi, which stays the
  dynamical variable).

Trigger (defaults, env-tunable BEAM_QS_KH/OH/OK):
k/Hc > 10 AND omega/Hc > 50 AND (omega/k > 30 OR a > 0.01), with
omega^2 = cs2 k^2 [1 + lam k^2/(3 a^2 rho_fld_CLASS (1+w))] (stage 4);
KH/OH scaled 0.8 for a>0.5 so modes cannot switch back when Hc rises
in the DE era. The omega/k condition was forced by testing: switching
at omega/k ~ 5 in the radiation era drops a fast clock oscillation
that still carries an O(lam*theta_osc/omega) metric piece, giving
0.2-0.9% threshold jitter in P(k) at k=0.5-1 h/Mpc (not integrator
tolerance: tol_perturbations_integration 1e-4->1e-6 changed P by
<=0.0003%). omega/k peaks at z~100 and falls later, hence the a>0.01
release (matter/DE era; also keeps the switch sticky).

## Matching vs exact (gate: ~0.1% in P(k))

Production QS vs stage-4 exact no-QS, lam=2e-3, z=0 P(k)
(s5final vs s4midlam; runtime 52 s exact -> 6.6 s):

| k [h/Mpc] | 0.0001-0.005 | 0.01 | 0.02 | 0.03 | 0.05 | 0.07 | 0.08 |
|---|---|---|---|---|---|---|---|
| QS/exact-1 | 0.0000% | -0.011% | -0.042% | -0.018% | -0.008% | -0.005% | -0.003% |

Max on the k grid 0.063% (k=0.0166 h/Mpc, a late low-k switch);
k<=0.005 bit-identical (QS never triggers); k>=0.03 grid max 0.013%.
**Gate passes.** High-k convergence (no exact reference): production
(omega/k>30) vs omega/k>60 P(k): max 0.028% for k<=0.4 h/Mpc, 0.11%
to k=1.07 h/Mpc. C_ell threshold check (production vs KH=20/OH=100/
OK=60, l<=2000): EE max 0.00006% (primary polarization is effectively
exact — for CMB k the switch typically happens after recombination),
phiphi max 0.053% (l=22; <=0.010% for l>=701), TE <=0.025% of
sqrt(TT*EE), TT max 0.070% at l=1606. So the high-l TT lambda shift
(+0.16% there) carries QS uncertainty up to ~0.07% and is not a
precision number; the lensing and low/mid-l signals are far above
QS error.

## C_ell runs

clock.ini parameters (h=0.6736, omega_b=0.02237, omega_cdm=0.1200,
A_s=2.1e-9, n_s=0.9649, tau_reio=0.0544, m_ncdm=0.06), Newtonian,
use_ppf=no, tCl+pCl+lCl, l_max_scalars=2000, lensing=yes:
(a) lam=2e-3 exact+QS (1m52s), (b) lam=0 exact clock fluid (61 s),
(c) LCDM control, same h/omegas/A_s (3 s). Note (c) differs in
background: the clock has f_fld=0.48% in the radiation era and a
non-Lambda w(a); at fixed h/omegas 100 theta_* = 1.042977 (clock,
lam-independent) vs 1.044201 (LCDM), -0.117%, z_rec=1088.80 vs
1088.78, rs=146.92 vs 147.10 Mpc. A theta_* shift that size is
several times Planck's ~0.03% theta_* error *at fixed parameters* —
it would mostly be absorbed by h/omega refitting, which was not done.

### Pure lambda effect (a)/(b)-1, unlensed

- **TT**: -3.70% (l=2), -3.32% (5), -1.32% (10), -0.18% (30),
  -0.48% (100), -0.17% (220), -0.15% (500), +0.14% (1000),
  +0.33% (2000). Low-l ISW suppression, sub-0.5% elsewhere.
  Peaks unchanged: 221, 537, 816/815, 1131, 1429 (lam/lam0).
- **EE**: mostly <0.5% for l>=30 (+0.35% l=100, -0.43% 220,
  +0.29% 500, +0.11% 1000); reionization bump reshaped
  (-3.14% at l=10, +0.87% at l=5).
- **TE**: delta TE / sqrt(TT*EE) = -1.25% (l=10), +0.24% (100),
  -0.11% (300), -0.16% (800), +0.12% (1000) (percent-of-TE is
  meaningless near zero crossings).
- **Lensing phiphi**: +3.79% (l=2), +2.37% (30), +2.61% (100),
  +3.00% (500), +3.11% (1000), +3.18% (2000). Consistent with
  stage-4 P(k) +2.4-2.7% plus the mu factor in phi per unit delta
  (k2 phi ~ -1.5 mu a2 delta_rho): the cleanest lambda signature.
- Lensed TT/EE shifts are similar (TT -0.18% l=220, +0.22% l=1000,
  +0.29% l=2000).

Bin means (a)/(b): TT -1.09% (l=2-30), -0.38% (31-100), -0.23%
(101-300), +0.02% (301-700), +0.09% (701-1200), +0.13% (1201-2000);
phiphi +2.48% to +3.16% rising with l. Cosmic variance for a coherent
bin amplitude (f_sky=0.7): 5.46%, 1.76%, 0.60%, 0.27%, 0.17%, 0.11%
for those bins; per-l CV is 8.1% at l=220, 3.8% at l=1000.
Diagonal CV-only delta-chi2 (f_sky=0.7, l=2-2000, fixed params,
no noise, no refit): TT 3.3, EE 5.7 — i.e. the primary lambda signal
at lam=2e-3 is at most ~2 sigma CV-only and will shrink under refit
and Planck noise (Planck TT is roughly CV-dominated to l~1500, EE is
noise-dominated over much of the range, so real Planck errors are
larger). phiphi CV-only delta-chi2=1370 is *not* the relevant number:
Planck lensing reconstruction errors are far above phiphi cosmic
variance (few-% on the lensing amplitude), so a +3% phiphi shift is
order ~1 sigma of Planck lensing, not a detection. These Planck
comparisons are indicative only; no Planck likelihood/noise curves
were used.

### Vs LCDM control (fixed params; background + lambda)

(a)/(c): TT -3.72% (l=2), +0.12% (220), +0.60% (1000), +1.07% (1500),
-0.07% (2000); EE up to +/-2.2% at high l (+1.98% l=800, -1.52%
l=1500, +2.24% l=2000), dominated by the clock background/theta_*
shift, not lambda (lam0 vs LCDM EE is nearly the same); peaks shift
+0/+0/+2/+2/+2 in l (221, 537, 816 vs 814, 1131 vs 1129, 1429 vs 1427);
phiphi +2.2% (l=30) to +2.50% (l=2000) — clock background alone gives
-0.2 to -0.7% phiphi, lambda more than compensates. CV-only
fixed-param delta-chi2 vs LCDM (TT 67, EE 289) mainly prices the
un-refit theta_*/damping shift and must not be quoted as evidence
against the model.

## Caveats

- Exact+QS hybrid: QS is leading order in (Hc/k)^2 and (k/omega)^2
  with the dropped-oscillation error bounded empirically above
  (<=0.063% P(k) where exact exists; C_ell threshold spread <=0.07%
  TT, <=0.053% phiphi). Not fully exact at high k; high-l TT lambda
  shift is only ~2x its QS uncertainty.
- ICs still stage-4: adiabatic GR series + constraint-restoring
  O(lam (k tau)^2) clock-velocity shift; true O(lam) IC series and
  clock-in-rho_r series terms not implemented (stage-4 sensitivity
  <=0.012% in P(k) for the IC shift; low-l TT -3.7% should be read
  with that O(lam) IC caveat, though the shift is much larger).
- RSA/TCA/UFA stock approximations retained; phi' (and QS theta) use
  pre-RSA RPT as in stock CLASS. Flat only. delta_p_fld finite-
  difference ca2 residual as stage 4.
- Fixed parameters, no refit/likelihood: vs-LCDM shifts and CV
  delta-chi2 values are diagnostics, not constraints. Indicative
  Planck errors only (no noise curves). Lensing C_l^phiphi from
  CLASS linear sources (no nonlinear Halofit asked).
- lam=0 run is the exact clock fluid (use_ppf=no), not stage-2 PPF.

## Status

QS switch validated; C_ell TT/TE/EE/phiphi to l=2000 exist for
lam=2e-3 hybrid, lam=0 exact, LCDM. Headline: lambda's primary-CMB
effect is sub-0.5% (low-l TT ISW -3.7% at l=2), lensing potential
+2.4 to +3.2%; clock-vs-LCDM high-l differences are background/
theta_* dominated at fixed params. Next owed before any data claim:
parameter refit (at least theta_*-matched) + real likelihood.
Nothing published.
