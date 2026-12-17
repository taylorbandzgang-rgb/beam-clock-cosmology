# Beam Clock Stage 3 — Exact Newtonian-Gauge Linear Equations

2026-12-17. Scripts class_stage3_derivation.py, class_stage3_numeric.py;
class_stage3_equations.json (incl. L2), class_stage3_numeric.json.
No C_ell, no CLASS C patch yet.

## Method / correction to stage 1
Full scalar metric ds2=-(1+2A c)dt2+2a d_x(B c)dtdx
+a2[(1-2psi c)dx_i2+2 d_i d_j(E c)], c=cos(kx), real mode,
L2hat=2<L2>_x. Sympy: metric->R exactly (series eps^2), +P(X)
(P0,PX,PXX; PXXX enters pi eq via PXXdot) + M2 lambda[u.d sigma
+sigma^2/2], sigma=3H+sigma_1 c, phi_dot=w. Vary A,psi,B,E,pi,sigma,
set B=E=0 AFTER variation — Newtonian-only variation cannot give
momentum/anisotropic equations. **Stage-1 sign error found:** real-mode
sigma-pi gradient coupling is -M2 lambda k^2 pi sigma/(a^2 w), not +
(complex-Fourier pairing); then sigma eom is exactly sigma=div u.
CDM method: external dust in metric EL equations,
dS_m/dq=(1/2)sqrt(-g)T^mn dg_mn/dq linearised (T00: dT=delta-2A,
T0x=rhoc theta sin(kx)/k, theta=div(dx/dt), T_ij=0; includes d sqrt
term); dust equations imposed separately:
deltadot=-theta+3psidot, thetadot=-2H theta+k^2 A/a^2.
Background: 3M2(1+3lambda/2)H^2=rhoc+w^2PX-P0,
-2M2(1+3lambda/2)Hdot=rhoc+w^2PX, (PX+PXX w^2)wdot=-3H PX w.

## Equations (=0; cosmic time, EL/a^3 normalisations as derived)
**A = 0:** `-9*A*H**2*M2*lambda/2 - 9*A*H**2*M2 - A*P0 + 2*A*PX*w**2 + A*PXX*w**4 + A*rhoc - 27*H**2*M2*lambda*psi/2 - 9*H**2*M2*psi + 3*H*M2*lambda*sigma - 6*H*M2*psidot - 2*M2*k**2*psi/a**2 - 3*P0*psi - PX*pidot*w + 3*PX*psi*w**2 - PXX*pidot*w**3 - delta*rhoc + 3*psi*rhoc`

**psi = 0:** `-27*A*H**2*M2*lambda/2 + 9*A*H**2*M2 + 6*A*Hdot*M2 - 2*A*M2*k**2/a**2 - 3*A*P0 + 3*A*PX*w**2 + 6*Adot*H*M2 + 27*H**2*M2*lambda*psi/2 + 9*H**2*M2*psi - 9*H*M2*lambda*sigma + 18*H*M2*psidot + 9*Hdot*M2*lambda*psi + 6*Hdot*M2*psi - 3*M2*lambda*sigmadot + 6*M2*psiddot + 2*M2*k**2*psi/a**2 + 3*P0*psi - 3*PX*pidot*w`

**B = 0:** `2*A*H*M2*k**2/a - M2*k**2*lambda*sigma/a + 2*M2*k**2*psidot/a - PX*k**2*pi*w/a - a*rhoc*theta`

**E = 0:** `-9*A*H**2*M2*k**2*lambda/2 + 3*A*H**2*M2*k**2 + 2*A*Hdot*M2*k**2 - A*P0*k**2 + A*PX*k**2*w**2 + 2*Adot*H*M2*k**2 + 9*H**2*M2*k**2*lambda*psi/2 + 3*H**2*M2*k**2*psi - 3*H*M2*k**2*lambda*sigma + 6*H*M2*k**2*psidot + 3*Hdot*M2*k**2*lambda*psi + 2*Hdot*M2*k**2*psi - M2*k**2*lambda*sigmadot + 2*M2*k**2*psiddot + P0*k**2*psi - PX*k**2*pidot*w`

**pi = 0:** `3*A*H*PX*w + 3*A*H*PXX*w**3 + A*PX*wdot + 4*A*PXX*w**2*wdot + A*PXXX*w**4*wdot + Adot*PX*w + Adot*PXX*w**3 - 3*H*PX*pidot + 9*H*PX*psi*w - 3*H*PXX*pidot*w**2 + 3*Hdot*M2*k**2*lambda*pi/(a**2*w**2) - M2*k**2*lambda*sigma/(a**2*w) - PX*piddot + 3*PX*psi*wdot + 3*PX*psidot*w - PX*k**2*pi/a**2 - PXX*piddot*w**2 - 3*PXX*pidot*w*wdot + 3*PXX*psi*w**2*wdot - PXXX*pidot*w**3*wdot`

**sigma = 0:** `3*A*H*M2*lambda + 3*M2*lambda*psidot + M2*lambda*sigma - M2*k**2*lambda*pi/(a**2*w)`

