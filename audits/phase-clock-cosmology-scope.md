# Phase-Clock Khronometric Cosmology — Exact Action Scope

**Date:** 2026-12-17. **Decision:** Domenic picked candidate 1,
khronometric / phase-clock. **Goal: a new cosmology (framework),
not a dark-sector model inside ΛCDM.** Time, foliation and
direction are to come from a conserved-current field; GR/ΛCDM
numbers must be recovered as a limit or the framework is not
working. **Status: scope only. No evolution run, nothing adopted
beyond this candidate, nothing published.**

Conventions here: signature (−,+,+,+), c=ħ=1. Standard khronometric
references mostly use (+,−,−,−); every sign/coefficient mapping
below is flagged **to-verify in the audit derivation** before any
published bound is imported numerically.

---

## 1. Standard healthy khronometric IR action (starting point)

Healthy = non-projectable Hořava / khronometric EFT
(Blas–Pujolàs–Sibiryakov and related work): Einstein gravity plus
a scalar khronon φ with everywhere timelike gradient, entering
only through the unit normal to its constant-φ hypersurfaces,

  u_μ ≡ ∂_μ φ / sqrt(−g^{αβ} ∂_α φ ∂_β φ),   u_μ u^μ = −1
  (in our signature; references in (+,−,−,−) write u²=+1).

Lowest-derivative action (structure as in Blas–Sibiryakov,
arXiv:1110.2195, Eq. (4), their signature):

  S_kh = −(M²/2) ∫ d⁴x √−g [ R + α (u^μ ∇_μ u_ν)²
                              + β ∇_μ u^ν ∇_ν u^μ
                              + λ (∇_μ u^μ)² ]

i.e. acceleration², a shear/extrinsic-curvature combination, and
expansion² (∇·u)², with dimensionless couplings α, β, λ.
Equivalently it is hypersurface-orthogonal Einstein-aether with
λ≡c₂, β≡c₁+c₃, α≡c₁+c₄ (arXiv:1507.07687; 1412.4828).
**In our (−,+,+,+) convention we will write**

  S_kh = (M₀²/2) ∫ d⁴x √−g [ R − α a_μ a^μ − β ∇_μ u^ν ∇_ν u^μ
                                − λ (∇_μ u^μ)² ],
  a_μ ≡ u^ν ∇_ν u_μ,

**with the sign mapping α,β,λ ↔ literature to-verify term by
term in the audit** (do not import a bound until the mapping and
the tensor/scalar speeds are re-derived in our convention).

Defining properties of the standard theory:

- **Reparameterization symmetry φ → f(φ)**, f monotonic
  (arXiv:1110.2195): only the foliation is physical, the clock's
  rate is not. This is exactly what the Beam modification breaks
  (§2) — deliberately.
- Degrees of freedom: 2 graviton + 1 scalar (foliation bending),
  plus instantaneous (non-propagating) interactions characteristic
  of khronometric vs Einstein-aether. Scalar sound speed in
  literature conventions c_s² = (β+λ)/α (to-verify mapping).
- Non-projectable version is the healthy one (no instability /
  strong coupling of the projectable version in Minkowski), PPN
  compatible for appropriate parameters.

## 2. Minimal Beam modification (the candidate)

One complex scalar Ψ = ρ e^{iΦ}, ρ ≥ 0. **The khronon is the
phase: φ ≡ Φ.** No separate clock field, no separate dark sector
added on.

  S = S_kh[g, u(Φ)]  +  ∫ d⁴x √−g [ −(∂ρ)² − ρ² (∂Φ)² − V(ρ) ]
      + S_matter[g, standard fields]        (matter minimally
                                              coupled to g only)

- Kinetic normalization is BTR-A's: −|∂Ψ|² = −(∂ρ)² − ρ²(∂Φ)²,
  no ½. Ordinary matter sees only g_μν (no direct Φ/ρ coupling;
  any such coupling would be a new postulate, not in v1).
