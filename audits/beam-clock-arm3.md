# Beam Clock Arm 3 — horizon mode / ISW (Boltzmann-lite)

2026-12-17. Benchmark λ=2×10⁻³, δ0=1e-5, α=β=0.
Script beam_clock_arm3.py + beam_clock_arm3_results.json.
No publication.

## Approximation level (honest)
NOT custom CAMB/CLASS. Linear fluid system in conformal
time: CDM + clock fluid (exact w(a), c_phi²(a) from Eq.1),
khronometric mixed dispersion
c_eff²=c_phi²−λ/s+2λk_p²/(sF/M0²) in clock gradient term
only (k⁴ is metric, not fluid friction — putting it in
friction is wrong and blows up; corrected), quasi-static
Poisson with μ=1+3λ/2, Φ=Ψ, adiabatic IC z=50
(δ_x=(1+w)δ_c). Horizon relativistic corrections to
Poisson/gauge are O(1) at k~H, so numbers there are
order-of-magnitude; signs/magnitudes, not likelihood.
Full gauge-invariant CLASS implementation still owed for
journal-grade claim.

## Instability cumulative (exact dispersion integral)
Negative band only k≲3H0 comoving, onset late
(a=0.17 at k=0.1H0, 0.37 at k=H0; k≥3H0 never negative).
∫Γdt = 0.005 (k=0.1), 0.014 (0.3), 0.026 (1) e-folds.
**Growth factor ≤1.026. No blowup** — Γ~0.03-0.045H for
under one Hubble time is a few-percent mode, not an
instability in any observational sense. No ghost
(kinetic >0 as before); gradient-negative band real but
cumulatively negligible at benchmark.

## Potentials / ISW (vs LCDM same code/IC)
| k/H0 | Φ0 ratio | ISW ampl. ratio z2->0 | clock source today |
|---|---|---|---|
|0.3|1.021|0.966|1.0%|
|1|1.021|0.966|1.0%|
|3|1.017|0.978|0.66%|
|10|1.009|1.000|0.02%|
|30|1.009|1.000|0.02%|

Clock clustering + μ slightly deepens potentials and
*reduces* late ISW decay by ~3.4% at horizon scales
(not an excess). Low-l TT: ISW is ~5-15% of C_l at
l<30, so ΔC_l/C_l ≲0.5%, vs cosmic variance
sqrt(2/(2l+1)) = 63% (l=2), 22% (l=10), 13% (l=30).
**ISW stop not triggered by >20x margin.** Fixed-IC
normalization; As refit absorbs part of Φ offset.

## Verdict
**Arm 3 PASS at Boltzmann-lite scope.** Horizon mode
does not kill λ=2×10⁻³; it is also not a detectable
falsifier (relabel pressure: distinguishing power remains
μ=Σ growth/lensing +2.55% and early clock radiation,
not ISW). Stops: ISW excess NO, cumulative blowup NO,
indistinguishable only in ISW channel, not model-wide.

Owed before journal: gauge-invariant full transfer
(CLASS custom), likelihood, nonlinear caustics.
For arXiv preprint: arm-3 lite + stated approximation
is defensible; do not claim exact C_l.
