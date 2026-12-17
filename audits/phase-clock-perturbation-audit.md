# Phase-Clock — FLRW Perturbation + PPN Audit

Date 2026-12-17. Grid beta=0, alpha {0,1e-7}, lambda {1e-3,1e-2},
Omega_Psi=0.2645 named tuning, m free (checked m/H=1e3,1e6;
key result m-independent). Script phase_clock_perturbation.py,
JSON verified. No publication, no retuning.

## 0. Background reductions (shown)
ADM unitary gauge Phi=Phi(t): u=normal, a_i=D_i ln N,
nabla.u=-K, action M0^2/2 N sqrt(h)[R3+Kij^2-(1+lambda)K^2
+alpha (D lnN)^2] + Psi. FLRW K=-3H, Kij^2=3H^2:
reduced gravity -3M0^2(1+3lambda/2)a^3H^2, hence
3M0^2(1+3lambda/2)H^2=rho. Factor verified.
Phi equation: khronometric terms depend only on foliation,
in FLRW Phi(t) rate drops out, so J_kh=0 and
d/dt(a^3 rho^2 Phidot)=0 exactly on background.
Static local: K=0, lambda term vanishes, G_N=G0 at static
linear order (velocity/1PN terms separate, sec.6).
1.5% H^2 mismatch at lambda=1e-2 vs Audren et al. 1.8%
Poisson/Friedmann discrepancy bound (arXiv:1305.0009, related
ThetaCDM, indicative): not excluded by that bound alone.

## 1. Quadratic action, DOF
Unitary gauge Phi=Phi(t), spatial gauge A=0 (h=diag(1,1+2C,1+2C)
a^2, k along x), lapse 1+n, shift sigma=div N_i, s=delta rho.
Symbolic ADM expansion (sympy, full H retained in derivation;
Lambda/baryons contribute only H^2-order mass terms, omitted
in subhorizon leading matrices - stated approximation).
n,sigma auxiliary (no time derivatives, alpha gives k^2n^2),
eliminated exactly. Remaining scalars C,s + 2 tensor = 4 DOF.
No Ostrogradski: at most first time derivatives in ADM action,
lapse/shift constraints, instantaneous mode non-propagating.
Kinetic matrix (H=0 leading): K_C=M0^2(4+6lambda)/lambda>0,
K_s=2>0, no kinetic mixing. **No ghost.**

## 2. Mixed sound speeds - STOP CONDITION TRIGGERED
Test-field superluminal clock does NOT survive mixing as
claimed. Exact low-mode dispersion, k>>H, k<<m:
  omega_low^2 = -[lambda/(2+3lambda)] k^2 + O(k^4/m^2, H^2)
i.e. **c_s^2 = -0.004926 (lambda=1e-2), -0.000499 (1e-3)**.
Gradient instability in the mixed scalar sector. Alpha=1e-7
does not rescue cosmological scales (same c_s^2 to 3 digits;
alpha only enters at k^2 >~ rho_Psi/(alpha M0^2) ~ 1e7 H^2
class, and numeric grid confirms).
High mode: radial, omega^2~4m^2+k^2... healthy.
This is not normal gravitational instability (omega^2~-H^2,
scale-independent) and not superluminality (preferred
foliation; literature viable khronon is in fact highly
superluminal/incompressible). It is exponential growth
Gamma = k sqrt(lambda/(2+3lambda)): at k=100H, Gamma=7.0H
(lambda=1e-2), 2.2H (1e-3); at k=1000H, 43H (m/H=1e6 grid,
k^4 term beginning to cut it off). k^4/m^2 stabilizes only
near Jeans/de Broglie scale k~lambda^(1/4) m^(1/2)... in grid
k~1e4H for m=1e6H; for realistic m>>H the unstable band
covers all cosmological structure scales with Gamma>>H.
Structure would blow up scale-dependently, excluded by
existence of linear LSS/CMB (no cited bound needed beyond
Gamma/H table; growth vs LCDM below).
Physical reading: lambda K^2 with clock kinetic supplied by
charge (not alpha) flips scalar gradient sign after constraint
elimination. Standard khronometric c_s^2=(2-alpha)(beta+lambda)
/((2+3lambda)alpha)>0 requires alpha kinetic; Audit-1
"rescue" supplied kinetic but with wrong-sign mixed gradient.

## 3. Anisotropic stress / Poisson
Quasi-static Poisson coefficient is not well-defined as a
stable observable here: scalar sector unstable on the scales
where Poisson is measured. Formal constraint elimination
gives G_Poisson rescaling O(lambda) plus k-dependent clock
stress, but quoting it as prediction would be fake precision
given sec.2. Recorded as moot by stop 1, not computed to
G5 standard.

## 4. Jeans / 5. Growth
No stable Jeans clustering: unstable band H<k<k_cut(m),
Gamma proportional k, vs LCDM Gamma~H. At k=100H growth
7x (1e-2) / 2.2x (1e-3) Hubble rate, rising with k.
Excluded at stated grid. Smaller lambda reduces Gamma as
sqrt(lambda) but any lambda>0 has Gamma>>H at sufficiently
small scales below k_cut; lambda=0 is GR+complex scalar
relabel. No retuning to tiny lambda performed (grid fixed;
note lambda<~1e-6 class would be triviality territory anyway).

## 6. PPN
Static linear: K=0, GR metric, gamma=1, G_N=G0.
Standard khronometric alpha1,alpha2 proportional (alpha-2beta)
class: alpha=beta=0 gives 0; alpha=1e-7 gives alpha2~-5e-8
class inside 1e-7. Psi corrections ~rho_Psi/(M0^2k^2)
negligible solar system. Full 1PN moving-source derivation
for this action NOT completed - stop 1 triggered first, and
PPN cannot rescue an unstable cosmology. Honest status:
PPN indicative pass, not derived to G1 standard.

## Verdict
**Boundary result. Stop 1: gradient instability in mixed
scalar sector, c_s^2=-lambda/(2+3lambda), all grid points.**
No ghost, c_T=1, background/PPN-indicative fine, but
perturbations kill v1. Framework alive verdict from Audit 1
does not survive metric mixing. Routes not taken without
re-scope: alpha large enough for standard khronometric
health (PPN-squeezed), rho-dependent couplings, lambda<0
(K_C<0 in our matrix = ghost, so not a sign fix),
different clock kinetic. No publication.
