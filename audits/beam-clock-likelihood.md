# Beam Clock likelihood (distance priors + BAO + growth)

Data: Planck 2018 distance priors Chen+ arXiv:1808.05724
R=1.7502±0.0046, l_A=301.471±0.090, ω_b=0.02236±0.00015,
corr (0.46,-0.66,-0.33); BAO 6dFGS/MGS DV/rd + BOSS DR12
DM/rd,DH/rd z=.38/.51/.61 (uncorrelated approx, stated);
growth BOSS fσ8 .4975±.0451/.4575±.0377/.4361±.0344.
Exact clock ρ(a) Eq.(1) δ0=1e-5, integrals (z*,zd fixed
1089.9/1059.9, rd LCDM 146.95 vs CAMB 147.10 validation
0.1%), vary H0,ω_c,σ8 (weak σ8 prior 0.811±0.02).

## Results
| model | χ² total | CMB | BAO | growth | H0 | ω_c | σ8 |
|---|---|---|---|---|---|---|---|
| ΛCDM | 11.37 | 0.84 | 9.31 | 1.16 | 67.88 | .1207 | .806 |
| Clock λ=0 | 11.40 | .85 | 9.33 | 1.16 | 68.03 | .1214 | .806 |
| λ=2e-3 | 11.42 | .86 | 9.33 | 1.17 | 68.04 | .1214 | .806 |
| λ=4e-3 | 11.45 | .86 | 9.33 | 1.19 | 68.04 | .1214 | .806 |

Δχ²(clock λ=2e-3 − ΛCDM)=+0.05. Statistically
indistinguishable on this data; no preference, no exclusion.
Extra parameters (λ,δ0,M vs Λ) mean AIC/BIC favor ΛCDM
by ~+4/+~8 — model is viable, not preferred.

Caveats, essential: distance priors derived in ΛCDM,
approximate for early clock radiation; BAO correlations
ignored; σ8 free/weak prior absorbs much of λ growth
(D0 +0.7% at 2e-3 in this ODE normalization) — a Planck
A_s prior / full CMB would constrain λ more, as arm2
fixed-grid bound λ≲3.9e-3 indicated. Likelihood here
tests consistency, not discovery. Claim level:
likelihood-consistent benchmark, not competitive-preferred.
Exact transfer + full Planck likelihood still owed.
