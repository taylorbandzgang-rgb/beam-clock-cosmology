# Custom CLASS Beam Clock — Stage 1

2026-12-17. No C_ell, no fake transfer. CLASS public cloned
to class-beam/ (source/background.c, perturbations.c etc
identified; NOT built/run this session).

## Key simplification found
Newtonian gauge ds2=-(1+2A)dt2+a2(1-2psi)dx2,
clock phi(t)+pi, w=phidot>0. Sympy exact linearization
(class_stage1_symbolic.py/.json):
  div u = 3H + k^2 pi/(a^2 w) - 3H A - 3 psidot
  delta X = w(pidot - w A)
No pidot/piddot in div u — lambda term is first-order in
time in these variables, not Ostrogradski.

## First-order form for patching
S_lambda = -(M0^2 lambda/2) int sqrt(-g)(div u)^2
 = M0^2 lambda int sqrt(-g)[ u^mu d_mu sigma + sigma^2/2 ]
(auxiliary sigma, eom sigma=div u, integration by parts).
This avoids second derivatives in CLASS: new variables
pi, pidot, sigma (constraint/auxiliary), background sigma=3H.

Quadratic lambda+P(X) action derived symbolically in
Fourier space: class_stage1_action.py/.json (L1, L2 exact
in A,psi,pi,pidot,sigma,sigmadot; P0,PX,PXX,H,Hdot,w).
Features visible: pidot^2 coeff (PX+PXX w^2)/2 = F/(2w^2)
class; sigma-pi coupling M0^2 lambda k^2 pi sigma/(a^2 w)
(the k^4 dispersion after elimination); sigma^2 M0^2lambda/2;
no Adot/psidot in matter action (constraints stay algebraic).
Einstein-Hilbert quadratic is standard CLASS Newtonian
sector; total equations = variation of sum. NOT yet coded:
variation -> CLASS variables (conformal time, phi/psi
conventions of CLASS differ), IC series, background patch
3M0^2(1+3lambda/2)H^2=rho with explicit density mapping.

## Validation harness (formula level, not code yet)
- lambda->0: omega2=c_phi^2 k^2 exact in harness.
- QS: mu=Sigma=1.003 at lambda=2e-3.
- ADM dispersion: negative band low k, k^4 rise high k
  reproduced from kinetic-test formula.
These must be re-passed by patched code before any C_ell.

## Remaining (stage 2+)
1. Vary total quadratic action, translate to CLASS
   conformal Newtonian conventions, check signs vs CLASS
   Einstein eqs. 2. Patch background.c/input (lambda,
   delta0, M), perturbations.c scalar DOF + sigma constraint,
   adiabatic IC. 3. Build, three-limit tests in code.
4. Stiff superluminal high-k: QS switch with matching.
5. Only then C_ell/likelihood. Multi-day, as plan said.

Verdict unchanged: analytic+CAMB+QS+lite; exact owed.
