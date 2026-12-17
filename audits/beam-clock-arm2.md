# Beam Clock Arm 2 — μ/Σ growth and lensing

Date 2026-12-17. Script beam_clock_arm2.py + JSON verified.
Clock background = arm-1 refit (H0=67.777, Ωm=0.3113,
exact ρ_clock(a) table), δ fixed at recombination
(a=1/1100), subhorizon linear growth. No publication.

## Σ derivation (not assumed = μ)
ADM: M0²/2 N√h[R3+Kij²−(1+λ)K²]+clock f(N)+matter,
α=β=0. Quasi-static subhorizon k≫H:
- Static/leading-k constraints contain R3 and matter only;
  λK² is time-derivative (H²/k²) and clock lapse-mass
  F/(M0²k²)=0.0017 at k=100H. Hence Poisson equation
  uses **local G_N=G0, not G_c**, and traceless spatial
  equation has no leading anisotropic stress
  (λK Kij traceless part H/k-suppressed): Φ=Ψ at leading k.
- Friedmann instead: 3M0²(1+3λ/2)H²=ρ. Writing sources
  in MG convention (3/2)ΩmH²δ therefore gives
  **μ_MG = Σ_MG = 1+3λ/2**, equality derived, corrections
  O(H²/k², F/M0²k²) — horizon regime differs (arm 3).
  Physical statement: G_N unchanged, cosmic density for
  given H² higher. E_G / Σ/μ = 1: growth and lensing move
  together, unlike f(R)/anisotropic-stress models. That
  correlation is the falsifier, not E_G deviation.

## Results
| λ | μ=Σ | D0 | fσ8 z0/.5/1 | σ8 | S8 | lensing P z~2 |
|---|---|---|---|---|---|---|
|1e-3|1.0015|+0.56%|+0.65/+0.63/+0.60%|0.8156|0.8308|+1.27%|
|1e-2|1.015|+5.72%|+6.69/+6.42/+6.19%|0.8574|0.8734|+13.3%|

Control same background σ8=0.8110, S8=0.8262. Cumulative
growth matters: 1.5% source since recombination is not a
1.5% σ8 shift (earlier +3.6% analytic estimate superseded
by this ODE at stated initial condition). Indicative errors:
Planck σ8 ±0.006 (0.7%), S8 ±0.013; DES-class S8 ±0.017,
fσ8 few %, CMB lensing amplitude ~2-3%.

## Stops / verdict
- **λ=1e-2: stop 2 triggered at fixed grid.** σ8 +5.7%
  (~7σ Planck σ8 error, S8 0.873 vs Planck/DES far low),
  lensing power +13%. Caveat honestly: full likelihood
  refit (Ωm, As, tau, physical-density mapping G_c vs G_N)
  will absorb some — Audren-class 1.8% discrepancy bounds
  suggest borderline rather than 7σ final — but As would
  need ~−11% to absorb σ8 alone, beyond CMB amplitude
  degeneracy. Excluded-class unless full MG likelihood
  demonstrates rescue; do not claim λ=1e-2 viable.
- **λ=1e-3: pass.** All shifts ≤1.3%, within errors.
  But relabel pressure: <1σ distinguishing power today;
  Euclid/DESI+CMB-S4-class percent growth/lensing could
  see μ=Σ=1.0015 correlation only marginally.
- Intermediate λ ~2-3e-3 would be the testable edge —
  NOT run/retuned here (grid fixed); needs re-scope decision.

Verdict: **framework alive at λ=1e-3, λ=1e-2 benchmark
boundary at arm-2 scope.** Paper must be corrected:
λ=1e-2 growth prediction is a problem, not a selling point.
Arm 3 horizon mode still owed. No publication.
