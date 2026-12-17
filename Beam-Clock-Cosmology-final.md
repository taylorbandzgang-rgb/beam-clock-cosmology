# Beam Clock Cosmology: Time as the Phase of a Conserved Current

**Domenic Lipoma**

Independent researcher

Research assistant: Muse (Meta AI) · Adversarial review: Claude (Anthropic)

17 December 2026 · Version 1.5 · Not peer reviewed

**Keywords:** dark energy; khronometric gravity; conserved current; preferred foliation; ghost condensate; cosmological tests

**Subject classification:** cosmology and nongalactic astrophysics; general relativity and quantum cosmology

## Abstract

We present Beam Clock Cosmology, a framework in which cosmic
time is not a background coordinate but the phase Φ of a
conserved U(1) current — the Beam current — whose gradient
defines the foliation of spacetime, and whose dynamics supply
the dark energy. The action is Einstein gravity plus a single
khronometric coupling λ(∇·u)², with u built from ∂Φ, plus a
shift-symmetric phase clock P(X) = −X + X²/(2M⁴), plus
standard radiation, baryons and cold dark matter. There is no
cosmological constant. Current conservation is exact,
a³(y−1)√y = Q with y = X/M⁴, so one named charge number
determines the clock through all eras: radiation-like early
(w = 1/3, 0.48% at nucleosynthesis at benchmark), 0.12% at
recombination, w → −0.99996 today, with H(z) within 0.06% of
ΛCDM. The current never vanishes (P_X > 0 on the solution).
The benchmark is a single fine-tuned point, δ₀=10⁻⁵:
δ₀=10⁻⁴ is excluded-class and δ₀=0.02 dead (Table, §3).
At analytic scope it passes the stops listed stop-by-stop
in §5: no ghost, c_T=1, 1PN order-counting α₁=α₂=0, γ=1
(exact static solution, not full 1.5/2PN), cutoff far above
claimed scales. Version 1.1 adds the first Boltzmann and
growth tests. CAMB arm 1 (exact clock background, μ=1)
passes: after the pre-stated H₀+A_s refit, H₀=67.78
km/s/Mpc (+0.42, 0.8σ Planck), r_drag residual 0.7σ, low-ℓ
TT +0.7–1.2%, no stop triggered — necessary, not sufficient,
and near-degenerate with ΛCDM at background level. Arm 2
derives μ_MG=Σ_MG=1+3λ/2 (growth and lensing move together,
E_G=1) and kills the v1.0 λ=10⁻² benchmark: cumulative
growth gives σ₈=0.857 and lensing power +13.3%, a boundary
result retained in the ledger. The re-scoped benchmark is
λ=2×10⁻³: σ₈=0.8201 (+1.5σ fixed-grid), lensing +2.55%,
slow horizon mode Γ_max=0.045H, with indicative bound
λ≲3.9×10⁻³ (3σ σ₈, fixed grid; a full likelihood will
loosen it). Honestly, the model raises σ₈/S8 and worsens,
not solves, the S8 tension. Version 1.3 adds arm 3, the
horizon mode and ISW, at honestly stated Boltzmann-lite
scope (linear CDM+clock fluid, exact mixed dispersion in the
clock gradient term, quasi-static Poisson; not a custom
CAMB/CLASS transfer). The gradient-negative band k ≲ 3H₀ is
cumulatively negligible at benchmark: ∫Γdt ≤ 0.026 e-folds,
growth factor ≤ 1.026, no blowup. Potentials are ~2.1%
deeper at horizon scales and late ISW decay is reduced ~3.4%
(not an excess), so ΔC_ℓ/C_ℓ ≲ 0.5% at ℓ < 30 against cosmic
variance 13–63% — the ISW stop is missed by >20× at lite scope. This is an
order-of-magnitude estimate, not exact evidence (§7, §10);
the horizon mode does not kill the benchmark at this scope, and
is also not a detectable falsifier; distinguishing power
remains the μ=Σ growth/lensing correlation and early clock
radiation. Version 1.4 adds two results. First, a
distance-prior + BAO + growth likelihood (Planck 2018 distance
priors, BOSS-class BAO and fσ₈; §7): Δχ² = +0.05 for the
λ=2×10⁻³ clock versus ΛCDM on the same data and method
(χ² 11.42 vs 11.37; best fit H₀=68.04, σ₈=0.806) —
statistically indistinguishable, viable but not preferred,
with AIC/BIC favouring ΛCDM for its fewer parameters, and
with the caveats of §7 (ΛCDM-derived distance priors, free σ₈
absorbing much of the λ growth). Second, the exact λ
perturbation equations have been derived and implemented in a
patched CLASS (stages 1–4, §7): background cross-validated
against CAMB (r_drag shift −0.178 Mpc in both codes), λ=0
bit-identical to the unpatched exact-fluid run, and at
λ=2×10⁻³ a validated matter power spectrum at low/mid k,
from −0.59% at k=10⁻⁴ h/Mpc (horizon suppression) to +2.74%
at k=0.08 h/Mpc (subhorizon μ enhancement), no blowup.
A correction is recorded: stage-2 perturbation numbers were
PPF, not exact fluid, because CLASS defaults to use_ppf=yes;
the background validation stands and the exact-fluid
difference is sub-0.3% in P(k). Version 1.5 adds stage 5:
a quasi-static (QS) switch for the stiff high-k clock and
TT/TE/EE/lensing C_ℓ to ℓ=2000 (§7). This is an exact+QS
hybrid, not fully exact at high k or late times. The QS
switch passes its pre-stated gate against the exact no-QS
runs where those exist — max 0.063% in P(k), k ≤ 0.005 h/Mpc
bit-identical, C_ℓ threshold spread ≤ 0.07% in TT — and
all C_ℓ runs are at fixed parameters, with no refit and no
likelihood. The pure λ effect (λ=2×10⁻³ hybrid versus λ=0
exact clock fluid, unlensed) is a low-ℓ TT ISW suppression,
−3.70% at ℓ=2 and −1.32% at ℓ=10, sub-0.5% at the sampled
ℓ ≥ 30, with acoustic peaks essentially unchanged; EE is
mostly sub-0.5% for ℓ ≥ 30 apart from a reshaped
reionization bump, TE shifts are ≤ 1.25% of √(TT·EE) at the
sampled ℓ, and the cleanest signature is lensing potential
power C_ℓ^φφ up +2.4–3.2% (ℓ=30–2000), consistent with the
stage-4 P(k) enhancement plus the μ factor. The high-ℓ TT
λ shift is only about twice its QS uncertainty and is not a
precision number. Cosmic-variance-only Δχ² values in §7
(TT 3.3, EE 5.7 for the pure λ effect at fixed parameters)
are diagnostics, not constraints: they carry no Planck
noise, no refit, and the φφ CV number in particular must
not be read as a detection, since Planck lensing errors
are far above φφ cosmic variance (a +3% φφ shift is order
~1σ of Planck lensing, indicatively). Against a ΛCDM
control at the same fixed parameters the clock's
100θ* is −0.117% lower — several times Planck's ~0.03%
θ* error at fixed parameters — and the high-ℓ differences
are dominated by that background/θ* shift, not λ; the CAMB
arm-1 exercise showed a θ*-matched H₀ shift absorbing θ*
by construction, and such a shift is expected — not shown —
to be mostly absorbed by an h/ω refit; that refit has not
been done for the
CLASS C_ℓ and the fixed-parameter Δχ² versus ΛCDM must not
be quoted as evidence against (or for) the model. The next
owed step, before any data claim, is a parameter refit —
at least θ*-matched — plus a real Planck/DESI/lensing
likelihood; nonlinear stops are also still owed. This is a
likelihood-consistent working benchmark, not
a proven cosmology: the scale M carries the same
coincidence debt as Λ, cold dark matter is separate, and no
origin of expansion is claimed.

## 1. Motivation

