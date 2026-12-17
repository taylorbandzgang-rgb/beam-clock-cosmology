# Beam Clock Stage 4 — Exact λ CLASS Patch (Newtonian), Validated at Low/Mid k

2026-12-17. Derivation clean, C patch implemented and built, λ=0
bit-identical, λ=2e-3 P(k) sensible to k=0.08 h/Mpc. No C_ell run
or claimed. Not published. Script: class_stage4_check.py (sympy).
Patch: class-beam/source/perturbations.c, env-gated `BEAM_LAMBDA`
(value), requires `gauge=newtonian`, `use_ppf=no`, flat.

## Important correction to stage 2

CLASS default is `use_ppf=yes` (input.c), and clock.ini did not turn
it off. So stage-2 perturbations were **PPF**, and the exact-fluid
cs2 patch (inside `use_ppf==_FALSE_` branches) was never exercised.
Stage-2 background validation stands; its TT/P(k) are PPF-approximation
numbers, not exact λ=0 k-essence. Exact fluid (use_ppf=no, Newtonian)
vs stage-2 PPF P(k): -0.020% (k=0.001 h/Mpc), -0.266% (0.01),
+0.166% (0.05), +0.091% (0.1), +0.226% (0.2). Small, but the label
in class-stage2.md ("EXACT lambda=0") is wrong for perturbations.

## Conventions / normalisation

