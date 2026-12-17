# Phase-Clock — Clock-Kinetic Structural Test

Date 2026-12-17. Claude chose this lever; Domenic authorized
letting Claude choose. Analytic ADM derivation (sympy),
script phase_clock_kinetic_test.py + JSON. No publication,
no retuning beyond the stated general class.

## Question
Was c_s^2=-lambda/(2+3lambda) structural to phase-clock,
or can a healthy general clock kinetic P(X,rho),
X=-(dPhi)^2/2, flip the mixed gradient sign ghost-free?

## Derivation (exact quadratic, H retained)
Unitary gauge Phi=Phi(t), spatial gauge as before, beta=0.
General clock enters ADM only through lapse:
sqrt(h) f(N), f=N P(X0/N^2), f(1)=p, f'(1)=-e,
  F := f''(1) = 2X(P_X+2X P_XX) = (e+p)/c_phi^2  (>0 healthy;
  ghost condensate P_X=0 included, F=4X^2 P_XX)
plus alpha lapse gradient. s=2+3lambda, G=F+alpha M0^2 k_p^2,
D=lambda G+2s M0^2 H^2. Eliminating shift and lapse exactly,
per a^3:
  L_C = M0^2 s G/D Cdot^2 + 4s H M0^4 k_p^2/D C Cdot
        + M0^2 k_p^2 (D-2 lambda M0^2 k_p^2)/D C^2
(C Cdot term integrated by
parts with a(t), H(t), k_p(t), F(t) time dependence kept —
dropping it gives wrong GR limit). Background: e=3s M0^2 H^2/2,
Hdot=-(e+p)/(s M0^2).

Checks that pin the algebra:
- lambda=alpha=0: omega^2 = c_phi^2 k^2 exactly (GR k-essence).
- F=0, alpha>0: omega^2/k^2 -> lambda(2-alpha)/(s alpha),
  standard khronometric sound speed, recovered not imported.
- F_eff >> M0^2 k^2, c_phi^2->0: omega^2/k^2 -> -lambda/s,
  the perturbation-audit instability.

Alpha=0 dispersion (q=dlnF/dlna, exact form in script):
  omega^2/k^2 ~= c_phi^2(eff) - lambda/s + 2 lambda M0^2 k^2/(s F)
up to O(H^2/F, lambda) coefficients stated in script.
**Sign is controlled by F, not lambda alone.**

## Why BTR-A v1 failed, precisely
Radial mode s in unitary gauge: L_s = sdot^2-(k^2+mu^2)s^2+J n s,
mu^2=V''/2-w^2, J=-4 rho0 w^2 canonical. Integrating s:
  F_eff(k) = F + J^2/[2(k^2+mu^2)]
BTR-A: mu^2=0 at equilibrium, so F_eff=2rho0^2w^2+8rho0^2w^4/k^2
huge for k<<m, c_eff^2~k^2/m^2 << lambda. That, not lambda
itself, forced -lambda/s. Claude's structural argument holds
for dust-like clocks (c_eff^2 << lambda, F_eff >> M0^2k^2),
not for the whole class. Rho-dependent lambda still cannot
fix it (sign algebraic in lambda at fixed F_eff); larger
alpha still PPN-dead. Clock kinetic/radial stiffness can.

## Healthy window (computed, grid lambda=1e-3,1e-2)
omega^2/k^2 at k/H=3,10,100,1000:
- Canonical clock c_phi^2=1, F=3 M0^2H^2, lambda=1e-2:
  1.010, 1.309, 33.8, 3285. Positive, no ghost
  (kinetic M0^2 sF/D>0). lambda=1e-3: 1.001,1.031,4.33,334.
- K-essence c_phi^2=0.01, F=300 M0^2H^2, lambda=1e-2:
  0.0053, 0.0083, 0.333, 32.8. Positive (c_phi^2 >~ lambda/s).
- BTR-like F_eff=1e6 M0^2H^2: -0.00492... instability recovered.
Condition in words: c_eff^2 + 2lambda M0^2k^2/(sF_eff) > lambda/s
on claimed scales. Explicit U(1) realization: phase clock
with steep radial potential mu^2 >> w^2 (rho frozen,
F_eff ~= F(1+4w^2/mu^2)), current J=2rho0^2 dPhi + J_kh
conserved, beta=0 => c_T=1, alpha=0 PPN indicative as before
(full 1PN still owed).

## Costs — severe, stated before any revival claim
1. **Clock cannot be the dark matter.** Dust requires
   c_eff^2 << 1 and radial adiabaticity, exactly the unstable
   corner. Separate CDM required; clock is framework/time
   sector only. BTR-A potential as used is out.
2. **Superluminal k^4 dispersion:** omega^2 ~ 2lambda M0^2 k^4/(sF)
   sub-horizon. c_eff^2=34 at k=100H, 3285 at 1000H
   (lambda=1e-2 canonical). Preferred foliation, so not a
   causality ghost, but Cherenkov/strong-coupling cutoff must
   be derived; F << M0^2H^2 makes kinetic tiny and cutoff low.
3. **Background eras problem:** F=O(M0^2H^2) with c_phi^2=O(1)
   means e+p=O(M0^2H^2) — clock carries order-one enthalpy,
   not Lambda, not dust. Frozen-rho canonical phase is stiff
   (e_kin ~ a^-6), BBN-excluded unless today negligible, which
   reintroduces strong coupling. A viable v2 needs P(X,rho)
   whose F tracks H^2 through eras (tracking k-essence /
   near-ghost-condensate, noting exact ghost condensate has
   P_X=0 = vanishing background current, relabel risk), or
   claim only a late-time epoch. This is the likely kill.
4. Tuning: lambda, F scale/c_phi, radial stiffness mu, rho0,
   separate CDM+Lambda(or V0). More postulates than v1, named.

## Verdict
**Sign NOT structural to phase-clock class. Stop 1 of Claude's
test triggered in the positive direction: healthy clock
kinetic with positive mixed gradient exists on the grid, so
candidate is revived conditionally — as a stiff/tracking
clock framework with separate dark matter, not BTR-A dust.**
Not a working cosmology: next audit must be background eras
+ strong-coupling/Cherenkov + full 1PN, with an explicit
P(X,rho) (not just F), stop conditions: F cannot track
without unnamed tuning, BBN stiff exclusion, cutoff below
claimed scales, P_X=0 current vanishing, or PPN fail =
boundary. No evolution run here, nothing published.