Beam Theory began as the belief that a conserved current and
its direction are fundamental to the universe. A long audit
series (summarized in §8) showed what that current cannot do:
it cannot create expansion from rest without inserted data,
and no covariant ghost-free ingredient tested restores the
size ratio ln(a/b). The framework that survived asks a
different question: what if the current does not push the
universe, but *clocks* it? If time itself is the phase of the
Beam current, direction and foliation come from the current
by construction, and the clock's own energy can be the dark
energy. That is a candidate reframing of time in the framework
sense — what time is — not yet a replacement for CMB
physics; it must still recover general relativity and the
ΛCDM numbers as limits, or fail. It is a benchmark that
moves the Λ coincidence into the scale M, not a solution
of it.

Method note: every candidate in this program was audited
against stop conditions fixed before running, with negative
results recorded at the scope demonstrated and no retuning to
rescue a verdict. The model below is the first in the series to pass its
stated analytic stops; arms 1–3, a distance-prior likelihood,
the exact-λ CLASS patch at low/mid k, and exact+QS hybrid
C_ℓ to ℓ=2000 at fixed parameters are now run (§7), while a
θ*-matched refit, full Planck likelihood and nonlinear stops
remain owed. Initial data follow the published-cosmology bar
(R1-stated): named, with tuning reported as numbers.

## 2. Action

Signature (−,+,+,+), u_μ = −∂_μΦ/√(−(∂Φ)²), future-directed.

S = (M₀²/2)∫√−g [R − λ(∇·u)²] + ∫√−g P(X) + S_matter,
P(X) = −X + X²/(2M⁴), X = −(∂Φ)²/2,

with the radial amplitude of the underlying complex scalar
Ψ = ρe^{iΦ} taken stiff/frozen (stated assumption; §9), and
S_matter = photons, neutrinos, baryons, CDM, minimally
coupled. The khronometric α and β couplings are set to zero:
β = 0 is observationally forced, since the tensor speed
derived from this action is c_T² = 1/(1−β) and GW170817
squeezes β to ~10⁻¹⁵ class [3]; α = 0 removes
the preferred-frame operators at 1PN. Only λ remains (benchmark λ=2×10⁻³; §7), and λ = 0 with vanishing charge is the exact ΛCDM
relabel point — the benchmark is not there.

## 3. The current and the clock

**Derivation of Eq. (1).** Φ enters only through ∂Φ
(shift symmetry), in P(X), X=−(∂Φ)²/2, and in
u_μ=−∂_μΦ/√(−(∂Φ)²). Varying Φ: δX=−∇^μΦ ∇_μδΦ, so the
Φ equation is a conservation law ∇_μJ^μ=0 with Beam current

        J^μ = P_X ∇^μΦ + J_kh^μ,   P_X = y−1,  y=X/M⁴,

where J_kh is the variation of −(M₀²λ/2)(∇·u)².
**Lemma (J_kh=0 on FLRW).** The khronometric term
S_λ=−(M₀²λ/2)∫√−g(∇·u)² depends on Φ only through
u_μ=−∂_μΦ/√(−(∂Φ)²), so by chain rule its Φ-variation is
δS_λ=∫(δS_λ/δu_μ)(∂u_μ/∂(∂_νΦ))∂_νδΦ, i.e.
J_kh^ν=−(δS_λ/δu_μ)(∂u_μ/∂(∂_νΦ)) up to the stated sign
convention. Now u depends only on the *direction* of ∂Φ:
∂u_μ/∂(∂_νΦ) ∝ (δ_μ^ν+u_μu^ν)/√(−(∂Φ)²), the projector
orthogonal to u, which annihilates any variation along
∂Φ itself (reparameterization Φ→f(Φ)). On FLRW with
monotonic Φ(t), u is exactly the cosmic normal and
∇·u=3H independent of Φ,Φ̇; the only background variation
δΦ(t) is along ∂Φ, hence projected to zero. Therefore
J_kh=0 on the FLRW background. ∎ (Perturbations δΦ(t,x)
have spatial gradients orthogonal to u and do see J_kh;
§5 includes them via ADM mixing.)
Then J⁰=P_X g⁰⁰Φ̇=−(y−1)Φ̇, and
∇_μJ^μ=a⁻³d(a³J⁰)/dt=0 gives a³J⁰=−a³(y−1)Φ̇=const;
we define Q with the opposite overall sign so Q>0 below
(one sign convention throughout). With
X=Φ̇²/2, Φ̇=√2 M²√y, absorbing constants into Q:

        a³ (y−1) √y = Q,        y = X/M⁴.          (1)

This is the δ-evolution equation, derived from the Φ
equation / current conservation, not an inserted history.
Q is the single initial datum: named, with its tuning
reported below, analogous to Ω_c in ΛCDM (R1-stated;
unnamed would fail, named does not). Displacement is
therefore initial charge plus exact dynamics, with no
per-era insertion. Q ≠ 0 forces y ≫ 1 early: the clock is
radiation-like, not negligible by construction, and the
charge must be small. Sensitivity is a real tuning cost,
stated as a table rather than presented as robustness
(B-audit, phase-clock-cosmology-model.md, script + JSON
verified):

| δ₀ = y₀−1 today | Early clock/radiation | Status |
|---|---|---|
| 0.02 | 112 | dead |
| 10⁻³ | 2.2 | dead |
| 10⁻⁴ | 0.104 | excluded-class |
| **10⁻⁵ (benchmark)** | **0.0048** | ΔN_eff ~ 0.03 class |

Note the span: 0.02 to 10⁻⁵ is a factor of 2,000 in the
charge input, not a 2% change. The tuning is of the same
named class as Ω_Λ — one small number the model does not
derive — and is carried in the ledger (§9), not hidden. The
benchmark takes Q>0, small: Eq.(1) then requires y>1
(y=1 would give Q=0 at any a), and the clock rolls
dynamically toward the condensate y → 1⁺,
P_X > 0 always, never reaching P_X = 0 in finite time: the
current, and therefore time, never switches off.

## 4. Background eras (computed, B audit)

All numbers in §§4–6 are from the B audit
(phase-clock-cosmology-model.md; phase_clock_b_model.py +
JSON verified), run against the stops proposed before it:
named displacement, P_X ≠ 0, horizon growth ≲ H, cutoff,
1PN, relabel test. Analytic/linear-ODE scope only.

| Epoch | Clock fraction | w |
|---|---|---|
| BBN | 0.48% | 1/3 |
| Equality | 0.24% | — |
| Recombination | 0.12% | — |
| z = 10 | 0.17% | −0.949 |
| z = 2 | — | −0.9989 |
| Today | 68.6% | −0.99996 |

Friedmann: 3M₀²(1+3λ/2)H² = ρ_total. H(z)/ΛCDM (H₀ refit)
is +0.003% at z = 1 and +0.059% at z = 1100; D_A(z*) ratio
0.99995; r_drag shift sub-0.1% class. This is background agreement
only, against an H₀-refit ΛCDM — not a Planck likelihood
test, and not to be read as a cosmological fit. Late-time w(z) is
indistinguishable from Λ — stated plainly; the signatures
are elsewhere (§7). Inputs: Ω_m = 0.3138, Ω_r = 9.2×10⁻⁵,
H₀ = 67.36 km/s/Mpc (Planck-class, cited in the G3 scaffold
of this program).

The z=100 point (w=0.2399, Appendix) is the transition:
y=5.4, clock fraction at its minimum 0.016%, w falling
from 1/3 toward −1 between z~100 and z~10.

## 5. Perturbations and health