- **Couplings α, β, λ are constants.** ρ does NOT enter the
  khronometric couplings in v1. ρ enters only through the Ψ
  kinetic term and V(ρ). ρ-dependent couplings α(ρ) etc. are
  explicitly excluded from v1 (free functions = tuning surface;
  only revisit if v1 fails for a stated structural reason and
  Domenic re-scopes).
- **Potential — recommendation: scaled BTR-A shape, not literal
  BTR-A units, not fully generic.**

    V(ρ) = m²ρ² − (m²/4ρ_*²) ρ⁴ + (m²/30ρ_*⁴) ρ⁶

  This is V=ρ²−ρ⁴/4+ρ⁶/30 with the two scales the old units
  (m=1, 8πG=1) hid made explicit: mass m and amplitude scale ρ_*.
  Literal BTR-A units would put ρ ~ Planckian and m ~ Planck,
  which is a hidden extreme postulate, not loyalty. Fully generic
  V(ρ) is a free function. Scaled shape keeps the Q-ball-capable
  attractive quartic + stabilizing sextic and costs exactly two
  numbers, m and ρ_*. Whether the attractive term is ever
  dynamically relevant at cosmological ρ is an audit output, not
  an assumption; if it is not, the honest record is "effectively
  m²ρ², BTR-A shape inert at this scale."

### 2.1 Correction to the naive current claim (central)

The action depends on Φ only through derivatives (u(∂Φ) and
ρ²(∂Φ)²), so there is an exact shift symmetry Φ → Φ + const and
an exact conserved Noether current. **But it is not
j_μ = 2ρ² ∂_μΦ.** The khronometric terms also depend on ∂Φ (and
∂∂Φ), so

  J^μ_total = 2ρ² ∂^μΦ + J^μ_kh(α,β,λ; u, ∇u, …),   ∇_μ J^μ_total = 0,

and 2ρ²∂Φ alone is conserved only if α=β=λ=0 (plain GR + complex
scalar). The audit must derive J_kh explicitly and report, on each
background, the ratio |J_kh| / |2ρ²∂Φ|. Beam-content claim is
therefore: *the clock is the phase of a charged field and the
exact conserved current is the total shift current* — not the
textbook U(1) current by itself. If J_kh dominates wherever the
framework does anything new, "current is fundamental" weakens to
"khronon with a charged dressing" and must be recorded that way.

### 2.2 What is genuinely new here

1. **Clock rate becomes physical.** ρ²(∂Φ)² breaks φ→f(φ):
   Φ̇ is measurable (it carries charge and energy), unlike
   standard khronometric where only the foliation exists.
2. **Amplitude-supplied kinetic term for the clock.** Standard
   khronometric scalar kinetic is controlled by α, and observation
   squeezes α tiny (§4), pushing c_s²=(β+λ)/α huge / strong-
   coupling territory. Here Φ also has canonical kinetic ρ²(∂Φ)².
   Whether that rescues scalar health at α≈0 — or is negligible at
   allowed ρ — is the single most interesting G0 question and is
   not prejudged.
3. **Charge as cosmological content.** A winding phase carries
   conserved charge density; at fixed charge the ρ sector has an
   effective potential ~ Q²/(a⁶ρ²) + V(ρ) (coefficients to derive),
   the complex-scalar route to dust-like behaviour. Dark-matter-
   like behaviour, if any, must come out of the clock field itself,
   not an added sector.

## 3. Phase periodicity vs monotonic clock; defects

- Φ is an angle: Ψ is single-valued, Φ ∈ S¹. A clock must be
  monotonic and unbounded. Resolution used here: **work on the
  covering space** — Φ is a real field in a winding sector,
  Φ(t) increasing without bound (Φ̇>0 branch stated), Ψ=ρe^{iΦ}
  automatically single-valued. This is standard for rotating
  complex scalars / Q-balls; it is a stated sector choice, not
  derived. The opposite winding (Φ̇<0) is the time-reversed
  branch; which branch, and the initial Φ̇, are R1-stated initial
  data with measure/tuning named.