**aniso = 0:** `2*A*M2*k**2/a**2 - 2*M2*k**2*psi/a**2`

Readable key lines: anisotropic (3E/k^2-psi eq) =
2M2 k^2(A-psi)/a^2, so **A=psi exact, no slip** (lambda=(div u)^2
only). Momentum: 2M2(psidot+H A)-M2 lambda sigma-PX w pi
-a^2 rhoc theta/k^2=0. Sigma: sigma=k^2 pi/(a^2 w)-3H A-3psidot.
Pi eq gradient: -PX k^2 pi/a^2-M2 lambda k^2 sigma/(a^2 w)
+3Hdot M2 lambda k^2 pi/(a^2 w^2) (the k^4 after sigma elimination).

## Non-singular reduction (for CLASS)
State (psi,pi,delta,theta), A=psi. Sigma+psidot from momentum+sigma
definition, pidot from 00 constraint:
- sigma = `(2*M2*k**4*pi - 3*PX*a**2*k**2*pi*w**2 - 3*a**4*rhoc*theta*w)/(M2*a**2*k**2*w*(3*lambda + 2))`
- psidot = `(-3*H*M2*a**2*k**2*lambda*psi*w - 2*H*M2*a**2*k**2*psi*w + M2*k**4*lambda*pi + PX*a**2*k**2*pi*w**2 + a**4*rhoc*theta*w)/(M2*a**2*k**2*w*(3*lambda + 2))`
- pidot = `(-18*H**2*M2*a**2*k**2*lambda*psi - 12*H**2*M2*a**2*k**2*psi - 3*H*PX*a**2*k**2*pi*w - 3*H*a**4*rhoc*theta - 2*M2*k**4*psi - 4*P0*a**2*k**2*psi + 5*PX*a**2*k**2*psi*w**2 + PXX*a**2*k**2*psi*w**4 - a**2*delta*k**2*rhoc + 4*a**2*k**2*psi*rhoc)/(a**2*k**2*w*(PX + PXX*w**2))`
Do NOT eliminate psi algebraically: denominator -2M2 k^2+a^2 w^2(PX+PXX w^2)
crosses zero at horizon scale (constraint degeneracy of that
elimination, not of the DAE). Pi/psi-trace equations are Bianchi-
redundant: pi-eq residual along numeric trajectories 3e-6..4e-5
(finite-diff piddot; terms O(0.1-0.5)).

## Verifications
1. **QS:** static external source, large k: psi/[-a^2 rhoc delta/(2M2 k^2)]
=1+O(a^2H^2/k^2) exactly (series in JSON), A=psi. So Poisson uses
M0, Friedmann uses M0^2(1+3lambda/2): **mu=Sigma=1+3lambda/2 relative
to background/CLASS density fractions (=1.003 at 2e-3); =1 relative
to M0 itself.** Normalisation must be explicit in the C patch.
2. **lambda=0:** frozen-coefficient clock subsystem today (delta=theta=0,
pert rhoc=0, bg retained), det(Jacobian)=omega_eff^2: k=1000: 4.99991
vs c_phi^2 k^2=4.99993; k=1e4: 499.99248 vs 499.99250. K-essence exact
in WKB limit; low-k det differs by H^2/metric terms (expected).
3. **ADM dispersion:** lambda=2e-3 today det: k/H0=0.3 -8.5e-5,
1 -6.6e-4, 2 -1.14e-3, 3 +2.9e-3, 10 1.131 (ADM formula 1.108),
100 12064 (12062), 1000 1.207174e8 (1.207172e8). Negative band
k<~2-3H0 and k^4 rise reproduced from the exact equations, not imported.
Note frozen positive eigenvalue in band is only ~0.0011H0 at k=2
(overdamped), so arm-3 Gamma=sqrt(-omega^2) was an overestimate.

## Numeric harness (honest scope)
Radau, ln a, a=0.02->1, lambda=2e-3, delta0=1e-5, CDM+clock bg only
(no radiation/baryons), H0=M0=1, same H(1)/Omega_c both models.
IC proxy: delta=1, theta=-H, (psi,pi) from sigma=0+pidot=w psi —
NOT primordial adiabatic series; credible only subhorizon
(aH=3.96H0 at IC). k=0.3-3 in JSON are IC-invalid (superhorizon
delta=1, absolute values nonsense) and must not be quoted.
Subhorizon today, lambda=2e-3 vs 0: k=10 delta x1.0094, psi x1.042;
k=30 x1.0068, x1.019; k=100 x1.0060, x1.010. Stable, no blowup;
growth enhancement O(mu) with clock-mode phase in psi at k=10.
Stiffness real: k=100 needs ~62k Radau fev (omega~110H0 today);
CLASS will need QS switch/matching at high k, as planned.

## Remaining
Conformal-time/CLASS convention translation (CLASS phi,psi, theta
signs), radiation+baryon sources (same T method), adiabatic IC series,
QS switch, then C patch with lambda->0 reproducing stage 2.
Exact C_ell still owed; nothing here is a transfer function.