The mixed metric–clock scalar sector was derived in ADM
unitary gauge with lapse and shift eliminated exactly; a
general clock enters only through F = (e+p)/c_φ², and the
dispersion is controlled by F, not λ alone — the result that
revived the framework after its dust-clock failure (§8).
Benchmark today: c_φ² = 5×10⁻⁶, F = 16.5 M₀²H₀². No ghost,
4 propagating degrees of freedom in the parent theory
(2 tensor + clock + radial), no Ostrogradski mode. The
dispersion is negative only for k < 2.9H, with
Γ_max = 0.045H at benchmark λ=2×10⁻³ (0.10H at 10⁻², 0.032H at 10⁻³): a slow horizon
Jeans mode, below the pre-stated ~H stop. Scope of this
result, plainly: it is the metric-mixed ADM dispersion
(lapse/shift eliminated exactly, as above), not the earlier
test-field estimate — but a dispersion relation at k ≲ 3H
is not a CMB transfer function. Arm 3 (§7) evolves the horizon mode and
its ISW imprint at Boltzmann-lite scope and finds both
cumulatively small; §7 (stages 3–5) now supplies the exact
gauge-invariant equations in code and exact+QS hybrid C_ℓ
at fixed parameters — not fully exact at high k — and a
refit plus real likelihood, still owed, could still exclude
the model on other quantities. Subhorizon the k⁴ term is positive.
Cubic strong-coupling cutoff is far above claimed scales
(class estimate; for the sibling candidate A the derived
cutoff was ~7.9×10²⁸H₀, 17+ orders above k ≤ 1000H₀).
Superluminality in a preferred foliation is not itself
strong coupling or a ghost. Nonlinear caustics untested.

Growth is treated in §7 (arms 1–3), which supersedes
the earlier analytic estimate: cumulative growth since
recombination makes λ=10⁻² a boundary, not a selling point.
Candidate A (§8) differed by composition — a smooth 4.0%
clock at recombination suppressing growth — where B is
0.12% there, so only the λ mismatch remains, enhancing it.

### Stop-by-stop record

| Stop (fixed before B run) | Result | Source | Scope |
|---|---|---|---|
| Displacement unnamed | Q named, δ₀=10⁻⁵, Eq.(1) | model.md, b_results.json delta_scan | exact |
| P_X=0 / current vanishes | y>1 always, P_X>0 | b_results.json background | exact |
| Horizon growth ≳H | Γ=0.045H benchmark, k<2.86H | b_results.json | ADM dispersion |
| Cutoff <100H₀ | ≫10³H₀ class | b_results.json cutoff | estimate |
| PPN out of bounds | α₁=α₂=0 γ=1 | audit2 | static+1PN counting |
| BBN/rec exclusion | 0.48% / 0.12% | b_results.json | background |
| Relabel | μ=Σ, ΔN_eff, horizon | arm2/edge | λ=10⁻³ near-relabel |
| CAMB arm 1 background | PASS, H₀=67.78 refit | camb-arm1.md | μ=1 only |
| Arm 2 λ=10⁻² growth | STOP: σ₈=0.857 | arm2.md | boundary |
| Arm 2 λ=2×10⁻³ | σ₈=0.8201, lensing +2.55% | lambda-edge.md | benchmark |
| Arm 3 horizon/ISW | PASS lite: ∫Γdt≤0.026; sign held at stage 5, low-ℓ magnitude did not | arm3.md/JSON | Boltzmann-lite, superseded by stage 5 |
| Distance-prior+BAO+growth likelihood | Δχ²=+0.05 vs ΛCDM | beam-clock-likelihood.md | priors approx., σ₈ free |
| Exact λ CLASS P(k), low/mid k | −0.59% to +2.74%, λ=0 bit-identical | class-stage4.md | exact where run; high k stiff |
| QS switch vs exact P(k) | PASS gate: max 0.063%, k≤0.005 bit-identical | class-stage5-cl.md | exact+QS hybrid, not fully exact high k |
| C_ℓ TT/TE/EE/φφ, ℓ≤2000 | TT ISW −3.70% ℓ=2, sub-0.5% sampled ℓ≥30; φφ +2.4–3.2% | class-stage5-cl.md | fixed params, no refit; CV Δχ² diagnostics only |
| θ*-matched refit/full likelihood/nonlinear | NOT RUN | — | owed, could kill |

Growth normalization, A vs B explicitly: both audits fix
primordial amplitude, Ω_m=0.3138, H₀=67.36, same ΛCDM
control (A: f₀^ΛCDM=0.52595, D₀=0.7695 in
phase_clock_audit2_results.json; B: f₀^ΛCDM=0.52595,
growth_D0_ratio in phase_clock_b_results.json). A λ=10⁻²:
fσ₈ −4.78% (z=0) to −6.02% (z=1), refit worse; B analytic λ=10⁻² estimate D₀ ratio 1.0359 (superseded by arm-2 ODE +5.72%, §7). Same
control and convention; sign is composition.

## 6. Local gravity and gravitational waves

c_T = 1 exactly at β = 0. Static solutions are exact GR
(Φ = ωt, K = 0, λ term and its first variation vanish), and
λK² enters beyond 1PN order, so α₁ = α₂ = 0, γ = 1,
G_N = G₀ at 1PN. Honest scope: exact static solution plus
order counting, not a full 1.5/2PN moving-source computation;
preferred-frame effects at higher PN order, suppressed by
λv² class, are owed.

## 7. Boltzmann, growth, likelihood and exact+QS CLASS (v1.5)

**Arm 1 — CAMB background (pass, necessary not sufficient).**
CAMB 2.0.5, exact Eq.(1) w(a) table (899 points, a=10⁻⁸–1,
counted once as tabulated dark energy, smooth, c_s²=1, μ=1;
beam-clock-camb-arm1.md, beam_clock_camb_arm1.json). Reporting
is made unambiguous in v1.3, because "θ* matched after refit"
is true by construction and must not be read as a test.

*Held fixed in every arm-1 run:* ω_b=0.02237, ω_c=0.1200,
m_ν=0.06 eV, N_eff=3.044, T_CMB=2.7255 K, τ=0.0544,
n_s=0.9649, Ω_k=0, δ₀=10⁻⁵. No other parameter floated.
*Control:* ΛCDM, same code and inputs, H₀=67.36,
A_s=2.1×10⁻⁹. *Fixed clock run:* identical parameters, only
Λ replaced by the clock table. *Refit run, defined before
running:* exactly two numbers floated, in sequence — (i) H₀
alone, root-found so 100θ* equals the control value; then
(ii) A_s alone, rescaled so σ₈ equals the control value.
ω_b and ω_c were **not** refit, and no likelihood was
evaluated; this is a degeneracy check, not a fit to data.
Consequently θ* and σ₈ in the refit column agree with the
control by construction. The actual tests are (a) how large
the required H₀ and A_s shifts are, and (b) the residuals
that the two-parameter refit cannot absorb.

| Quantity | ΛCDM control | Clock, fixed | Clock, H₀+A_s refit |
|---|---|---|---|
| H₀ [km/s/Mpc] | 67.36 | 67.36 | 67.777 (floated) |
| A_s [10⁻⁹] | 2.100 | 2.100 | 2.112 (floated) |
| 100θ* | 1.041198 | 1.039975 | 1.041196 (= control by construction) |
| r_drag [Mpc] | 147.103 | 146.925 | 146.922 |
| z* | 1089.907 | 1089.922 | 1089.923 |
| σ₈ | 0.81102 | 0.80763 | 0.81102 (= control by construction) |
| Age [Gyr] | 13.797 | 13.797 | 13.759 |