- **ρ=0 is a genuine breakdown locus:** phase undefined, u(Φ)
  undefined, foliation undefined. Vortices/defects (ρ=0 cores with
  spatial winding) are where this cosmology's time literally does
  not exist. v1 domain: ρ > 0 everywhere on the claimed background,
  with ρ_min reported. Stop condition if the cosmological solution
  drives ρ→0 (e.g. ρ oscillating through zero as an ordinary
  massive scalar would — note a *rotating* complex scalar at fixed
  nonzero charge does not pass through ρ=0; the charge is what
  protects the clock, and the audit must verify this on the actual
  solution, including perturbations).
- Timelike-gradient condition: (∂Φ)² < 0 everywhere on domain
  (our signature). Gradient turning spacelike = foliation failure,
  stop/flag, same status as ρ=0.
- Caustics of the foliation (constant-Φ surfaces crossing) are a
  known khronon/mimetic-class risk; v1 claims only backgrounds and
  linear perturbations where the foliation is regular, stated.

## 4. GR recovery and the squeeze (numbers, with sources)

- **GW170817:** tensor speed c_GW = (1−β)^{−1/2} in khronometric
  conventions, so |β| ≲ 10⁻¹⁵ (arXiv:2101.00641, §5.1; mapping
  to-verify). β is effectively zero. No cancellation available.
- **PPN:** only preferred-frame α₁, α₂ deviate; |α₁| ≲ 10⁻⁴,
  |α₂| ≲ 10⁻⁷. In standard khronometric α₁, α₂ ∝ (α−2β), so
  α≈2β was the old cancellation route — **GW170817 kills its
  usefulness: β≈0 forces α≈0 too** (arXiv:2101.00641: solar-system
  bound then gives α≈β≈0; in the α≪λ regime α₂≈−α/2, i.e.
  α ≲ 2×10⁻⁷, conventions to-verify).
- **What survives: λ.** Relatively unconstrained locally
  (λ ≲ 0.01 quoted in arXiv:2207.05858; special degenerate values
  λ≈−1/2, −2/3 appear in the degenerate-Hořava variant,
  arXiv:2101.00641 — different theory, not imported). Cosmology
  bounds the Friedmann-vs-Newton G mismatch at percent level
  (1.8% in the ΘCDM analysis, arXiv:1305.0009 — related model,
  indicative only, to-verify for this action).
- **Caveat that cuts both ways:** all above bounds are for standard
  khronometric. The ρ²(∂Φ)² term changes the scalar sector, so
  PPN α₁,α₂ and c_s must be **re-derived for this action** before
  claiming either exclusion or evasion. Tensor speed is expected
  to still be set by β alone (Ψ kinetic does not touch tensor
  kinetic/gradient at quadratic order on Minkowski/FLRW — to
  verify, not assume). If ρ is cosmologically tiny in Planck units,
  standard bounds apply essentially unchanged and the framework is
  GR + tiny λ term + complex scalar: that is the relabel risk (§7).

## 5. FLRW background: the key triviality question

In exact FLRW with Φ=Φ(t), symmetry forces u to be the cosmic-time
normal: acceleration a_μ=0, shear=0, ∇·u = 3H (sign by convention).
Known standard result: minimal khronometric FLRW differs from GR
**only by a renormalization of the gravitational constant in the
Friedmann equation** (G_c vs G_N, a function of β,λ; form
to-derive), expansion history otherwise standard
(arXiv:1305.0009 on minimal models). So for this candidate:

- Background new content = (i) constant G_c/G_N mismatch from λ
  (β≈0), plus (ii) whatever the rotating Ψ sector does as a
  cosmological fluid (charge-protected ρ, equation of state from
  Q²/a⁶ρ² vs V(ρ) balance — dust-like, stiff, or other, to derive),
  plus (iii) J_kh contribution to charge conservation on FLRW.
- It does **not** derive expansion, isotropize sizes, or remove
  Λ/initial data. R1-stated bar: a_i, Φ̇_i (or charge Q), ρ_i,
  branch sign named with numbers. Anyone claiming more for v1 is
  overselling; the framework claim is about what time/direction/
  dark content are, tested in perturbations and local gravity.