CLASS Newtonian ds2=a2[-(1+2 psi_CL)dtau2+(1-2 phi_CL)dx2]:
phi_CL = stage-3 psi, psi_CL = stage-3 A. theta_CL = a theta_cosmic
(verified: dust thetadot=-2H theta+k2A/a2 -> theta'=-Hc theta+k2 psi_CL).
Hc=a'/a. CLASS rho = rho_phys/(3 M_eff^2) (H^2=sum rho_CLASS), where
at fixed H(a)/Omegas, M_eff^2 = mu M0^2, **mu=1+3λ/2** (Friedmann
3M0^2 mu H^2=rho_phys). Clock: u=Phi_dot cosmic (not EOS w),
pi = a u theta_fld/k2 (from momentum density: clock term a P_X u pi/(2M0^2)
= mu*1.5 a2/k2 (rho+p)_CL theta_fld), delta_fld = delta_rho_P(X)/rho_cl,
Sigma := a sigma_1 = theta_fld - 3Hc psi_CL - 3 phi_CL'.

## Exact patch equations (all species, shear retained)

1. **Anisotropic** (λ sector has none, stage 3; M0 vs M_eff gives mu):
   `psi_CL = phi_CL - mu*4.5*(a2/k2)*rho_plus_p_shear_CLASS`
   Total slip is from neutrinos/photons etc., scaled by mu. A=psi only
   for clock+dust.
2. **Momentum / phi'**: stage-3 2M0^2(psidot+HA)-M0^2 λ sigma
   = P_X u pi + a2/k2 sum(rho+p)theta_cos, with sigma containing phi',
   collapses exactly (the mu's cancel):
   `phi' = -Hc psi_CL + 1.5*(a2/k2)*rho_plus_p_theta_CLASS + λ theta_fld/(2 mu)`
3. **Clock continuity only** (Euler unchanged): λ enters pi eom via
   3Hdot M0^2 λ k2 pi/(a2 u2) - M0^2 λ k2 sigma/(a2 u). With
   q=pi_dot-uA (Adot cancels exactly, so no psi' needed):
   `delta_fld' = CLASS_std + λ/(3 mu rho_fld_CLASS) *
      [3 Hdot_cos theta_fld - (k2/a2) Sigma]`, Hdot_cos=H_prime/a.
   **Euler theta_fld' is the standard CLASS fluid equation exactly**
   (kinematical identity for theta=k2 pi/(a u)); sympy: theta'-CLASS_std=0,
   extra-claim=0, Adot coeff=0 (class_stage4_check.py, general P(X),
   PXXX retained, ca2=cs2 for P(X)).
4. **00 constraint** (stage-3 A eq generalised: lapse eq sees only
   rho_ext, delta_rho_ext; background cancellations exact):
   `k2 phi + 3Hc(phi'+Hc psi_CL) = 1.5 Hc λ Sigma - 1.5 mu a2 delta_rho_CLASS`
   λ=0 reduces exactly to CLASS's commented constraint
   phi=-1.5 a2/k4 (k2 delta_rho+3Hc RPT) — sign check passed.
   QS: k2 phi ~= -1.5 mu a2 delta_rho, i.e. mu=Sigma=1+3λ/2 vs CLASS
   fractions, as stage 3.

No effective fluid, no negative rho_eff, no new state variable:
(delta_fld,theta_fld) are the exact clock DOF.

## Constraint / ICs

CLASS integrates phi dynamically; constraint is not automatic — it
must hold initially, then Bianchi preserves it (up to CLASS's
RSA/TCA/UFA approximations, retained unchanged; phi' is computed
before the RSA RPT update, as in stock CLASS, radiation then tiny).
GR adiabatic ICs violate the exact constraint by, if GR constraint
held, `V = -1.5 λ k2 phi` exactly (sympy; leading Hc^2 terms cancel —
adiabatic delta=-2phi and phi unchanged at leading order). Forcing
phi->mu*phi would satisfy the constraint given frozen species but
excites a non-adiabatic metric offset (phi' != 0 superhorizon), so
instead the patch restores the constraint by an O(λ(k tau)^2)
clock-velocity shift in perturbations_initial_conditions, keeping
phi/densities adiabatic. Sensitivity: disabling it
(BEAM_LAMBDA_NOIC=1) changes P(k) by <=0.012% (k<=0.03), so this
choice is not driving results. Pre-existing IC truncations remain:
clock not counted in rho_r/fracnu in CLASS series (f_cl,early=0.48%),
O(k tau)^2 / om*tau series, clock (k tau)^2 coefficient changed
O(λ/f_cl) in true series (not implemented; total effect O(λ(k tau)^2)
at start, k tau~0.07). delta_p_fld: exact P(X) is cs2*delta_rho;
CLASS (cs2-ca2) term is analytically zero, residual only from
finite-difference dw/da in stage-2 background patch.

## C diff (stage-4 part; full git diff in class-beam)

Three env-gated blocks in source/perturbations.c:
- IC (~6574): constraint-restoring theta_fld shift (above).
- perturbations_einstein Newtonian (~7643): psi with mu shear;
  phi' + λ theta_fld/(2mu); abort if use_ppf.
- perturbations_derivs fluid (~11195): continuity extra term (above);
  abort if not Newtonian.
Background untouched (fixed Omega/H0: λ only rescales M0).

## Validation (clock.ini params, Newtonian, use_ppf=no, mPk, z=0)

- **λ=0**: BEAM_LAMBDA=0 P(k) file **bit-identical** to env-unset
  (diff empty), k to 0.2 h/Mpc. (Exact-fluid λ=0, not stage-2 PPF — see above.)
- **λ=2e-3, P(k)/P_λ0(k)-1**: k=0.0001 -0.591%, 0.0005 -0.431%,
  0.001 +0.044%, 0.002 +1.218%, 0.005 +1.861%, 0.01 +1.882%,
  0.02 +2.174%, 0.03 +2.392%, 0.05 +2.605%, 0.07 +2.688%, 0.08 +2.744%
  (h/Mpc). Horizon-scale suppression -> subhorizon enhancement, no blowup.
- **QS mu check**: mu=1.003 constant-mu growth ODE on CLASS background
  gives P +2.23% (from a=1e-3) to +2.59% (a=3e-4); CLASS +2.39-2.74%
  at k=0.03-0.08 (earlier entry at higher k) — consistent with mu=1.003,
  not mu=1 or 1.006. λ=1e-3 gives roughly half (+1.19% at 0.03,
  -0.296% at 0.0001): linear in λ as expected.
- **Convergence**: tol_perturbations_integration 1e-4 -> 1e-6 changes
  low-k λ=2e-3 P by <3e-5 %. ndf15 implicit evolver handles low/mid k.

## Obstruction remaining: stiffness, not derivation

Clock omega_conf^2 ~= cs2 k2 + λ k4 cs2/[3 a2 rho_fld_CL (1+w)].
Worst at z~100 (f_fld=1.6e-4): k=0.1/Mpc omega/Hc~6000, omega/k~77;
z=1100 k=0.1 omega/Hc~163; today k=0.1 omega/k~4.9. Runtime:
k_max=0.03 h/Mpc 4 s, 0.08 h/Mpc 52 s, 0.2 h/Mpc did not finish
in >122 s (killed). Full CMB l_max=500 / P(k) to 1 h/Mpc needs the
QS switch: attractor Sigma->0 (theta_fld->3Hc psi+3phi'),
delta_fld->-(1+w)/cs2 * psi [1+O(Hc2/k2)], clock clustering
negligible vs matter subhorizon; match where omega/Hc and k/Hc large,
verify against exact runs at k=0.03-0.08 before any C_ell.
Low-l C_ell may be feasible exact but was NOT run here.

## Status

Exact λ equations in code and validated at low/mid k for P(k).
Not yet: QS switch, high-k, C_ell, likelihood, true O(λ) IC series,
curvature K!=0. No fake C_ell; nothing published.
Files: class-beam/s4_*.ini, output/s4low*/s4midlam_*/s4l0_*,
class_stage4_check.py.