Indicative Planck-class errors used for σ-counting only
(not a likelihood): σ(100θ*)=0.0003, σ(r_drag)=0.26 Mpc,
σ(H₀)=0.54 km/s/Mpc, σ(σ₈)=0.006. Fixed run: Δ(100θ*)=
−0.001223 (−0.117%, −4.1σ indicative), Δr_drag=−0.178 Mpc
(−0.12%, −0.7σ), Δσ₈=−0.42%. The early radiation-like clock
shrinks the sound horizon slightly more than the analytic
estimate; correction recorded. The 4σ fixed-parameter θ*
shift is therefore real and is not hidden: it is the price
the refit must pay. Refit: required ΔH₀=+0.417 (+0.8σ),
ΔA_s/A_s=+0.57%; unabsorbed residuals Δr_drag=−0.181 Mpc
(−0.7σ), Δz*=+0.016, low-ℓ TT +0.7–1.2% (ℓ=2–30, far below
cosmic variance; smooth-DE ISW only, not the horizon mode).
The pre-stated stop — a >3σ residual, or a >3σ required
shift, after this defined refit — was not triggered. H₀
moves slightly toward local values; this is not claimed as
a Hubble-tension solution. Caveats: because ω_b, ω_c, τ and
n_s were held fixed, a full likelihood can shift these
numbers in either direction; background alone is
near-degenerate with ΛCDM, relabel pressure is real, and
arm 1 (μ=1) cannot validate the gravitational sector.