- **Falsifiable differences to compute (not assert):**
  1. G_c/G_N ≠ 1 at λ level — BBN/CMB vs local G, percent-class.
  2. Scalar-mode speed and anisotropic stress in perturbations;
     rescaling of Poisson-equation G and extra anisotropic stress
     are the known khronometric CMB/LSS signatures
     (arXiv:1410.6514), here modified by ρ²(∂Φ)².
  3. Ψ-charge fluid: Jeans/sound scale of the rotating condensate,
     halo cores vs CDM cusps, possible Q-ball structures (R3).
  4. Preferred-frame PPN α₁,α₂ re-derived with ρ kinetic present.
  5. Early universe: ghost-condensate-like regime is *possible in
     the khronometric class* (UV-completed ghost inflation,
     arXiv:1402.4964) but is **not** part of v1; no inflation claim
     until separately scoped. BTR-A sextic tail inflation already
     audited (R1 fail, r≈0.39) and is not re-run by the back door.

## 6. Postulates and tuning (named, R1-stated)

| Postulate | Status / size |
|---|---|
| α | ≈0 forced (≲10⁻⁷ class, to re-derive with ρ term) |
| β | ≲10⁻¹⁵ (GW170817), set β=0 in v1, stated |
| λ | one live framework coupling, ≲10⁻² class, grid stated before runs |
| m, ρ_* | Ψ scales; values/grids stated before runs, not fit after |
| Charge Q (or Φ̇_i), ρ_i, a_i, branch Φ̇>0 | initial data, numbers + measure stated |
| Λ | still present in v1 unless Ψ sector demonstrably replaces it (not claimed) |
| Matter minimal coupling to g | stated; no direct Φ/ρ-matter coupling |
| Winding sector, ρ>0, (∂Φ)²<0 | domain postulates, monitored |

Tuning honesty: β=0 exactly is a tuning unless a symmetry is
supplied (none supplied in v1 — recorded as observationally forced
tuning, same status as in published khronometric work). Ω-type
abundances tuned via Q/m/ρ_* are R1-stated tuning if named as
numbers; unnamed or post-hoc tuning is a stop.

## 7. Gates (adapted) and stop conditions (fixed now)

- **G0:** exact action in our convention, sign mapping verified;
  DOF count (expected 2 graviton + 1 Φ scalar + 1 ρ = 4, plus
  instantaneous mode — to verify, reparameterization breaking must
  not add an Ostrogradski mode; ρ²(∂Φ)² is lower-derivative so
  none expected, but Hamiltonian/quadratic-action check required);
  ghost/gradient scan on Minkowski + FLRW; c_T, c_s(Φ), c_s(ρ);
  J_total derived; constraint propagation; α=β=λ=0 recovery =
  GR + complex scalar exactly; ρ=const, V=0 limit sanity check.
- **G1:** PPN α₁,α₂ re-derived for this action; c_GW; binary-pulsar
  / Cherenkov status cited or computed; no screening invoked
  unless derived.
- **G2:** FLRW background: G_c(λ), Ψ fluid w(a), charge
  conservation incl. J_kh, ρ>0 and timelike Φ throughout.
  Isotropy is ansatz + foliation, **not** an R2 sizes pass.
- **G3:** eras vs G3 scaffold numbers (z_eq, BBN, z_*, r_drag) with
  G_c and Ψ fluid included, one parameter set.
- **G4:** linear perturbations: scalar speeds, anisotropic stress,
  Jeans scale, growth vs CDM.
- **G5:** CMB/BAO/growth/halo numbers vs cited bounds
  (|g_*|≲0.01 is perturbation statistical anisotropy, not
  background shear — do not conflate, per prior audit).

**Stop conditions:**
1. Ghost or gradient instability on claimed domain → boundary.
2. PPN or c_GW outside bounds after honest re-derivation → boundary
   (no screening patch in v1).
3. Phase-clock not derived from the current field — e.g. solution
   only works with Φ decoupled from ρ/charge, or J_kh dominates and
   ρ is spectator everywhere new physics appears → relabel.
