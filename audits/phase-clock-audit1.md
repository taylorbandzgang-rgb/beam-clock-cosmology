# Phase-Clock Cosmology — Audit 1 (analytic G0 + FLRW)

Date 2026-12-17. Scope: phase-clock-cosmology-scope.md, with
Claude edits (a) c_s derived for this action, (b) tensor speed
derived + PPN route, (c) triviality vs computed quantities.
Grid fixed in scope: beta=0, alpha in {0,1e-7},
lambda in {0,1e-3,1e-2}. No evolution, no retuning, no publication.
Numeric: phase_clock_audit1.py / _results.json.

## 0. Convention mapping (correction to scope)

(-,+,+,+), u_mu = -d_mu Phi/sqrt(-(dPhi)^2) (future-directed;
scope's sign was past-directed, quadratic invariants unchanged).
Healthy signs in our signature, derived below not imported:

S = M0^2/2 int sqrt(-g)[R + alpha a_mu a^mu
      - beta nabla_mu u^nu nabla_nu u^mu - lambda (nabla.u)^2]
    + int sqrt(-g)[-(drho)^2 - rho^2(dPhi)^2 - V(rho)] + S_m

Scope wrote -alpha a^2; in (-,+,+,+) a_mu is spatial, a^2>=0,
and -alpha would give negative khronon kinetic for alpha>0.
Literature (+,-,-,-) has a^2<=0, hence the flip. -beta and
-lambda are verified by tensor speed and scalar gradient below.

## 1. Tensor speed (derived)

TT h_ij on Minkowski, Phi=t: a_mu=0, nabla.u=0,
nabla_mu u^nu nabla_nu u^mu = (1/4) hdot_ij^2.
EH quadratic (M0^2/8)(hdot^2-(grad h)^2); beta term
-(M0^2 beta/8) hdot^2; Psi kinetic has no TT quadratic term.
Hence c_T^2 = 1/(1-beta), exactly. Beta=0 => c_T=1.
GW170817 squeeze on beta applies to this action unchanged.

## 2. Scalar sound speed for THIS action

Caveat stated first: Minkowski with rho0>0, Phi=omega t is a
test-field/decoupling background, not a self-consistent solution
(rotating Psi has energy ~2rho0^2 omega^2 and p~0 at omega=m;
a Lambda cancelling energy does not cancel pressure). Full
metric-mixed speed is a FLRW-perturbation (G4) calculation.
What is derived here is the exact fixed-background Phi mode,
which decides the alpha=0 kinetic question.

Phi=omega t+pi, rho=rho0: delta u_i=-d_i pi/omega,
a_i=-d_i pidot/omega, nabla.u=-grad^2 pi/omega,
beta term -> (grad^2 pi)^2/omega^2 (by parts). Quadratic:

L_pi = rho0^2 pidot^2 - rho0^2 (grad pi)^2
     + M0^2/(2omega^2)[ alpha (grad pidot)^2
                        - (beta+lambda)(grad^2 pi)^2 ]

Dispersion (beta=0):

omega_k^2 = [rho0^2 k^2 + M0^2 lambda k^4/(2omega^2)]
          / [rho0^2 + M0^2 alpha k^2/(2omega^2)]

- alpha=0: c_s^2(k)=1+(k/k_*)^2,
  k_*=sqrt2 rho0 omega/(M0 sqrt(lambda)). Finite. The rho^2
  kinetic DOES rescue the mode: standard khronometric at
  alpha=0 has no Phi kinetic term at all (instantaneous);
  here the clock propagates, kinetic supplied by charge sector,
  gradient increasingly supplied by lambda gravity.
- No ghost / no gradient instability for alpha,lambda >=0,
  rho0>0. lambda<0 would flip k^4 gradient: excluded sign.
- alpha=1e-7: UV c_s^2 -> lambda/alpha = 1e5 at lambda=1e-2
  (the imported formula recovered only as UV limit, not assumed).
  Kinetic crossover k ~ 2817 H0.
- rho mode (fixed bg, omega=m, V~m^2rho^2): canonical,
  c=1, mass from phase mixing in full system (radial 2m class);
  quartic/sextic inert unless rho~rho_* (see below).

DOF: 2 graviton + 1 Phi + 1 rho = 4 propagating. Lapse/
instantaneous mode is a constraint, non-propagating, adds no DOF.
Fixed charge does NOT remove a relativistic DOF (that is an NR
reduction statement). No Ostrogradski term: Phi equations contain
at most 2 time derivatives in khronometric form (u first
derivatives squared, reparameterization breaking is
lower-derivative rho^2(dPhi)^2). Hamiltonian count still owed
at G4, quadratic count clean.

## 3. Numbers at cosmological rho (named tuning)

Omega_Psi h^2=0.1200, H0=67.36: Omega_Psi=0.2645,
rho_Psi=9.71e-12 eV^4, rotating equilibrium
rho0*omega=2.20e-6 eV^2 (independent of m separately).
Tuning count: Q (or abundance) tuned by name; m and rho_*
remain free (2 numbers), rho0=2.20e-6 eV^2/m.

| lambda | k_*/H0 | c_s^2(k=100H0) | c_s^2(1 Mpc) | Friedmann factor |
|---|---|---|---|---|
| 0 | - (c_s=1) | 1 | 1 | 1 |
| 1e-3 | 28.2 | 13.6 | 2.5e4 | 1.0015 |
| 1e-2 | 8.91 | 127 | 2.5e5 | 1.015 |

So rho^2 omega^2 dominates kinetic at alpha=0 by construction,
but lambda dominates gradients on all sub-horizon scales
k >~ 9-28 H0. Clock mode is highly superluminal sub-horizon in
test-field limit (c_s~500 at 1 Mpc, lambda=1e-2). Superluminal
khronon is not per se a ghost/stop in this class, but Cherenkov,
strong-coupling and full metric mixing must be checked before
any G4 claim; the test-field speed may not survive mixing.

## 4. Exact current and ratio

Shift symmetry Phi->Phi+const exact. J^mu_total =
2rho^2 d^mu Phi + J^mu_kh, J_kh from varying
alpha a^2-beta(nabla u)^2-lambda(nabla.u)^2 w.r.t. dPhi
(u depends only on direction of dPhi, so J_kh is orthogonal
in the sense u_mu J_kh^mu contributions come only through
derivative terms; explicit covariant form is long and is
recorded operationally via its reductions):
- Exact FLRW / Minkowski background: u is fixed by foliation,
  khronometric action independent of Phi(t) rate =>
  J_kh = 0 on background. Ratio |J_kh|/|2rho^2 dPhi| = 0.
  Charge conservation is exactly d/dt(a^3 rho^2 Phidot)=0.
- Perturbations: J_kh/J_rho ~ (k/k_*)^2 in gradient sector,
  i.e. khronometric current dominates sub-horizon scalar
  gradients, rho current supplies kinetic/inertia. Recorded
  honestly: neither sector alone is the mode; "current
  fundamental" holds for clock existence/kinetic/charge,
  not for sub-horizon gradient dynamics. Stop 3 not triggered
  (rho is not spectator: alpha=0 mode vanishes without it),
  but the strong Beam claim is weakened at small scales.

## 5. FLRW

u=cosmic normal, a_mu=0, nabla.u=3H, beta invariant=3H^2.
Reduced gravity: -3M0^2(1+beta/2+3lambda/2)a^3H^2, so

3 M0^2 (1+3lambda/2) H^2 = rho_total   (beta=0)

G_c = G0/(1+3lambda/2); static local gravity has K=0 so
G_N=G0 at this order: mismatch is physical, 1.5% in H^2
(0.74% in H) at lambda=1e-2, 0.15% at 1e-3.
Psi: Q=a^3 rho^2 Phidot const (magnitude), energy
rhodot^2+Q^2/(a^6rho^2)+V(rho), p=rhodot^2+Q^2/(a^6rho^2)-V.
Charge barrier Q^2/(a^6rho^2) -> infinity as rho->0:
rho>0 protected for Q!=0, clock defined. Equilibrium
Phidot~m, w_Psi~0 (dust-like) for V~m^2rho^2; charge-dominated
early regime w->+1 if rho frozen, sextic only if rho~rho_*.
BTR-A shape inert unless rho_* chosen ~rho0(m) — that would be
an extra stated tuning, not assumed here. Lambda (cosmological)
still present; isotropy ansatz, no R2/origin claim.

## 6. PPN / G1 deliverable route

Derived: c_T=1 (beta=0). alpha=beta=0: standard preferred-frame
alpha1=alpha2=0 (both proportional to alpha,beta in khronometric
PPN), lambda alone does not enter static 1PN metric (K=0 static,
velocity terms higher order to verify). Psi corrections scale
as rho_Psi,local/(M0^2 k^2) / rho0^2/M0^2 class — rho0/M0 =
9e-12 (m=1e-22 eV) to 9e-43 (m=1 GeV), negligible in solar system
unless m ultralight and local condensate enhanced (stated check).
alpha=1e-7 arm: literature alpha2~-alpha/2 class => ~5e-8,
inside |alpha2|<=1e-7 but coefficient must be re-derived.
Exact G1 calculation plan (owed, not claimed done): 1PN expansion
of this action with Phi=omega t+pi, rho=rho0+delta rho, moving
source, solve pi/delta rho constraints, read alpha1,alpha2,gamma.
No screening invoked.

## 7. Triviality test (computed, not bound alone)

lambda=1e-2: 1.5% Friedmann G mismatch, c_s^2=127 at k=100H0,
dust-like charge fluid with Jeans scale set by m (not yet
computed coupled). lambda=1e-3: 0.15% G, c_s^2=13.6 at 100H0.
These are falsifiable differences above CMB/BBN percent reach
at 1e-2, marginal at 1e-3; lambda=0 is exactly GR+complex
scalar (relabel point, recorded). Triviality stop NOT triggered
for lambda>0 grid, but 1e-2 may already be in tension with
percent G-mismatch bounds (indicative 1.8% class, to verify
against this action in G3) and superluminal scalar may be
excluded/strongly coupled once mixing is included.

## Verdict

**Framework alive at Audit-1 scope, conditionally.** No ghost,
c_T=1, clock kinetic rescue real at alpha=0, rho>0 protected,
J_kh=0 on background, non-trivial computed signatures at
lambda=1e-3..1e-2. Not a working cosmology yet: full FLRW
perturbation mixing (does superluminal test-field c_s survive,
anisotropic stress, Jeans), 1PN PPN derivation, G3 eras with
G_c, and m/rho_* choice are all owed. Biggest risk moved from
triviality to perturbation health/exclusion.
