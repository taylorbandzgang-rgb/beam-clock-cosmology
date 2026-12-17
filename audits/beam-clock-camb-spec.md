# Beam Clock Cosmology — CAMB/Boltzmann Spec (not run)

Date 2026-12-17. Model: beam-clock-cosmology-paper.md.
Benchmark δ0=1e-5, Q>0, λ∈{1e-3,1e-2}, α=β=0, no Λ,
P(X)=-X+X²/(2M⁴), a³(y-1)√y=Q. Stops fixed below before run.

## What CAMB/CLASS can do natively
- Background dark energy with tabulated w(a) / rho_DE(a):
  YES (CAMB DarkEnergyEqnOfState w(a) spline; CLASS
  fluid). Clock rho(a) exact from Eq.(1), w: 1/3 early ->
  0.2399 z=100 -> -0.99996 today. Caveat: w crossing is
  NOT phantom (w>-1), safe; early radiation-like part must
  not be double-counted as Neff — either in rho_DE(a) full
  history (preferred) or ΔNeff~0.03 approximation (control).
- Neff, standard recombination, lensing, matter power: YES.
- DE perturbations with constant c_s²: partially (PPF /
  fluid). Clock c_phi²=5e-6 today, time/scale dependent
  with k⁴ λ term: NOT native.
- Modified Poisson μ=1+3λ/2=1.015, anisotropic stress,
  horizon Jeans mode Γ=0.10H k<2.9H: NOT native. Needs
  MG code (MGCAMB/ISiTGR, CLASS hi_class/mgclass) or custom
  source modification. μ here is constant in time/scale at
  subhorizon (stated approximation from audit; horizon
  regime differs) — implementable as μ(a,k)=1.015 test arm,
  but that is not the full theory at k~H.

## Three arms (in order, labelled honestly)
1. **Background-only CAMB:** rho_clock(a) exact, smooth DE,
   μ=1. Tests theta*, r_drag, D_A, damping, ΔNeff class.
   Expected near-LCDM (H(z) +0.059% z=1100). Pass here is
   necessary, not sufficient.
2. **MG arm:** MGCAMB/hi_class-style μ=1.015 (and 1.0015),
   Σ stated (derive lensing Σ from ADM before run — do not
   assume Σ=μ), smooth clock. Tests fσ8, lensing, ISW from
   μ alone.
3. **Full custom:** clock perturbation δΦ with mixed ADM
   dispersion (negative k<2.9H, k⁴ subhorizon), gauge-
   invariant, in CLASS custom or own Boltzmann-lite for
   low-l. Only this tests horizon mode / ISW honestly.
   Hardest; no claim from arms 1-2 about horizon mode.

## Inputs / controls
Planck-class Ωb h²=0.02237, Ωc h²=0.1200, H0=67.36,
T0=2.7255, Neff=3.044 (G3 scaffold; CAMB 2.0.5 control
z_drag=1059.93 r_drag=147.10). Two normalizations both
reported: fixed primordial As, and refit (theta*/As).
LCDM control same code/inputs every arm.

## Observables
theta*, r_drag, z*, C_l TT/TE/EE low-l ISW (l<30),
lensing C_l^phiphi, P(k), fσ8(z=0,0.5,1), H(z), D_A.
Report shifts vs LCDM control in units of Planck/DESI
errors (cite at run; indicative: theta* 0.03%, fσ8 few %).

## Stop conditions (fixed now)
1. Arm1 theta*/r_drag shift >3σ Planck after refit: boundary
   at benchmark.
2. Arm2 fσ8/lensing >3σ cited data at λ=1e-2: λ=1e-2
   excluded (λ=1e-3 may survive as near-relabel, say so).
3. Arm3 horizon mode ISW low-l excess > cosmic variance +
   cited bound, or instability growth in transfer > stated:
   boundary.
4. Numerical instability traced to theory (not code) at
   claimed scales: boundary, not patch.
5. All arms indistinguishable <0.1σ for all λ: relabel.
6. Σ/μ derivation shows audit μ wrong at horizon: correct
   paper before any likelihood claim.

## Not claimed
No likelihood until arms run; no MCMC in first pass
(fixed-parameter shifts first). No publication without
Domenic approval.