4. **Triviality:** FLRW + linear perturbations identical to
   GR+ΛCDM+complex-scalar-DM within stated precision at all allowed
   λ, with no falsifiable difference above observational reach →
   recorded as relabel/benchmark, not a new cosmology.
5. ρ→0 or (∂Φ)²→0 on the claimed solution → domain breakdown,
   boundary at that scope.
6. Extra DOF / Ostrogradski mode from reparameterization breaking
   → G0 fail.
7. Unnamed initial data or post-hoc parameter fitting → R1-stated
   fail.

## 8. First audit spec (ready to run, NOT run here)

**Audit 1 = G0 + FLRW background, analytic first, no evolution
until analytic checks pass.**

1. Fix convention mapping; write action in (−,+,+,+); re-derive
   c_T(β) and confirm β=0 v1 choice; quadratic action on Minkowski
   with ρ=ρ₀ const, Φ=ωt: DOF, kinetic signs, c_s for Φ and ρ
   modes as functions of (α,λ,ρ₀,ω,m). Question: does ρ₀² kinetic
   keep Φ healthy and finite-c_s at α=0?
2. Derive J_total exactly; FLRW reduction of J_kh; charge
   conservation equation for Q(a).
3. FLRW equations: Friedmann with G_c(λ), ρ equation at fixed
   charge, w_Ψ(a) in limiting regimes (charge-dominated,
   mass-dominated, sextic), ρ>0 protection check.
4. Parameter grid stated in the audit file before any numeric work:
   β=0; α ∈ {0, 10⁻⁷} (boundary values); λ ∈ {0, 10⁻³, 10⁻²}
   (sign per verified mapping); m, ρ_*, Q chosen by stated
   abundance target Ω_Ψ h² = 0.1200 as named tuning, with the
   tuning count reported (how many of m,ρ_*,Q remain free after).
5. Verdict options, both recorded: (a) healthy clock + non-trivial
   λ/charge signatures → proceed to G1/G4 scope; (b) ghost,
   strong coupling, ρ=0, or triviality → boundary result, no
   retuning, no ρ-dependent couplings patch without re-scope.

**Not claimed:** origin of expansion, R1-strict, R2 sizes,
inflation, Λ removal, MOND, any G3–G5 result.

## 9. Biggest risk (stated up front)

**The squeeze may already have decided it.** GW170817 + PPN leave
standard khronometric with α≈β≈0 and only a percent-class λ, whose
FLRW effect is a constant G rescaling. If the ρ²(∂Φ)² term is too
small at cosmologically allowed ρ to change scalar health, PPN, or
perturbations measurably, v1 collapses to GR + λ-rescaling +
complex-scalar dark matter — a model, exactly what Domenic said
the goal is not. The candidate lives or dies on Audit 1 question 1:
whether charge-supplied clock kinetic is dynamically important at
allowed parameters. That is a calculation, and it should be done
before any cosmology is built on top.

### Sources consulted for this scope
- Blas–Sibiryakov, arXiv:1110.2195 (khronometric action,
  reparameterization symmetry, healthy non-projectable).
- Blas, arXiv:1507.07687; Blas et al., arXiv:1412.4828 (aether
  mapping λ=c₂, β=c₁+c₃, α=c₁+c₄; phenomenology).
- Degenerate Hořava, arXiv:2101.00641 (c_GW=(1−β)^{−1/2},
  |β|≲10⁻¹⁵, α₁/α₂ ∝ α−2β, α≈β≈0).
- arXiv:2207.05858 (λ ≲ 0.01 class, α/β stringently bounded).
- Audren et al., arXiv:1410.6514 (CMB/LSS signatures: Poisson G
  rescaling, anisotropic stress).
- arXiv:1305.0009 (minimal khronometric FLRW = G renormalization
  only; ΘCDM percent-level G-mismatch bound, indicative).
- Ivanov–Sibiryakov, arXiv:1402.4964 (ghost-inflation embedding;
  noted, not claimed).
All coefficient-level imports to-verify against our signature in
Audit 1; no number above is used as a derived result of this action.
