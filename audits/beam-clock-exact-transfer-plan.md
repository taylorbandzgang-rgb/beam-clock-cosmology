# Beam Clock — exact gauge-invariant transfer (custom CLASS): feasibility and plan

2026-12-17, step (c) after (a) arm-1 reporting and (b) Σ
derivation (paper v1.3). **Status: NOT implemented. Arm-3
lite is not cited as exact evidence anywhere.** This file
assesses feasibility honestly and specifies the exact work.

## Why native CLASS/CAMB cannot do it
1. Fluid DE (w(a), c_s²(a)): clock dispersion is
   ω²=c_φ²k²−[λ/s]k²+2λM₀²k⁴/(sF) class — k-dependent,
   k⁴ metric term, negative band k≲3H. No c_s²(a) reproduces it;
   a c_s²(a,k) hack in fluid eqs puts metric k⁴ in fluid
   friction/pressure incorrectly (arm-3 already found this blows up).
2. MG μ/Σ (hi_class / MGCLASS): μ=Σ=1+3λ/2 is only the
   quasi-static subhorizon limit (paper §7 derivation,
   corrections F/(M₀²k_p²)=0.17 at k=10H, O(1) at horizon).
   The horizon mode/ISW question lives exactly where QS fails.
3. Scalar-field CLASS (P(X) / quintessence): gives clock
   without λ(∇·u)². λ term modifies Einstein equations
   themselves (ADM: −(1+λ)K²), not just a stress-energy.

## Exact implementation (the only verdict-changing test)
Gauge choice: unitary gauge is natural for derivation
(Φ=Φ(t), ADM, lapse/shift constraints exact, §5/kinetic
test) but CLASS is synchronous/Newtonian with photon
Boltzmann hierarchy. Two routes:

**Route 1 (recommended): modify CLASS in Newtonian gauge.**
- Background: exact Eq.(1) ρ_clock(a), Friedmann
  3M₀²(1+3λ/2)H²=ρ_tot — note H(a) mapping: physical
  densities vs fractions must be explicit (paper §7 step 4);
  CLASS background module patched, not w(a) table alone.
- Perturbations: add δΦ as scalar DOF with P(X) stress-energy
  PLUS λ(∇·u)² contribution to Einstein eqs. u_μ from ∂Φ;
  linearize ∇·u in Newtonian gauge (contains δΦ̇, k²δΦ/Φ̇,
  Φ,Ψ,Φ̇_metric). Equations are 2nd order in time, up to
  k⁴ spatial after constraint elimination — must be derived
  symbolically (sympy/xAct) and checked against three known
  limits before coding: (i) λ→0 = GR k-essence ω²=c_φ²k²;
  (ii) QS subhorizon = μ=Σ=1+3λ/2, Φ=Ψ; (iii) ADM unitary
  dispersion of kinetic test. Any implementation not passing
  all three is wrong, regardless of C_ℓ output.
- Initial conditions: adiabatic, early clock radiation-like
  (w=1/3, c_φ²→1/3 early) — series solution with λ corrections;
  isocurvature mode stated/excluded explicitly.
- Photons/baryons/neutrinos: untouched CLASS hierarchy,
  coupled only via metric. This is why CLASS, not homebrew.

**Route 2: unitary-gauge homebrew + CLASS photons.** Rejected:
gauge transformation of hierarchy + recombination is more
error-prone than Route 1.

## Feasibility / effort (honest)
CLASS not installed in this environment; C codebase patch
(background + perturbations + IC), symbolic derivation,
three-limit validation, convergence at k⁴ stiff scales
(superluminal clock: timestep/accuracy at high k, likely
need QS switch above stated k with matching). Realistic:
multi-day careful work by a human+AI pair, not a one-session
safe deliverable. A rushed version would produce numbers
nobody should trust — worse than arm-3 lite honestly labelled.

## Implementable intermediate (not exact, do not oversell)
Exact linear Newtonian-gauge CDM+clock+metric ODE without
photons, λ in Einstein eqs as derived above, z=50→0:
removes QS Poisson error, tests horizon potentials/ISW
source gauge-consistently, but no C_ℓ (no recombination/
projection done properly). Worth doing only as Route-1
validation harness (limits i–iii), not as a verdict.

## Stops fixed for exact run
1. Three-limit validation fails → code wrong, no verdict.
2. Low-ℓ ISW excess or horizon growth >3σ vs Planck
   (cosmic variance included) at λ=2×10⁻³ → boundary.
3. θ*/r_drag/σ₈ after full refit (ω_b,ω_c,H₀,A_s,τ,n_s
   floated, mapping explicit) >3σ → boundary.
4. Indistinguishable from ΛCDM at all allowed λ in
   growth+lensing+CMB → relabel.
Prediction on record from lite: small ISW reduction, not
excess; ∫Γdt≤0.026. Exact run may overturn it — that is
the point.

## Verdict until then
Benchmark: analytic + CAMB background + QS growth scope.
Horizon/ISW: order-of-magnitude estimate only.