**Arm 2 — μ/Σ growth and lensing: derivation of Σ from the
action.** We derive, rather than assert, the quasi-static
modified-gravity functions. In ADM variables in unitary
gauge (Φ=Φ(t), so the foliation is the clock's own), with
u the future unit normal, ∇·u=−K, and α=β=0, the action of
§2 is exactly

    S = ∫dt d³x N√h { (M₀²/2)[R₃ + K_ijK^ij − (1+λ)K²]
        + f(N) } + S_matter,    f(N)=N P(X₀/N²),

where the clock enters only through the lapse N (f(1)=p,
f′(1)=−e, F≡f″(1)=(e+p)/c_φ²; §5). Perturb
N=1+α, N_i=∂_iβ, h_ij=a²e^{2ζ}(δ_ij+γ_ij), γ traceless,
and take the quasi-static subhorizon limit k_p≡k/a≫H,
time derivatives O(H), matter a minimally coupled dust
plus the clock background. Count powers of k_p in each
constraint:

1. *Hamiltonian constraint.* The only k_p² term is the
spatial curvature, (M₀²/2)δR₃ ∼ M₀²k_p²ζ (plus γ at the
same order in its own equation). The λ term contributes
λKδK with K=−3H and δK built from ζ̇, Hα and k_p²β;
the momentum constraint (below) fixes k_p²β=O(Hζ,Hα)
up to matter momentum, so λKδK=O(λH²ζ,λH²α) — suppressed
by H²/k_p² relative to δR₃. The clock lapse term
contributes Fα/2, i.e. a correction F/(M₀²k_p²) relative
to the curvature term: at benchmark today
F=16.5M₀²H₀², so F/(M₀²k_p²)=1.7×10⁻³ at k_p=100H₀,
0.17 at k_p=10H₀ — the derivation is a subhorizon
statement and is not used at k∼H (that regime is arm 3 /
exact transfer, §10). Hence at leading order the
constraint is the GR one with the *local* Planck mass:
k_p²Ψ = −ρ_mδ_m/(2M₀²) [1+O(H²/k_p², F/(M₀²k_p²), λH²/k_p²)],
in Newtonian-gauge notation Ψ for the potential that
nonrelativistic matter falls in. Local gravity is
unmodified: G_N=G₀, consistent with §6.

2. *Momentum constraint.* ∇_j[K^ij−(1+λ)Kh^ij] equals the
matter momentum density (the clock, in unitary gauge,
has none). This determines the shift β; it contains no
independent k_p² source for ζ or γ, which is the
scaling used in step 1.

3. *Traceless spatial equation (the Σ step).* The
traceless part of the h_ij equation receives from
−(M₀²/2)(1+λ)K² only (1+λ)K times the traceless part of
δK_ij, and from K_ijK^ij the usual GR terms. With K=−3H
and traceless δK_ij=O(Hγ, Hζ_traceless) in the
quasi-static counting (shift already eliminated by
step 2), every λ contribution is O(λH²) against the
k_p²(Φ−Ψ) curvature term, and neither dust nor the
lapse-only clock f(N) carries anisotropic stress at
leading order. Therefore

    Φ − Ψ = O(H²/k_p², λH²/k_p²) × Ψ,   i.e. Φ=Ψ leading order,

with no leading gravitational slip. Lensing responds to
Φ+Ψ=2Ψ, exactly as in GR at fixed physical source.

4. *Conversion to MG convention — and what is held fixed.*
Steps 1–3 say: at fixed physical densities and fixed
H(a), there is no local enhancement at all. The
1+3λ/2 is a background-normalization statement. The
Friedmann equation is 3M₀²(1+3λ/2)H²=ρ_total, so if
Ω_m≡ρ_m/ρ_total is the actual matter fraction, the
Poisson source of step 1 rewrites as
ρ_m/(2M₀²) = (3/2)(1+3λ/2)Ω_mH². In the standard MG
parameterization k_p²Ψ=−(3/2)μΩ_mH²δ,
k_p²(Φ+Ψ)=−3ΣΩ_mH²δ, this gives

    μ_MG = Σ_MG = 1 + 3λ/2,   E_G ≡ Σ/μ = 1,

equality derived from Φ=Ψ, corrections as in step 1.
Physical content, stated without convention games: for a
given expansion history H(a) and matter fraction — the
comparison a CMB-normalized analysis makes, since the
early universe fixes H through the total density — the
physical matter density, and hence the clustering and
lensing source, is higher by 1+3λ/2 than a GR reading of
the same H(a) would infer. At fixed physical ω_m instead,
the same physics appears as a lower H(a) in the
matter era. A likelihood must therefore vary ω_m with
this mapping done explicitly (§10); the fixed-grid arm-2
numbers below use the fixed-H(a), fixed-fraction
comparison, with δ fixed at recombination, and the
resulting bound is indicative, not a likelihood bound.
Growth and lensing move together (E_G=1), unlike f(R) or
anisotropic-stress models: that correlation, not an E_G
deviation, is the falsifier.

Cumulative growth since recombination then kills
λ=10⁻²: D₀ +5.72%, σ₈=0.8574, S8=0.8734, lensing power
+13.3% (A_s would need ~−11% to absorb σ₈ alone).
Excluded-class at fixed grid; retained as boundary.

| λ | σ₈ | S8 | D₀ | Lensing P (z~2) | Γ_max | Status |
|---|---|---|---|---|---|---|
| 10⁻³ | 0.8156 | 0.8308 | +0.56% | +1.27% | 0.032H | pass, near-relabel |
| **2×10⁻³** | **0.8201** | **0.8354** | **+1.12%** | **+2.55%** | **0.045H** | **benchmark** |
| 3×10⁻³ | 0.8247 | 0.8401 | +1.69% | +3.84% | 0.055H | edge, 2.3σ |
| 10⁻² | 0.8574 | 0.8734 | +5.72% | +13.3% | 0.101H | boundary |

Indicative fixed-grid bound λ≲3.9×10⁻³ (3σ σ₈, Planck
±0.006); full-likelihood degeneracies will loosen it,
plausibly ~2×, so it is not a final constraint. Direction,
honestly: the model raises σ₈/S8 while weak-lensing data
prefer lower S8 — it worsens, not solves, the S8 tension.
λ=2×10⁻³ is alive and testable: 1.5σ σ₈ and ~1σ lensing
today, with CMB-S4/Euclid/DESI percent growth+lensing able
to distinguish or exclude the μ=Σ correlation. Other
signatures: early clock radiation 0.48% (ΔN_eff ~0.03),
w transition 1/3→−1 at z~10–100, c_T=1. The horizon mode
is addressed next; it turns out not to be a usable signature.

**Arm 3 — horizon mode and ISW (Boltzmann-lite estimate; not evidence at exact scope).**
Approximation level, plainly (beam-clock-arm3.md;
beam_clock_arm3.py + JSON verified): this is *not* a custom
CAMB/CLASS implementation. It is a linear fluid system in
conformal time — CDM plus clock fluid with exact w(a) and
c_φ²(a) from Eq.(1), the khronometric mixed dispersion
c_eff²=c_φ²−λ/s+2λk_p²/(sF/M₀²) in the clock gradient term
only (the k⁴ term is metric, not fluid friction; putting it
in friction is wrong and blows up, and was corrected),
quasi-static Poisson with μ=1+3λ/2, Φ=Ψ, adiabatic initial
conditions at z=50. Horizon relativistic corrections to
Poisson/gauge are O(1) at k ~ H, so numbers there are
order-of-magnitude: signs and magnitudes, not a likelihood.
Arm 3 itself claims no C_ℓ; the exact+QS hybrid C_ℓ that
supersede this estimate are stage 5, below.

The negative band exists only for k ≲ 3H₀ comoving and turns
on late (onset a=0.17 at k=0.1H₀, a=0.37 at k=H₀; k ≥ 3H₀
never negative). Integrating the exact dispersion,
∫Γdt = 0.005, 0.014 and 0.026 e-folds at k/H₀ = 0.1, 0.3 and
1 respectively: **growth factor ≤ 1.026, no blowup.** A rate
Γ ~ 0.03–0.045H sustained for under one Hubble time is a
few-percent mode, not an instability in any observational
sense; there is no ghost, and the gradient-negative band,
though real, is cumulatively negligible at benchmark.

| k/H₀ | Φ₀ ratio vs ΛCDM | ISW amplitude ratio z=2→0 | Clock source today |
|---|---|---|---|
| 0.3 | 1.021 | 0.966 | 1.0% |
| 1 | 1.021 | 0.966 | 1.0% |
| 3 | 1.017 | 0.978 | 0.66% |
| 10 | 1.009 | 1.000 | 0.02% |
| 30 | 1.009 | 1.000 | 0.02% |

Clock clustering plus μ slightly deepens the potentials and
*reduces* late ISW decay by ~3.4% at horizon scales — the
opposite of an ISW excess. Since ISW is ~5–15% of C_ℓ at
ℓ < 30, this gives ΔC_ℓ/C_ℓ ≲ 0.5%, against cosmic variance
√(2/(2ℓ+1)) = 63% (ℓ=2), 22% (ℓ=10) and 13% (ℓ=30): **the
ISW stop is not triggered, by a >20× margin**, at
fixed-initial-condition normalization (an A_s refit absorbs
part of the potential offset). Stops as fixed in advance:
ISW excess, no; cumulative blowup, no; indistinguishable
only in the ISW channel, not model-wide. The honest
consequence cuts both ways: the horizon mode does not kill
λ=2×10⁻³, and it is not a detectable falsifier either.
Relabel pressure is therefore unchanged in kind —
distinguishing power remains the μ=Σ growth/lensing
correlation (+2.55% lensing power) and early clock radiation,
not ISW. Stage 5 below tests this prediction in the patched
CLASS and finds the same sign (low-ℓ TT suppression — but
larger at the lowest ℓ (−3.70% at ℓ=2) than the lite
≲0.5% estimate: the sign held, the low-ℓ magnitude did not,
and that discrepancy is unresolved — the lite scope's O(1)
horizon corrections and stage 5's O(λ) initial-condition
caveat are candidates, not demonstrated explanations; see
§7, stage 5). Cosmic variance
at ℓ=2 is 63%, so neither number is observable there. Owed before a journal-grade claim: θ*-matched
refit, real likelihood, nonlinear caustics.

**Likelihood — distance priors + BAO + growth (consistent,
not preferred).** Data (beam-clock-likelihood.md;
beam_clock_likelihood.py + JSON): Planck 2018 distance priors
[7] R=1.7502±0.0046, l_A=301.471±0.090, ω_b=0.02236±0.00015
with correlations (0.46, −0.66, −0.33); BAO 6dFGS/MGS D_V/r_d
plus BOSS DR12 D_M/r_d, D_H/r_d at z=0.38/0.51/0.61
(uncorrelated approximation, stated); growth BOSS fσ₈ =
0.4975±0.0451, 0.4575±0.0377, 0.4361±0.0344. Exact clock
ρ(a) from Eq.(1), δ₀=10⁻⁵; H₀, ω_c and σ₈ varied (weak
σ₈ prior 0.811±0.02); ΛCDM run on identical data and method.
Distance integrals validate against CAMB arm 1 at 0.1%
(r_d 146.95 vs 147.10 Mpc for ΛCDM).

| Model | χ² total | CMB | BAO | Growth | H₀ | ω_c | σ₈ |
|---|---|---|---|---|---|---|---|
| ΛCDM | 11.37 | 0.84 | 9.31 | 1.16 | 67.88 | 0.1207 | 0.806 |
| Clock λ=0 | 11.40 | 0.85 | 9.33 | 1.16 | 68.03 | 0.1214 | 0.806 |
| **Clock λ=2×10⁻³** | **11.42** | **0.86** | **9.33** | **1.17** | **68.04** | **0.1214** | **0.806** |
| Clock λ=4×10⁻³ | 11.45 | 0.86 | 9.33 | 1.19 | 68.04 | 0.1214 | 0.806 |

Δχ²(clock λ=2×10⁻³ − ΛCDM) = **+0.05**: statistically
indistinguishable on this data — no preference, no exclusion.
Extra parameters (λ, δ₀, M versus Λ) mean AIC/BIC favour
ΛCDM by roughly +4/+8: the model is viable, not preferred,
and this paper does not claim otherwise. Essential caveats:
the distance priors were derived in ΛCDM and are approximate
for early clock radiation; BAO correlations are ignored; and
free σ₈ with a weak prior absorbs much of the λ growth
enhancement, so a Planck A_s prior / full CMB likelihood
would constrain λ more, as the arm-2 fixed-grid bound
λ≲3.9×10⁻³ indicated. This likelihood tests consistency,
not discovery. Claim level: likelihood-consistent benchmark;
exact+QS C_ℓ follow below, the full Planck likelihood still
owed.

**Custom CLASS, stages 1–5 — exact λ patch validated at
low/mid k; exact+QS hybrid C_ℓ at fixed parameters.** The
exact gauge-invariant transfer owed in v1.3 was derived
properly rather than approximated (class-stage1.md,
class-stage2.md, class-stage3-equations.md, class-stage4.md,
class-stage5-cl.md; CLASS [8] v3.4.5), with a quasi-static
switch only where the exact clock is stiff, gated against
the exact runs (stage 5).

*Stage 1 (symbolic).* In Newtonian gauge,
∇·u = 3H + k²π/(a²w) − 3HA − 3ψ̇ and δX = w(π̇−wA):
no π̇ or π̈ in ∇·u, so the λ term is first-order in time in
these variables, not Ostrogradski. An auxiliary-field form
S_λ = M₀²λ∫√−g[u·∂σ + σ²/2], σ=∇·u on shell, makes the
patch first-order, with the σ–π coupling carrying the k⁴
dispersion after elimination.

*Stage 2 (background).* Exact Eq.(1) clock background patched
into CLASS and cross-validated against CAMB arm 1: ΛCDM
r_drag 147.097 vs 147.103 Mpc; clock r_drag 146.919 vs
146.925 Mpc — shift −0.178 Mpc in both codes, θ shift
−0.117% in both. A solver bug in the first version was
caught and discarded. **PPF correction, recorded plainly:**
CLASS defaults to use_ppf=yes and the stage-2 input did not
turn it off, so stage-2 perturbation numbers were PPF
approximation, not the exact λ=0 fluid, and their original
"exact" label was wrong. The background validation stands.
Exact fluid (use_ppf=no) versus stage-2 PPF P(k) differs by
−0.020% (k=0.001 h/Mpc), −0.266% (0.01), +0.166% (0.05),
+0.091% (0.1), +0.226% (0.2): small, but the label matters,
and no stage-2 TT number is cited here as exact.

*Stage 3 (exact equations).* Full Newtonian-gauge linear
equations derived symbolically (Einstein–Hilbert + P(X) +
λ auxiliary, varied before gauge fixing; a stage-1 sign
error in the σ–π coupling was caught, after which σ=∇·u
exactly). A=ψ exact for clock+dust (no slip, consistent with
the Σ derivation above); a non-singular reduction exists
(state ψ, π, δ, θ, with σ/ψ̇ from constraints). All three
validation limits pass from the exact equations, not
imported: λ=0 dispersion exact; quasi-static μ=Σ=1+3λ/2
relative to background fractions, normalization explicit;
ADM negative band plus k⁴ rise reproduced (k=100: 12064 vs
12062). The horizon instability is even weaker exactly than
in arm 3: an overdamped eigenvalue ~0.0011H₀ in-band, so
arm 3's Γ was an overestimate.

*Stage 4 (C patch).* The exact λ equations are implemented
in CLASS (Newtonian, flat, env-gated, use_ppf=no required;
no new state variable — (δ_fld, θ_fld) are the exact clock
degree of freedom). λ modifies the clock continuity equation
only; the Euler equation is the standard CLASS fluid equation
exactly (a kinematical identity, sympy-verified for general
P(X)); slip retains neutrino/photon shear scaled by
μ=1+3λ/2; the 00 constraint reduces exactly to CLASS's own
at λ=0, and adiabatic initial conditions are restored by an
O(λ(kτ)²) clock-velocity shift (disabling it changes P(k)
by ≤0.012%). Validation: **λ=0 P(k) bit-identical** to the
unpatched exact-fluid run; at λ=2×10⁻³,
P(k)/P_{λ=0}(k)−1 = −0.59% (k=10⁻⁴ h/Mpc), −0.43% (5×10⁻⁴),
+0.04% (0.001), +1.22% (0.002), +1.88% (0.01), +2.39% (0.03),
+2.61% (0.05), +2.74% (0.08) — horizon suppression turning
to subhorizon enhancement, no blowup, consistent with a
constant-μ=1.003 growth ODE (+2.2–2.6% in P), roughly half
at λ=10⁻³, converged in tolerance. This is the exact
equations, in code, agreeing with the analytic μ where they
should and departing from it at the horizon where they must.

*Stiffness, then stage 5 (QS switch + C_ℓ).* The clock
frequency reaches ω/H_c ~ 6000 at z~100, k=0.1/Mpc, so
high-k exact integration is prohibitively slow (0.2 h/Mpc
did not finish). Stage 5 (class-stage5-cl.md) therefore
implements a quasi-static switch on top of the stage-4
patch (Newtonian, use_ppf=no), matches it against the exact
no-QS runs within a pre-stated gate, and only then runs
TT/TE/EE plus lensing potential to ℓ=2000. The result is an
**exact+QS hybrid, not fully exact at high k or late times**,
and it is labelled that way throughout. Fixed parameters
throughout, no refit, no likelihood.

When QS is active the clock is slaved algebraically: the
σ attractor (the clock-velocity combination of stage 5 set
to zero, not the MG Σ above) is solved exactly for the clock velocity
using the stage-4 φ′ equation — this is where the
μ=1+3λ/2 growth enhancement enters φ′ — with the Euler QS
density δ_f = −(1+w)ψ/c_s² and the stock exact-fluid
pressure perturbation applied to the slaved values; φ stays
the dynamical variable, so there is no discontinuity in it.
Trigger: k/H_c > 10 and ω/H_c > 50 and (ω/k > 30 or
a > 0.01), with thresholds scaled so modes cannot switch
back in the dark-energy era. The ω/k condition was forced by
testing, not chosen for convenience: switching at ω/k ~ 5
in the radiation era drops a fast clock oscillation that
still carries an O(λθ_osc/ω) metric piece, giving 0.2–0.9%
threshold jitter in P(k) at k=0.5–1 h/Mpc (not integrator
tolerance: tightening it changed P by ≤0.0003%).

*QS gate (pre-stated ~0.1% in P(k)): pass.* Production QS
versus stage-4 exact no-QS at λ=2×10⁻³, z=0: 0.0000% for
k=10⁻⁴–0.005 h/Mpc (QS never triggers; bit-identical),
−0.011% (0.01), −0.042% (0.02), −0.018% (0.03), −0.008%
(0.05), −0.005% (0.07), −0.003% (0.08); **max on the k grid
0.063%** (k=0.0166 h/Mpc, a late low-k switch), grid max
0.013% for k ≥ 0.03, runtime 52 s exact → 6.6 s. Where no
exact reference exists, threshold variation bounds the
error empirically: production versus stricter thresholds
gives P(k) max 0.028% for k ≤ 0.4 h/Mpc (0.11% to
k=1.07 h/Mpc), and for C_ℓ (ℓ ≤ 2000) EE max 0.00006%
(primary polarization is effectively exact — for CMB k the
switch typically happens after recombination), φφ max
0.053% (ℓ=22; ≤0.010% for ℓ ≥ 701), TE ≤0.025% of
√(TT·EE), TT max 0.070% at ℓ=1606. So the high-ℓ TT λ shift
(+0.16% there) carries QS uncertainty up to ~0.07% and is
not a precision number; the lensing and low/mid-ℓ signals
are far above QS error. QS is leading order in (H_c/k)² and
(k/ω)², with the dropped-oscillation error bounded as above
— bounded empirically, not eliminated.

*C_ℓ runs.* h=0.6736, ω_b=0.02237, ω_cdm=0.1200,
A_s=2.1×10⁻⁹, n_s=0.9649, τ=0.0544, m_ν=0.06 eV, Newtonian,
use_ppf=no, ℓ_max=2000, lensing on: (a) λ=2×10⁻³ exact+QS
hybrid, (b) λ=0 exact clock fluid (not stage-2 PPF),
(c) ΛCDM control at the same h/ω/A_s. No parameter was
refit in any run. Lensing C_ℓ^φφ is from CLASS linear
sources (no nonlinear Halofit).

*Pure λ effect, (a)/(b)−1, unlensed.* This isolates λ at
fixed clock background:

| Channel | Shift at sampled ℓ |
|---|---|
| TT | −3.70% (ℓ=2), −3.32% (5), −1.32% (10), −0.18% (30), −0.48% (100), −0.17% (220), −0.15% (500), +0.14% (1000), +0.33% (2000) |
| EE | mostly <0.5% for ℓ≥30: +0.35% (100), −0.43% (220), +0.29% (500), +0.11% (1000); reionization bump reshaped, −3.14% (10), +0.87% (5) |
| TE | ΔTE/√(TT·EE): −1.25% (10), +0.24% (100), −0.11% (300), −0.16% (800), +0.12% (1000) |
| Lensing φφ | +3.79% (2), +2.37% (30), +2.61% (100), +3.00% (500), +3.11% (1000), +3.18% (2000) |

Low-ℓ TT is suppressed, not enhanced (stage 5 labels this
ISW suppression; no ISW-only decomposition of the transfer
was run, so that attribution is not demonstrated here). The
magnitude is a discrepancy, stated plainly and left
unresolved: arm 3 estimated ΔC_ℓ/C_ℓ ≲ 0.5% at ℓ < 30,
whereas stage 5 gives −3.70% at ℓ=2, −3.32% at ℓ=5 and
−1.32% at ℓ=10 — several times the lite estimate at the
lowest ℓ. Agreement in sign is not agreement, and the
stage-5 low-ℓ number is not claimed consistent with arm 3:
arm 3 carried O(1) horizon corrections and stage 5 carries
the O(λ) initial-condition caveat below, and which accounts
for the difference is open. Cosmic variance (63% at ℓ=2)
means data will not settle it there. Sub-0.5% at the sampled
ℓ ≥ 30, peaks essentially unchanged (221, 537, 816/815,
1131, 1429 for λ/λ=0). Percent-of-TE is
meaningless near zero crossings, hence the √(TT·EE)
normalization. Lensed TT/EE shifts are similar (TT −0.18%
at ℓ=220, +0.22% at 1000, +0.29% at 2000). Bin means for TT
run −1.09% (ℓ=2–30), −0.38% (31–100), −0.23% (101–300),
+0.02% (301–700), +0.09% (701–1200), +0.13% (1201–2000),
while φφ rises +2.48% to +3.16% with ℓ: consistent with the
stage-4 P(k) +2.4–2.7% plus the μ factor in φ per unit δ.
**Lensing potential +2.4–3.2% is the cleanest λ signature**,
and it points the same way as arm 2 — more structure, not
less; nothing in stage 5 softens the S8 direction stated
above.

*Cosmic-variance Δχ² are diagnostics, not constraints.*
Diagonal CV-only Δχ² (f_sky=0.7, ℓ=2–2000, fixed parameters,
no noise, no refit) for the pure λ effect: TT 3.3, EE 5.7 —
the primary λ signal at λ=2×10⁻³ is at most ~2σ CV-only and
will shrink under refit and Planck noise (Planck TT is
roughly CV-dominated to ℓ~1500, EE noise-dominated over much
of the range, so real Planck errors are larger). The φφ
CV-only Δχ²=1370 is *not* the relevant number and must not
be quoted as one: Planck lensing reconstruction errors are
far above φφ cosmic variance (few-% on the lensing
amplitude), so a +3% φφ shift is order ~1σ of Planck
lensing, not a detection. These Planck comparisons are
indicative only; no Planck likelihood or noise curves were
used.

*Versus the ΛCDM control, fixed parameters.* The clock
background differs (0.48% of the radiation era, non-Λ w(a)):
at fixed h/ω, 100θ* = 1.042977 (clock, λ-independent) versus
1.044201 (ΛCDM), **−0.117%**, with z_rec=1088.80 versus
1088.78 and r_s=146.92 versus 147.10 Mpc. A θ* shift that
size is several times Planck's ~0.03% θ* error *at fixed
parameters*. It is expected to be mostly absorbed by an
h/ω refit —
arm 1 demonstrated the θ*-matched H₀ version in CAMB, at a
+0.8σ H₀ price — but that refit was not done here, and
"mostly absorbed" remains an expectation to be tested,
not a result. Accordingly (a)/(c) high-ℓ differences are
background/θ*-dominated, not λ: TT −3.72% (ℓ=2), +0.12%
(220), +0.60% (1000), +1.07% (1500), −0.07% (2000); EE up to
±2.2% at high ℓ (+1.98% at 800, −1.52% at 1500, +2.24% at
2000), with λ=0 versus ΛCDM EE nearly the same; peaks shift
+0/+0/+2/+2/+2 in ℓ; φφ +2.2% (ℓ=30) to +2.50% (2000), the
clock background alone giving −0.2 to −0.7% φφ and λ more
than compensating. The CV-only fixed-parameter Δχ² versus
ΛCDM (TT 67, EE 289) mainly prices the un-refit θ*/damping
shift and must not be quoted as evidence against the model —
nor, by the same token, may any fixed-parameter number here
be quoted as evidence for it.

*Stage-5 caveats.* Exact+QS hybrid: not fully exact at high
k, and the high-ℓ TT λ shift is only ~2× its QS uncertainty.
Initial conditions are still stage-4 (adiabatic GR series
plus the constraint-restoring O(λ(kτ)²) clock-velocity
shift; the true O(λ) IC series is not implemented, stage-4
sensitivity ≤0.012% in P(k) — the low-ℓ TT −3.7% should be
read with that O(λ) IC caveat, though the shift is much
larger). Stock RSA/TCA/UFA approximations retained; flat
only. Fixed parameters, no refit, no likelihood: versus-ΛCDM
shifts and CV Δχ² values are diagnostics, not constraints.
**Next owed before any data claim: a parameter refit, at
least θ*-matched, plus a real likelihood** (§10).


## 8. Boundary results that led here

Briefly, from the program ledger: expansion-from-rest failed
for the BTR-A scalar (inserted branch), cubic Galileon
(initiates, gradient instability at t ≈ 1.15), Hu–Sawicki
f(R) (algebraic/ghost), and Einstein–Lemaître (measure-zero
static point); no surveyed published mechanism passes
R1-strict either. Size-ratio restoration failed for ξR|Ψ|²,
Maxwell vector, disformal and z-current couplings, and the
elastic solid (ghost domain exhausted in evolution). Within
phase-clock itself: the dust-like BTR-A clock has mixed
c_s² = −λ/(2+3λ) (gradient instability, Γ = 7H at k = 100H),
because its effective sound speed is far below λ; and
candidate A, P ∝ X²⁰ at Ω_clock = 0.01, passed cutoff and
PPN but was killed by growth (smooth 4.0% at recombination,
fσ₈ −5 to −13%). The dark-energy clock escapes that kill
because it is 0.12% at recombination. Skepticism at each step
became stop conditions, not verdicts.

## 9. Tuning ledger, limits, what is not claimed

Named tunings: M (M⁴ = 2ρ_DE class — the Λ coincidence debt
relabelled in a scale, not solved), charge Q (δ₀ = 10⁻⁵),
λ=2×10⁻³ (bound ≲3.9×10⁻³ fixed-grid), radial stiffness, β = 0 forced, standard Ω_m, Ω_r, H₀.
Not claimed: origin of expansion or inflation (R1-stated
only), isotropization, CDM identity, solution of the
coincidence problem, CMB likelihood, fully exact high-k
C_ℓ (stage 5 is an exact+QS hybrid at fixed parameters, §7).
Owed: θ*-matched parameter refit, full Planck/DESI likelihood,
nonlinear caustics, higher PN, dynamical radial sector.

## 10. Next tests

Arms 1–3, the distance-prior likelihood and CLASS stages 1–5
(exact+QS hybrid C_ℓ, fixed parameters) are reported in §7.
Stage 5 found low-ℓ TT suppression rather than an excess,
but several times arm 3's ≲0.5% lite estimate at the lowest
ℓ; that magnitude discrepancy is unresolved (§7) and an
ISW-only decomposition is among the items owed. Owed:

1. **Parameter refit, at least θ*-matched.** The stage-5 C_ℓ
   are at fixed parameters, where the clock's θ* sits
   −0.117% from the ΛCDM control; until h/ω (and then the
   full parameter set) are refit, no versus-ΛCDM C_ℓ number
   or CV Δχ² is a constraint in either direction. The refit
   must report its price, as arm 1 did, not just its residuals.
2. Real full likelihood against Planck (primary + lensing,
   with actual noise, not cosmic variance alone), DESI and
   weak-lensing data, with physical-density mapping
   (G_c vs G_N) done carefully; the λ≲3.9×10⁻³ fixed-grid
   bound, the +2.4–3.2% φφ shift and the S8 direction are
   the quantities at risk. Also owed in code: the true O(λ)
   initial-condition series and curvature.
3. Nonlinear clock evolution (caustics), 1.5PN, and a
   dynamical radial sector: does charge protect ρ > 0
   through all eras in this P(X) regime?

## 11. Conclusions

Time can be taken to be the phase of a conserved current,
and that clock can be the dark energy, without immediate
contradiction with the background expansion, local gravity
at the order checked, the tensor speed, or perturbative
health outside a slow horizon mode. That is the whole of
the present claim. The benchmark is fine-tuned in its
charge, carries the coincidence debt in its scale M,
leaves cold dark matter and the origin of expansion
unexplained, and has faced a CAMB background and linear growth (which
moved its benchmark from λ=10⁻² to 2×10⁻³) and a
Boltzmann-lite horizon/ISW test, a distance-prior likelihood
at Δχ²=+0.05 versus ΛCDM, and an exact-λ CLASS patch
validated at low/mid k, and exact+QS hybrid C_ℓ to ℓ=2000
at fixed parameters (QS gate 0.063% in P(k); low-ℓ TT ISW
suppression −3.70% at ℓ=2, sub-0.5% at sampled ℓ ≥ 30;
lensing φφ +2.4–3.2%) — but not yet a θ*-matched refit or
the full Planck likelihood, which remain the decisive gates,
and not fully exact C_ℓ at high k. Fixed-parameter and
cosmic-variance-only numbers in §7 are diagnostics, not
constraints or detections. Its value is
that it is explicit, traceable and falsifiable — through
the μ=Σ growth/lensing correlation and early clock
radiation; the horizon mode, tested in arm 3 and again in
the stage-5 C_ℓ, is neither
fatal nor detectable — where the
many boundary results of §8 were not.

## Acknowledgments

Claude (Anthropic) served as adversarial reviewer: several
stop conditions, the test-field warning, and the
clock-kinetic lever came from that review; its structural and
F-tracking claims were tested and did not hold, which is
recorded in the ledger. Calculations and audits by Muse
under the author's direction.

## References

[1] D. Blas, O. Pujolàs and S. Sibiryakov, *Models of
non-relativistic quantum gravity: the good, the bad and the
healthy*, arXiv:1007.3503.

[2] D. Blas and S. Sibiryakov, khronometric phenomenology,
arXiv:1110.2195.

[3] B. P. Abbott et al. (LIGO/Virgo), *GW170817: Observation
of Gravitational Waves from a Binary Neutron Star Inspiral*,
arXiv:1710.05832.

[4] J. Oost, S. Mukohyama and A. Wang, *Constraints on
Einstein-aether theory after GW170817*, arXiv:1802.04303.

[5] Planck Collaboration, *Planck 2018 results. VI.
Cosmological parameters*, arXiv:1807.06209. Inputs used here
via this program's G3 scaffold.

[6] N. Arkani-Hamed, H.-C. Cheng, M. A. Luty and S. Mukohyama,
ghost condensation; and degenerate Hořava bound mapping,
arXiv:2101.00641, as cited in the program audits. Exact
bibliographic details of the former should be confirmed at
journal submission.

[7] L. Chen, Q.-G. Huang and K. Wang, *Distance priors of
the Planck 2018 data*, arXiv:1808.05724.

[8] D. Blas, J. Lesgourgues and T. Tram, *The Cosmic Linear
Anisotropy Solving System (CLASS)*, arXiv:1104.2932.
Patched version and stage reports in the program record.

## Data and code availability

All numbers in this paper are reproduced in the Appendix
and traceable to the program audit record: scope, Audit 1,
perturbation audit, clock-kinetic test, tracking window,
Audit 2 (candidate A), and the B audit / model file, with
their Python scripts and JSON outputs
(phase_clock_b_results.json,
phase_clock_audit2_results.json, and siblings). The v1.4 distance-prior likelihood
(beam_clock_likelihood.py + JSON) and CLASS stages 1–5
(class-stage*.md including class-stage5-cl.md,
class_stage*_*.py/JSON, patched class-beam/ with the
stage-5 .ini files and outputs) are in the record; stage 5
is an exact+QS hybrid at fixed parameters, no refit or
likelihood. CAMB arm 1 and arm 2/edge scripts,
tables and JSON (beam_clock_camb_arm1.py,
beam_clock_rho_w_table.csv, beam_clock_arm2.py,
beam_clock_lambda_edge.py, beam_clock_arm3.py +
beam_clock_arm3_results.json) are in the record. Audit files are available from the author
and are intended to accompany any public release.

## Appendix: B-audit numbers (phase_clock_b_results.json)

Background (z, y, clock fraction, w): 10⁹, 4.64×10¹⁴,
0.004797, 0.33333; 3400, 5369.5, 0.002401, 0.33325;
1100, 563.32, 0.001176, 0.33254; 100, 5.424, 0.000160,
0.23991; 10, 1.01322, 0.001722, −0.94913; 2, 1.000270,
0.07492, −0.99892; 0, 1.00001, 0.68611, −0.99996.
δ scan early clock/radiation: 0.02→112.34, 10⁻³→2.228,
10⁻⁴→0.1038, 3×10⁻⁵→0.02085, 10⁻⁵→0.004820.
λ=10⁻²: F=16.466 M₀²H₀², c_φ²=5.00×10⁻⁶,
Γ_max=0.10059H, k_unstable=2.859H, D_A ratio 0.999947,
H(z) ratios 1.000034 (z=1), 1.000593 (z=1100),
D₀ ratio 1.03593, f₀ 0.53077 vs ΛCDM 0.52595.
λ=10⁻³: Γ=0.03173H, k<2.843H, D₀ ratio 1.00337.
Scripts: phase_clock_b_model.py etc., in program record.
Arm 3 (beam_clock_arm3_results.json, λ=2×10⁻³, δ₀=10⁻⁵):
cumulative e-folds 0.00500 / 0.01398 / 0.02554 at
k/H₀=0.1 / 0.3 / 1, onset a=0.173 / 0.192 / 0.368, k≥3 never
negative; Φ₀ ratios 1.0209 / 1.0208 / 1.0168 / 1.0091 / 1.0090
and ISW ratios 0.9658 / 0.9660 / 0.9778 / 1.0001 / 0.9996 at
k/H₀=0.3 / 1 / 3 / 10 / 30. Boltzmann-lite scope as in §7;
not C_ℓ (stage 5 below supersedes it).

Likelihood (beam_clock_likelihood_results.json): ΛCDM χ²=11.37,
clock λ=2×10⁻³ χ²=11.42 (CMB 0.86, BAO 9.33, growth 1.17),
H₀=68.04, ω_c=0.1214, σ₈=0.806, Δχ²=+0.05. CLASS stage 4
(class-stage4.md): λ=2×10⁻³ P(k) shifts −0.591/−0.431/+0.044/
+1.218/+1.861/+1.882/+2.174/+2.392/+2.605/+2.688/+2.744% at
k=0.0001/0.0005/0.001/0.002/0.005/0.01/0.02/0.03/0.05/0.07/0.08
h/Mpc; λ=0 bit-identical.

CLASS stage 5 (class-stage5-cl.md, exact+QS hybrid, fixed
parameters, no refit/likelihood): QS versus exact P(k)
0.0000% (k=10⁻⁴–0.005 h/Mpc), −0.011/−0.042/−0.018/−0.008/
−0.005/−0.003% at k=0.01/0.02/0.03/0.05/0.07/0.08, grid max
0.063% at k=0.0166; threshold spread TT ≤0.070%, φφ ≤0.053%,
EE ≤0.00006%. Pure λ (λ=2×10⁻³ hybrid vs λ=0 exact, unlensed):
TT −3.70/−3.32/−1.32/−0.18/−0.48/−0.17/−0.15/+0.14/+0.33% at
ℓ=2/5/10/30/100/220/500/1000/2000; φφ +3.79/+2.37/+2.61/
+3.00/+3.11/+3.18% at ℓ=2/30/100/500/1000/2000; EE and TE as
in §7. CV-only fixed-parameter Δχ² (f_sky=0.7, diagnostics
only): pure λ TT 3.3, EE 5.7, φφ 1370 (not a detection;
Planck lensing errors far above φφ CV); versus ΛCDM TT 67,
EE 289 (un-refit θ* dominated). Fixed-parameter 100θ*:
clock 1.042977, ΛCDM 1.044201 (−0.117%); r_s 146.92 vs
147.10 Mpc. Next owed: θ*-matched refit + real likelihood.

*The sphere gets its own proof, or it doesn't get the claim.
The clock gets its likelihood, or it doesn't get the claim
either.*
