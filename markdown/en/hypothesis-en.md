# Hopfion (Ring) Lightning Hypothesis — Formation Timescales and Observational Tests

## Abstract

Could a lightning discharge create a vortex ring whose magnetic field lines wind around one another like fibers of the Hopf map? We propose this geometry for a subset of ball lightning events. We distinguish a fluid vortex, a transient magnetically organized ring and a continuously driven magnetic ring. Each can, in principle, leave a round image. They differ in how magnetic structure, circulation and luminosity evolve together.

At 4,200 K, with conductivity 7.2 S/m and gradient scale 0.10 m, magnetic diffusion takes about 90.5 ns. Even at an assumed 100 mT the ideal Alfvén crossing time is 325 µs. The disparity challenges formation by free relaxation in this state as well as magnetic persistence for seconds. An earlier driven stage remains possible but unmodeled. We propose synchronized measurements and an explicit test of field-line linkage. No atmospheric Hopfion has been identified here.

## Metadata

- **Author** — Kris Lai · Aomi Labs · [ORCID 0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826)
- **Version** — v0.9.3 · 2026-12-22 · research hypothesis · not peer reviewed · first draft 2025-10-30 · CC BY 4.0
- **Archive** — Zenodo v0.9.3 [10.5281/zenodo.25522537](https://doi.org/10.5281/zenodo.25522537) (all versions: [10.5281/zenodo.17510336](https://doi.org/10.5281/zenodo.17510336)). The earlier text is [Zenodo v0.7](https://doi.org/10.5281/zenodo.17510337).
- **Disclosure** — AI-assisted drafting and review. The [project notes](../../README.md) list the tools and the [verification report](VERIFICATION-REPORT.md) defines the checks.

## Chapter 1 — The ring behind a round image

A diver can blow a bubble ring that rises while retaining its outline. The circulation suggests a way for a luminous volume to move coherently. A submerged bubble has an interface with surface tension. Hot gas surrounded by cooler air lacks that interface. A plain vortex ring can also have unlinked vortex lines. The analogy motivates a geometry and leaves the magnetic question open.

The **Hopfion hypothesis** is that a discharge can organize a compact toroidal magnetic core with linked flux during the formation of some events. A surrounding luminous volume may hide it. In the transient version, gas motion or chemistry retains a trace of this early organization after the field diffuses. The sustained version requires a continuing source. The term “ball lightning” remains useful for the observation irrespective of mechanism.

Three observations would carry different weight. A ring in an image constrains emissivity. A measured circulation identifies a flow. A reconstruction of linked magnetic flux tests the proposed topology. Appendix A quantifies why the first observation alone can be ambiguous.

## Chapter 2 — What would count as a Hopfion?

### 2.1 The ideal reference

For a normalized complex pair (u, v) with |u|² + |v|² = 1, the Hopf map from S³ to S² can be written [16, 17, 19] as

```
n = (2 Re(u v*), 2 Im(u v*), |u|² − |v|²).
```

Common phase rotations of (u, v) trace a circle at fixed n. The absolute linking number of distinct fibers is 1. The strict claim needs a continuous map with specified boundary behavior, its invariant and a demonstrated relation between its fibers and the field. A null of B makes the construction n = B/|B| singular, and field lines need not be the preimages of this direction map. We use the ideal fibration as a reference for a weaker, testable claim of a linked magnetic core.

The 1997 Faddeev–Niemi field theory [18] contains a stabilizing higher-derivative term [39] with no counterpart in the resistive fluid equations below. Later papers proposed knotted solitons in two-component plasma models and mentioned ball lightning as a possible example [60, 61]. They derive no atmospheric lifetime. The solutions in [61] carry an electric field, and its authors consider magnetohydrodynamics alone insufficient to describe them. We supply no nonlinear, shape-preserving soliton solution. Electromagnetic knots in vacuum [8, 9, 20] and field structures in materials [28–35] demonstrate possibilities under different equations and boundaries. In vacuum Bateman fields of Hopf type, closed field lines eventually leave every compact region [74]. Monochromatic knots can stay in place, but their total energy in free space diverges [71].

### 2.2 Helicity, linkage and boundaries

With B = ∇ × A and B tangent to a closed boundary, magnetic helicity is gauge invariant. For thin, closed flux tubes with fluxes Φᵢ [21, 22, 25],

```
H_m = ∫ A · B dV
    = Σᵢ (Twᵢ + Wrᵢ) Φᵢ² + 2 Σᵢ<ⱼ Lkᵢⱼ Φᵢ Φⱼ.
```

Tw, Wr and Lk denote twist, writhe and pairwise linking. Twist alone can give nonzero H_m. Opposite contributions can cancel. Scaling the physical field by a constant c scales H_m by c² without changing the curves. H_m has units Wb². Dividing by (4π)² cannot generally yield an integer Hopf charge.

For an open atmospheric volume, specify a solenoidal reference field B_p = ∇ × A_p with matching normal flux at every boundary point, for example a potential field in a simply connected box. Use relative helicity [25, 57],

```
H_R = ∫ (A + A_p) · (B − B_p) dV.
```

Report the reference, volume, boundary fluxes and reconstruction uncertainty. For a closed system without helicity flux, resistivity gives dH_m/dt = −2 ∫ J · B / σ dV. Open systems also exchange helicity across the boundary. Local A · B depends on the gauge. Neither a thresholded patch of this density nor a spectral helicity fraction measures H_R.

### 2.3 Confinement

For an isolated finite-energy static configuration the magnetic virial constraint [40] requires external support. In the special case of a tangential field and negligible external field, local normal stress balance gives p_in + B²/(2μ₀) ≈ p_atm. At 50 mT magnetic pressure is about 1% of atmospheric pressure. Gas pressure can balance stress without preventing mixing, expansion or loss of magnetic flux. A helicity-dependent lower bound on energy also depends on the domain [36].

Atmospheric confinement has a long history in this problem. Shafranov [65] derived equilibrium conditions for a thin ring with helical current held by external gas pressure and mentioned ball lightning as a motivation. Tsui [13, 63] balanced a spherical force-free plasmoid against the atmosphere. Wu and Chen [69] instead found that a force-free configuration cannot exist in their equilibrium state. Kaiser and Lortz [70] considered equilibria whose magnetic field vanishes outside the plasma. Rañada et al. [12] assumed slow expansion, so a static equilibrium result does not directly settle their model. Any comparison must state the boundary and whether the configuration is static.

## Chapter 3 — Three competing explanations

| Model | Mechanism | Expected sequence | Discriminating evidence |
|---|---|---|---|
| A · Fluid ring | Buoyancy or shear rolls up the gas | Flow can emerge after the discharge field subsides | A matched fluid control reproduces the flow and emission |
| B · Transient Hopfion candidate | Early linked flux helps organize the gas | Linkage precedes or overlaps circulation, then fades before the glow | Early linkage and a reproducible response to changing the magnetic drive |
| C · Driven Hopfion candidate | A source replenishes current and flux | Linked structure persists with the glow | A co-moving field, demonstrated linkage and sufficient input power |

Model B is the primary research question. The alternative that an unlinked discharge simply leaves a hot vortex is a necessary control. The three models cover candidate ring mechanisms only. Chemical emission may contribute in any of them. Magnetic structures that last for seconds without an external driver have been proposed before [12, 13]. We do not list them as a fourth model because none of the conductivities tabulated in §8A.1 supports such persistence at 0.10 m.

## Chapter 4 — Dynamical assumptions

We use single-fluid resistive magnetohydrodynamics (MHD) for scale estimates [37]. For uniform scalar conductivity σ, with viscous stress tensor Π and gravity g,

```
∇ · B = 0,                 μ₀ J = ∇ × B
∂ρ/∂t + ∇ · (ρv) = 0
ρ (∂v/∂t + v · ∇v) = −∇p + J × B + ∇ · Π + ρg
∂B/∂t = ∇ × (v × B) + η_m ∇²B
η_m = 1/(μ₀σ),             v_A = B / √(μ₀ρ)
Rm = v L/η_m,              S = v_A L/η_m
```

Rm compares advection with magnetic diffusion. The Lundquist number S compares magnetic diffusion time with ideal Alfvén transit time [59]. Large values favor a frozen-field description at the chosen scale. They do not guarantee stability. A static field can have Rm = 0 even when its decay is slow. Use the actual timescales and boundary conditions.

The numerical reference assumes collisions couple the charged and neutral gas, so ρ is the total mass density. For spatially varying conductivity replace the diffusion term by −∇ × (η_m ∇ × B). A time-dependent calculation needs an equation of state, energy and species evolution, radiation, boundary forcing and checks of collision rates, Hall drift and ion–neutral slip. We do not solve that initial-boundary-value problem.

## Chapter 5 — A linkage test with controls

For disjoint oriented closed curves, the Gauss integral evaluates their signed linking number [22, 25]. As a calibration, take two unit circles with parameters t and s.

```
r₁ = (cos t, sin t, 0),    r₂ = (d + cos s, 0, sin s)
Δ = r₁ − r₂
Lk = (1/4π) ∫∫ Δ · (dr₁ × dr₂) / |Δ|³
```

At d = 1 the numerical result is −1 in this orientation. Reversing one curve gives +1. At d = 3 it is zero to numerical precision. These synthetic controls test the integral. A single linked pair does not establish a Hopf fibration.

A field test should trace a family of lines from distributed seeds in a reconstructed divergence-free field. Define closure and resolution tolerances before analysis. Report open or ambiguous lines separately, check sensitivity to seed selection, field uncertainty and boundary choices, and compare with twisted but mutually unlinked controls. Do not close missing arcs by hand. If stable linkage cannot be resolved, classify the topology as indeterminate.

## Chapter 6 — A proposed formation sequence

A lightning return stroke [41] supplies currents and strong gradients. We hypothesize that a nonplanar channel or interacting branches inject linked flux into a compact volume. Reconnection could detach it. Photographs of ultrahigh-voltage discharges show closed current loops, which their authors proposed as possible precursors of ball lightning [75]. A closed loop does not by itself establish linked flux. Vlasov [77] described a related route in which a spark discharge forms a vortex ring that traps the discharge's magnetic field. That field is purely toroidal, so its lines are not linked with one another. If helicity changes slowly compared with energy relaxation, a Taylor-like state with ∇ × B = αB may be approached [23, 24, 38]. Each step requires evidence. This sequence has yet to be observed in a natural event. A route without an identified discharge requires its own source and rate estimate.

### 6A Helicity supply

An ideal straight channel with only circular field lines supplies no mutual linkage between those circles. Take a target radius of 0.125 m and field of 50 mT. A cross-section scale Φ = Bπr² gives 2.45 × 10⁻³ Wb. For a winding of order 1, Φ² ≈ 6.0 × 10⁻⁶ Wb² is an illustrative scale. Actual toroidal and poloidal fluxes and their signs matter.

For an aligned geomagnetic field of 50 µT, a channel radius of 0.15 m, current 30 kA, length 0.30 m and outer-to-inner radius ratio 10, estimate

```
Φ_ax = B_geo π r²,     Φ_az = (μ₀ I / 2π) ℓ ln(10)
2 Φ_ax Φ_az ≈ 2.93 × 10⁻⁸ Wb².
```

The ratio of this proxy to the example scale is about 1/206. It assumes favorable alignment and capture. It does not compute the actual flux of H_R through an open boundary. A writhing channel, linked branches and selective capture remain unquantified.

### 6B Can the field organize the ring in time?

Use air at 1 atm, T = 4,200 K, total density 0.08415 kg/m³ from the ideal gas law with molar mass 0.029 kg/mol, conductivity σ ≈ 7.2 S/m and L = 0.10 m. These are scenario inputs. The density ignores composition changes. The assumed rms field sets the magnetic-energy scale and also serves as the characteristic field for the speed estimate.

```
τ_η = μ₀ σ L² ≈ 90.5 ns
τ_A = L / v_A,       S = τ_η / τ_A
```

| B (mT) | v_A (m/s) | τ_A (µs) | S |
|---|---|---|---|
| 10 | 30.8 | 3,252 | 2.78 × 10⁻⁵ |
| 50 | 154 | 650 | 1.39 × 10⁻⁴ |
| 100 | 308 | 325 | 2.78 × 10⁻⁴ |

![Diffusion, ideal transit and visibility times](../../assets/timescales.png)

**Figure 1.** Duration on a logarithmic scale. Teal marks magnetic diffusion, orange ideal Alfvén transit, and navy a 5 s optical comparison. These are distinct timescales. The 20,000 K point changes the prescribed conductivity only in the diffusion estimate.

Even at 100 mT the ideal crossing time is about 3,600 diffusion times. At fixed density and scale, reaching S = 1 would require σ ≈ 2.59 × 10⁴ S/m. This is a sensitivity calculation. An undamped wave is unlikely at such low reference S. Free Alfvénic relaxation across the core is disfavored in that state. The estimate places no universal lower bound on the time required for externally imposed currents to create a field.

For an earlier hot stage, test a proposed interval with measured or simulated B(t), ρ(t), σ(t) and L(t). Compare ∫dt/τ_A with ∫dt/τ_η over that same interval. Many ideal transits with little integrated diffusion favor a relaxation window. In a varying geometry these integrals are diagnostics only. Demonstrating linkage still requires the injection budget, actual field evolution and a control without magnetic organization.

## Chapter 7 — Environmental variables

Record channel geometry, current history, pressure, humidity, ambient electric and magnetic fields, wind, aerosols and contact with soil. Each affects a different part of the inference. Soil lines constrain composition [1, 46]. Wind changes apparent drift. External fields can couple to the source or to the instruments. We assign no empirical weights or universal breakdown threshold to these variables. Separate cloud-to-ground, indoor and aircraft reports before testing any trigger [4, 15, 41].

## Chapter 8 — Magnetic, thermal and visible lifetimes

In a fixed volume, let E_B denote magnetic energy and E_g the sum of gas kinetic, internal, chemical and gravitational energies with a consistent reference state. Let P_EM be net inward Poynting flux, W work by the magnetic force on the gas and P_out net outward material, mechanical, conductive and radiative power. Radiation here is accounted separately from the low-frequency field. In resistive MHD [37, 58],

```
P_J = ∫ J²/σ dV,          W = ∫ v · (J × B) dV
dE_B/dt = P_EM − W − P_J
dE_g/dt = W + P_J − P_out
d(E_B + E_g)/dt = P_EM − P_out
```

Joule heating converts magnetic energy into heat. Counting it again as energy leaving the combined system would double count it. E/P estimates a lifetime only for an identified reservoir and a representative positive net loss rate. For a tracked moving volume the boundary terms change. Define optical lifetime separately as the time above a stated, background-subtracted brightness threshold in a specified band with a stated cadence.

### 8A.1 Diffusion and conductivity

| T (K) | σ (S/m) | τ_η (s) · L = 0.10 m | 5 s / τ_η |
|---|---|---|---|
| 3,000 | 0.41 | 5.15 × 10⁻⁹ | 9.70 × 10⁸ |
| 4,200 | 7.2 | 9.05 × 10⁻⁸ | 5.53 × 10⁷ |
| 6,000 | 390 | 4.90 × 10⁻⁶ | 1.02 × 10⁶ |
| 10,000 | 3,000 | 3.77 × 10⁻⁵ | 1.33 × 10⁵ |
| 20,000 | 10,000 | 1.26 × 10⁻⁴ | 3.98 × 10⁴ |

The first 3 conductivities are rounded sensitivity inputs from the approximate independent-species Saha calculation in [self_consistency.py](../../analysis/self_consistency.py). It assumes 3% NO, 1 ppm Na and a 10⁻¹⁹ m² electron–neutral cross-section. It omits a common electron balance, detailed chemistry and nonequilibrium kinetics. The last 2 inputs are order-of-magnitude scenarios motivated by equilibrium transport data [42]. Digits are retained for reproducibility. A fully ionized Spitzer scaling [43] cannot be extrapolated directly to weakly ionized air.

For 5 s the crude diffusion scale requires σ ≈ 3.98 × 10⁸ S/m. Field amplitude and magnetic energy have different decay times. For a single freely decaying mode with wavenumber k, field amplitude decays as exp(−η_m k²t) and energy twice as fast in the exponent. For a sphere of radius 0.125 m, taking k times radius equal to π or 4.493 as illustrative mode choices yields 5 s energy requirements of about 5 × 10⁹ or 10¹⁰ S/m. Those boundary conditions are illustrative. At v = 300 m/s, Rm ≈ 2.71 × 10⁻⁴ for the reference state and 0.377 at the largest tabulated conductivity. Both depend on the velocity selected.

Earlier work recognized the loss problem. Shafranov [65] estimated that the current in a pressure-confined ring of minor radius about 1 cm would die away in about 10 µs without an external source to sustain it. Finkelstein and Rubinstein [64] argued that a self-field able to insulate the plasma from air would lose its energy to ohmic heat in the air boundary much faster than reported lifetimes. They inferred an external energy supply if the reported energies and times are accepted. Rañada et al. [12] took σ of order 10⁴ S/m in streamers at 15,500–18,000 K. They obtained a magnetic diffusivity of about 80 m²/s and stated that diffusion alone would destroy the streamers too quickly. The same conductivity in the last row of our table gives 1.26 × 10⁻⁴ s over 0.10 m.

To reconcile this estimate with seconds, Rañada et al. argued that cold air between the streamers must be heated before current can spread, which delays helicity loss by several orders of magnitude. Insulating air can impede spreading, but it does not remove resistance inside a streamer. The proposed delay needs a resistive current-loop calculation. Their lifetimes of about 2.5, 10 and 22 s, for effective fields of 1, 2 and 3 T, are the times for radiated power to fall from 100 to 90 W during expansion at nearly conserved helicity. They are not resistive decay times. The later review [62] also relies on low resistivity and nearly conserved helicity.

Garrett [76] had raised two objections to the earlier filament model [11]. He estimated that a filament of radius 50 µm carrying about 10⁵ A would pinch or kink in about 10⁻¹¹ s. He also argued that the proof of helicity conservation does not carry over to thin filaments, because most of the helicity then lies in nonconducting air. The force-free version [12] answers the pinch by requiring a vanishing Lorentz force. That condition alone does not settle the second objection.

Tsui [13] proposed that a helicity-constrained field decays through successive force-free states whose time constants could add up to many seconds. The abstract gives no temperature or conductivity to compare with our reference state. Remaining force-free does not by itself prolong decay. With uniform σ and fixed k, a linear force-free field follows the exponential above. A longer lifetime requires a stated change in scale, conductivity or drive.

### 8A.2 Energy and buoyancy

For a sphere 25 cm across, V ≈ 8.18 × 10⁻³ m³. At the reference density it contains about 0.69 g of gas. We distinguish stored energy from available heat and from the energy inferred from damage.

| Quantity | Estimate | Assumption |
|---|---|---|
| Magnetic energy | 0.33 / 8.14 / 32.55 J | B = 10 / 50 / 100 mT rms over V |
| Bulk kinetic scale | 0.31–31 J | 30–300 m/s for the full mass |
| Excess sensible enthalpy | ~3.36 kJ | c_p = 1,250 J/(kg K), 293 K ambient |
| Oxygen dissociation | ≤2.47 kJ | All available O₂ dissociated, fixed initial mass |

The enthalpy estimate and dissociation ceiling are separate sensitivity estimates. A consistent total requires evolving composition and heat capacities without counting chemical energy twice. If survey-based kJ estimates [45] apply, the example field stores too little energy to be the main reservoir. At fixed pressure the gas density is about 7% of ambient. A spherical drag estimate gives rise speeds of 1.7–2.5 m/s for drag coefficients 1–0.5. Mixing, wind and particle loading matter for comparison with reports of horizontal travel [4].

### 8A.3 Flow and external drive

If magnetic tension bends a flow on a comparable curvature scale, comparing ρv² with B²/μ₀ suggests v ≲ v_A. This is a conditional stress comparison. At low S it cannot by itself show magnetic control. A fluid vortex can instead be pressure-driven. Laboratory spheromaks [38] have different boundaries, transport and driving. Their lifetimes cannot simply be rescaled by temperature.

For model C, maintaining 10 mT against the two illustrative mode losses alone requires roughly 5 × 10⁷–9 × 10⁷ W at 4,200 K or 3 × 10⁴–7 × 10⁴ W at 20,000 K. This is the rate of replacement of magnetic energy at the prescribed conductivity. The resulting heating must enter the gas budget. An actual driver, coupling efficiency and means of removing the heat remain missing.

## Chapter 9 — What observations constrain

Zhao et al. [56] used particle image velocimetry and laser-sheet visualization in the Gatchina discharge. A laboratory plasmoid initially appeared spherical and developed a toroidal vortex. This makes the onset of circulation an observable and provides a control for model A. The measurement traces flow. The magnetic linkage of a natural event remains an independent question.

Splitting need not imply reconnection. For two separated flux systems, even granting approximate helicity conservation with negligible boundary and resistive terms, a closed thin-tube budget allows

```
H_parent ≈ H₁ + H₂ + 2 Lk₁₂ Φ₁ Φ₂.
```

With zero mutual term, +2 and −1 sum to +1 in common units. Conservation alone therefore permits opposite signs. This accounting example establishes no particular dynamical pathway. Apparent spin in a movie does not measure the sign of magnetic helicity.

A transparent obstacle may transmit light and fields without transporting the current-carrying gas. Reappearance, motion near conductors and abrupt energetic termination require separate mechanisms. The example fields in §8A.2 cannot power a kJ explosion by discharging their stored magnetic energy alone.

## Chapter 10 — A discriminating observation protocol

### 10.1 Specify the signal before examining the event

Use a common clock for calibrated unsaturated imaging, flow diagnostics where available, multiple vector magnetic stations and a record of the discharge current or its independent proxy. Reconstruct distance, orientation and their uncertainty. Estimate the background from off-source stations and comparable discharges without a luminous body. Record clipping, dead time, instrument response, sample cadence and timing error. Distinguish a fast transient (roughly 1 ms or shorter) from a co-moving signal lasting seconds. A slow instrument can miss the entire transient.

For an assumed axial dipole at distance d from the center, take B_axis(d) = f_d B_ref (r/d)³. Here r = 0.125 m and B_ref = 50 mT. The effective polar surface dipole fraction f_d is an independent input. A largely toroidal interior could have very little external dipole.

| f_d | 1 m (µT) | 10 m (nT) |
|---|---|---|
| 1 | 97.66 | 97.66 |
| 0.01 | 0.98 | 0.98 |
| 0 | 0 | 0 |

These values describe the dipole term only. As an example, a calibrated axial upper limit of 5 µT at 1 m, valid for a specified duration and waveform, implies f_d < 0.0512 for a signal strictly below the limit under this geometry. It would leave the 0.01 case viable. Estimate actual limits by injecting trial waveforms into recorded backgrounds and reporting recovery versus amplitude, timing and orientation. No such limit has been measured here.

### 10.2 Independent optical tests

For a line at 600 nm, speeds of 30–300 m/s give line-of-sight shifts of approximately 0.00006–0.0006 nm at maximum projection. For a Landé factor of 1, the shift of a Zeeman component is about 0.00017–0.0017 nm at 10–100 mT. Compare opposite limbs and estimate Stokes V after modeling broadening, line blending, instrument response and cancellation across the image. These are signal scales. Detectability requires a noise model and a calibrated line profile.

### 10.3 Decision rules

| Observation | Interpretation | Residual ambiguity |
|---|---|---|
| Late circulation matches a fluid control | A is sufficient for those observables | An unresolved precursor remains possible |
| Linked flux precedes flow and decays before light | Supports the chronology of B | Test causation with matched thermal input and varied magnetic drive |
| Persistent field follows the luminous body | Test C against a sustained external current | Reconstruct linkage and close the power budget |
| No recoverable field | Reject only specified signals above calibrated limits | Weak, shielded, fast or geometrically suppressed fields remain possible |

For a specified event class, predefine minimum linked flux, duration and permitted geometry. Reject a parameterized B or C if validated reconstructions exclude its required linkage during its whole allowed window. Report an inconclusive test if coverage is insufficient. External magnetometry alone generally cannot uniquely recover an internal magnetic topology. An equilibrium whose field vanishes outside the plasma [70] leaves no external magnetic signal, corresponding to f_d = 0 in §10.1. Laboratory controls are needed to test the reconstruction.

## Chapter 11 — Conclusion

The Hopfion hypothesis makes its strongest distinctive claim about the organization of magnetic flux during formation. The reference air plasma loses magnetic structure too quickly for free global relaxation or seconds of passive magnetic support. This loss constraint builds on earlier resistive arguments [12, 64, 65]. A short driven episode followed by a longer luminous flow remains an open possibility. The decisive comparison is the order and duration of linkage, circulation and light under controlled changes in magnetic drive. Until those data exist, a fluid ring remains a viable alternative.

## Prior work and experimental comparisons

**Magnetic knots and the Hopf map.** Electromagnetic knots [8, 9] led to ball lightning models with linked magnetic lines [10, 11], linked hot streamers [11] and a force-free knot [12]. Refs. [11, 12] use the word knot. A 2006 review by Donoso, Trueba and Rañada states that its illustrated magnetic knot was built from the Hopf map, with linking number 1 for any two lines [62]. Valverde et al. later wrote that ball lightning had been hypothesized to be hopfions [73]. Faddeev, Niemi and coworkers proposed knotted plasma solitons [60, 61]. Kamchatnov constructed a topological MHD solution [26], and Smiet et al. simulated self-organization in resistive MHD [27].

**Force-free fields and equilibria.** Finkelstein and Rubinstein tested a self-confined plasmoid against energy and lifetime constraints [64]. Tsui modeled ball lightning with a spherical force-free field [13, 63]. Wu and Chen [69] and Kaiser and Lortz [70] studied plasma balls confined by the atmosphere. Helicity or force-free structure alone does not show that separate flux tubes are linked.

**Rings and vortex rings.** Shafranov analyzed a current-carrying MHD ring and used fluid vortices as a mathematical analogy [65]. Wooding proposed a plasma vortex ring [66]. Vlasov calculated a vortex ring that traps the field of a spark discharge, with the current carried by relativistic electrons [77]. Johnson placed most of the energy in a toroidal magnetic field [48]. Seward compared ball lightning with spinning plasma toroids and attributed a spherical appearance to spin [50, 67]. Funaro proposed rotating electromagnetic waves in toroidal regions, including forms that look spherical while retaining ring topology [68]. Keul reported toroidal observations [47].

**Laboratory discharges and electromagnetic knots.** Alexeff and Rader photographed closed current loops in high-voltage discharges [75]. Koloc reported artificial luminous plasmoids lasting a few to many tens of milliseconds [49]. Zhao et al. observed a luminous sphere develop into a vortex ring [56]. Cameron suggested using antennas to ionize air in unusual geometries and revisit the knot hypothesis [71]. A later antenna design to generate such fields remains a numerical proposal [72].

Ring formation, magnetic linkage and sustained light are separate claims. Evidence for one does not establish the others. The table compares the closest models on these points.

| Prior model | Geometry and linkage | Lifetime treatment | Closest model here | What this work adds |
|---|---|---|---|---|
| Rañada et al. [11, 12] | Linked streamers in a ball | Seconds during expansion with nearly conserved helicity | Persistent knot without a driver | Formation and loss compared at one reference state |
| Donoso et al. [62] | Knot built from the Hopf map | Qualitative, from low resistivity and helicity | Persistent knot without a driver | Separate tests of ideal fibration and a linked plasma core |
| Faddeev, Niemi and coworkers [60, 61] | Knotted and linked flux tubes | No atmospheric lifetime | No direct match | Resistive scales for air |
| Tsui [13, 63] | Spherical force-free field | Successive decay steps adding up to many seconds [13] | Persistent field without a driver | Conductivity required by stated decay modes |
| Finkelstein and Rubinstein [64] | Plasmoid, then a glow discharge | Ohmic loss faster than reported lifetimes | Energy supply of C | Linkage test and a transient alternative |
| Shafranov [65] | Thin ring with helical current | Current decay of about 10 µs at 1 cm | Undriven magnetic ring, linkage not claimed | Formation time and projection |
| Wooding [66] | Plasma vortex ring | Not assessed here | A | Magnetic and flow histories tested separately |
| Vlasov [77] | Vortex ring with a trapped toroidal field, lines not linked | About 2 s for the current layer and 4 s for the ring in one calculated example | Undriven magnetic ring, linkage not claimed | Resistive loss in weakly ionized air |
| Johnson [48] | Toroidal magnetic field | Lost charges replaced by a field–current interaction | Undriven magnetic ring, linkage not claimed | Independent tests of linkage and power |
| Koloc [49] | Spheromak-like plasmoids | Reported a few to many tens of milliseconds | Undriven magnetic plasmoid, no direct match | Separate magnetic and optical histories |
| Seward [50, 67] | Spinning hollow toroid | More than 200 ms reported at reduced pressure | Undriven magnetic ring, linkage not claimed | Axis ratios for a ring of fixed shape |
| Funaro [68] | Toroidal or Hill-type vortex | Qualitative, from rotating waves | No direct match | Circulation, linkage and light tested separately |
| Zhao et al. [56] | Luminous sphere that becomes a vortex ring | Hundreds of milliseconds after current ends | A | A magnetic test alongside the flow measurement |
| Cameron et al. [71, 72] | Free-space knots [71], antenna-array knots [72] | Monochromatic fields, maintained by a source in [72] | Analogue of C's external source only | Loss times in a resistive plasma |

Several of these comparisons rest on abstracts. The [verification report](VERIFICATION-REPORT.md) lists which sources were read in full text.

**Contribution of this work.** Magnetic knots, force-free plasmoids, plasma rings, vortex rings that trap discharge fields and the rapid resistive loss of their fields all predate this proposal. We compare formation and loss times at one reference state, quantify the projection of an optically thin ring, and propose an observation protocol that separates three models by the order of linkage, circulation and light.

| Other model or analogue | Mechanism or observation | Comparison needed |
|---|---|---|
| Silicon networks and discharges [14, 44] | Oxidation can sustain light | Compare spectra and particle composition with [1] |
| Charge deposition near a window [15] | External electrical supply | Measure source geometry and available current |
| Water and microwave discharges [51, 52, 56] | Laboratory light and flow | Record magnetic and optical histories separately |
| Perceptual accounts [53, 54] | Proposed stimulation by lightning pulses | Compare eyewitness reports with independent instruments |

Interplanetary magnetic clouds [55] offer a further comparison of magnetic geometry under very different plasma conditions. None of these analogues independently identifies the source of a natural event.

## Observational data — surveys and individual events

The survey values [1–7, 45] summarize heterogeneous reports. The last column identifies individual measurements.

| Property | Typical Value | Range | Key Sources |
|----------|--------------|-------|-------------|
| **Diameter** | ~20–35 cm | Few cm to >1 m | Smirnov (1992) [45]: mean 23 ± 5 cm; Rayle (1966) [4]: median ≈36 cm |
| **Lifetime** | ~3–10 s | ≲1 s to >1 min | Rayle [4]: median ≈6 s, 5–12% over 30 s; Smirnov [45]: ~8 s |
| **Shape** | Roughly spherical | Spherical, ovoid, irregular; ring/torus shapes occasionally reported | Rayle [4]: 87% round; Smirnov [45]: 91 ± 1% spherical; torus case: Keul (1999) [47] |
| **Color** | White, red, orange, yellow (~20% each) | Blue, violet, green together ~11% | Smirnov [45] |
| **Motion** | Often horizontal (54% in Rayle), a few m/s | Stationary to >27 m/s (17% of Rayle's cases) | Rayle [4]; 8.6 m/s measured in [1] |
| **Energy** | Most probable ~6–7 kJ; log-normal mean ~60 kJ | Very wide; some accounts imply ~10⁶ J | Smirnov [45]; Rayle [4] |
| **Temperature** (single event) | ~4,300 K (Si I), ~4,600 K (Fe I), ~8,750 K (O I), ~2,700 K (continuum) | — | An et al. (2022) [46], for the event of [1] |
| **Luminous intensity** (same event) | ~5.9 × 10⁴ cd for most of the lifetime; 1.24 × 10⁵ cd maximum, initial stage; optical power ~4 kW | — | Wang et al. (2018) [2] |
| **Thunderstorm association** | ~94% of Rayle's respondents; 80 ± 10% in Smirnov's compilation | Some indoor/aircraft reports | Rayle [4]; Smirnov [45] |
| **Termination** | Silent fade or explosion (~50% explode) | — | Smirnov [45] |
| **Impression of rotation** | 56% of Rayle's witnesses | ~10% volunteered in McNally's survey | Rayle [4] |

The temperature and intensity rows refer to the same Qinghai event [1, 2, 46]. Its reported lifetime was 1.64 s, and the apparent diameter at 0.9 km was about 5 m. That image size cannot be read as a physical diameter. The 4,200 K reference value is a scenario input. Witness reports have different selection effects and no calibrated mapping here to an image axis-ratio threshold.

## Experimental and Numerical Hopfion Milestones (2015–2023)

| Year | Authors | Achievement | System | Journal | DOI |
|------|---------|------------|--------|---------|-----|
| 2015 | Smiet et al. | Self-organizing knotted magnetic structures in MHD simulation (numerical, not experimental) | Plasma (simulation) | *Phys. Rev. Lett.* 115, 095001 | [10.1103/PhysRevLett.115.095001](https://doi.org/10.1103/PhysRevLett.115.095001) |
| 2016 | Hall et al. | First quantum knot soliton in a spinor Bose-Einstein condensate (transient) | BEC | *Nature Phys.* 12, 478 | [10.1038/nphys3624](https://doi.org/10.1038/nphys3624) |
| 2017 | Ackerman & Smalyukh | Static three-dimensional topological solitons in fluid chiral ferromagnets | Liquid crystal | *Nature Mater.* 16, 426 | [10.1038/nmat4826](https://doi.org/10.1038/nmat4826) |
| 2018 | Lee et al. | BEC quantum simulation whose synthetic field and current reproduce the knotted configuration of the Ranada-Trueba model (not evidence about real ball lightning) | BEC (synthetic EM fields) | *Sci. Adv.* 4, eaao3820 | [10.1126/sciadv.aao3820](https://doi.org/10.1126/sciadv.aao3820) |
| 2019 | Tai & Smalyukh | Three-dimensional crystals of adaptive knots (heliknotons) | Liquid crystal | *Science* 365, 1449 | [10.1126/science.aay1638](https://doi.org/10.1126/science.aay1638) |
| 2021 | Kent et al. | First magnetic hopfion in Ir/Co/Pt multilayers | Magnetic multilayer | *Nature Commun.* 12, 1562 | [10.1038/s41467-021-21846-5](https://doi.org/10.1038/s41467-021-21846-5) |
| 2021 | Sugic et al. | Optical skyrmionic hopfion (measured Skyrme number 0.945; ideal value 1) | Structured light | *Nature Commun.* 12, 6785 | [10.1038/s41467-021-26171-5](https://doi.org/10.1038/s41467-021-26171-5) |
| 2023 | Zheng et al. | First hopfion rings observed in a crystal (B20-type FeGe), coupled to skyrmion strings | Chiral magnet | *Nature* 623, 718 | [10.1038/s41586-023-06658-5](https://doi.org/10.1038/s41586-023-06658-5) |

These systems differ in order parameters, stabilizing interactions and boundary conditions. Their success motivates controlled comparisons in air.

## Appendix A — Projection of an emitting ring

Earlier authors attributed a round appearance of plasma rings to spin [50, 67], to a Hill-type vortex shape [68] or to contraction into compact loops, a statement by Alexeff and Rader quoted in [12]. Here we quantify a different case, a ring of fixed shape viewed with finite blur.

Use the uniform, optically thin emitting region (√(x² + y²) − R)² + z² ≤ a². For R > a it has a hole, at R = a it pinches, and for R < a it is filled through the axis. The last case describes an emitting envelope and cannot establish the topology of a magnetic core.

For inclination i to the line of sight, c = cos i is uniform on [0,1] under isotropic orientation. The sharp silhouette has width ratio q = (Rc + a)/(R + a). At threshold q ≥ 0.85 the geometric fraction is min(1, 0.15(1 + a/R)) for positive R. In an emission image, define q instead from the full widths of the half-peak contour along its two symmetry axes.

| R/a | Sharp silhouette | Blurred emission | Face-on center / peak |
|---|---|---|---|
| 0.5 | 45.0% | 52.3% | 1.000 |
| 1 | 30.0% | 27.1% | 1.000 |
| 2 | 22.5% | 20.2% | 0.951 |

![Synthetic projections in three orientations](../../assets/projection.png)

**Figure 2.** Synthetic line-of-sight emission with a Gaussian point spread of standard deviation 0.4(R + a). Each panel is normalized to its own peak. White contours mark half peak. At R/a = 0.5 the edge-on q ≈ 0.814 passes 0.80 but fails 0.85. At R/a = 2 a geometric hole can be almost invisible.

[optics.py](../../analysis/optics.py) integrates over cylindrical radius and height with m Gauss–Legendre nodes each and 4m azimuth samples. It deposits onto a padded detector with p pixels per outer radius and interpolates the half widths. At (m,p) = (26,48) and (48,96), fractions differ by less than 0.1 percentage point. The code checks monotonicity at 11 orientations before 14 bisections in c. This checks resolution for these cases only. The older [voxel calculation](../../analysis/torus_projection.py) uses integer widths and only 3 inclinations.

A physical emitting envelope, detector saturation, optical blur and viewing selection require separate forward models. A round image constrains the combination. To test a visible torus, fix those parameters and compare predicted multi-view profiles against both filled spheres and rings before interpreting a central depression.

## References

### Ball Lightning Observations

[1] Cen, J., Yuan, P. & Xue, S. (2014). Observation of the optical and spectral characteristics of ball lightning. *Phys. Rev. Lett.* 112, 035001. DOI: [10.1103/PhysRevLett.112.035001](https://doi.org/10.1103/PhysRevLett.112.035001)

[2] Wang, H., Yuan, P., Cen, J. & Liu, G. (2018). Study on the luminous characteristics of a natural ball lightning. *Appl. Phys. Lett.* 112, 064103. DOI: [10.1063/1.5019318](https://doi.org/10.1063/1.5019318)

[3] Shmatov, M.L. & Stephan, K.D. (2019). Advances in ball lightning research. *J. Atmos. Sol.-Terr. Phys.* 195, 105115. DOI: [10.1016/j.jastp.2019.105115](https://doi.org/10.1016/j.jastp.2019.105115)

[4] Rayle, W.D. (1966). Ball lightning characteristics. NASA Technical Note TN D-3188. NTRS: [19660006027](https://ntrs.nasa.gov/citations/19660006027)

[5] Smirnov, B.M. (1987). The properties and the nature of ball lightning. *Phys. Rep.* 152, 177-226. DOI: [10.1016/0370-1573(87)90142-6](https://doi.org/10.1016/0370-1573(87)90142-6)

[6] Smirnov, B.M. (1993). Physics of ball lightning. *Phys. Rep.* 224, 151-236. DOI: [10.1016/0370-1573(93)90121-S](https://doi.org/10.1016/0370-1573(93)90121-S)

[7] Stenhoff, M. (1999). *Ball Lightning: An Unsolved Problem in Atmospheric Physics*. Kluwer Academic/Plenum. DOI: [10.1007/b115123](https://doi.org/10.1007/b115123)

### Electromagnetic Knot / Topological Ball Lightning Models

[8] Ranada, A.F. (1989). A topological theory of the electromagnetic field. *Lett. Math. Phys.* 18, 97-106. DOI: [10.1007/BF00401864](https://doi.org/10.1007/BF00401864)

[9] Ranada, A.F. (1990). Knotted solutions of the Maxwell equations in vacuum. *J. Phys. A* 23, L815-L820. DOI: [10.1088/0305-4470/23/16/007](https://doi.org/10.1088/0305-4470/23/16/007)

[10] Ranada, A.F. & Trueba, J.L. (1996). Ball lightning an electromagnetic knot? *Nature* 383, 32. DOI: [10.1038/383032a0](https://doi.org/10.1038/383032a0)

[11] Ranada, A.F., Soler, M. & Trueba, J.L. (1998). A model of ball lightning as a magnetic knot with linked streamers. *J. Geophys. Res.* 103, 23309-23313. DOI: [10.1029/98JD01539](https://doi.org/10.1029/98JD01539)

[12] Ranada, A.F., Soler, M. & Trueba, J.L. (2000). Ball lightning as a force-free magnetic knot. *Phys. Rev. E* 62, 7181-7190. DOI: [10.1103/PhysRevE.62.7181](https://doi.org/10.1103/PhysRevE.62.7181)

[13] Tsui, K.H. (2003). Ball lightning as a magnetostatic spherical force-free field plasmoid. *Phys. Plasmas* 10, 4112-4117. DOI: [10.1063/1.1605949](https://doi.org/10.1063/1.1605949)

### Competing Theoretical Models

[14] Abrahamson, J. & Dinniss, J. (2000). Ball lightning caused by oxidation of nanoparticle networks from normal lightning strikes on soil. *Nature* 403, 519-521. DOI: [10.1038/35000525](https://doi.org/10.1038/35000525)

[15] Lowke, J.J., Smith, D., Nelson, K.E., Crompton, R.W. & Murphy, A.B. (2012). Birth of ball lightning. *J. Geophys. Res.* 117, D19107. DOI: [10.1029/2012JD017921](https://doi.org/10.1029/2012JD017921)

### Hopfion Mathematics and Field Theory

[16] Hopf, H. (1931). Uber die Abbildungen der dreidimensionalen Sphare auf die Kugelflache. *Math. Ann.* 104, 637-665. DOI: [10.1007/BF01457962](https://doi.org/10.1007/BF01457962)

[17] Whitehead, J.H.C. (1947). An expression of Hopf's invariant as an integral. *PNAS* 33, 117-123. DOI: [10.1073/pnas.33.5.117](https://doi.org/10.1073/pnas.33.5.117)

[18] Faddeev, L. & Niemi, A.J. (1997). Stable knot-like structures in classical field theory. *Nature* 387, 58-61. DOI: [10.1038/387058a0](https://doi.org/10.1038/387058a0)

[19] Arrayas, M., Bouwmeester, D. & Trueba, J.L. (2017). Knots in electromagnetism. *Phys. Rep.* 667, 1-61. DOI: [10.1016/j.physrep.2016.11.001](https://doi.org/10.1016/j.physrep.2016.11.001)

[20] Irvine, W.T.M. & Bouwmeester, D. (2008). Linked and knotted beams of light. *Nature Phys.* 4, 716-720. DOI: [10.1038/nphys1056](https://doi.org/10.1038/nphys1056)

### MHD Topology and Magnetic Helicity

[21] Woltjer, L. (1958). A theorem on force-free magnetic fields. *PNAS* 44, 489-491. DOI: [10.1073/pnas.44.6.489](https://doi.org/10.1073/pnas.44.6.489)

[22] Moffatt, H.K. (1969). The degree of knottedness of tangled vortex lines. *J. Fluid Mech.* 35, 117-129. DOI: [10.1017/S0022112069000991](https://doi.org/10.1017/S0022112069000991)

[23] Taylor, J.B. (1974). Relaxation of toroidal plasma and generation of reverse magnetic fields. *Phys. Rev. Lett.* 33, 1139-1141. DOI: [10.1103/PhysRevLett.33.1139](https://doi.org/10.1103/PhysRevLett.33.1139)

[24] Taylor, J.B. (1986). Relaxation and magnetic reconnection in plasmas. *Rev. Mod. Phys.* 58, 741-763. DOI: [10.1103/RevModPhys.58.741](https://doi.org/10.1103/RevModPhys.58.741)

[25] Berger, M.A. & Field, G.B. (1984). The topological properties of magnetic helicity. *J. Fluid Mech.* 147, 133-148. DOI: [10.1017/S0022112084002019](https://doi.org/10.1017/S0022112084002019)

[26] Kamchatnov, A.M. (1982). Topological soliton in magnetohydrodynamics. *Sov. Phys. JETP* 55, 69-73. arXiv: [physics/0409093](https://arxiv.org/abs/physics/0409093)

### Experimental and Numerical Hopfion Realizations

[27] Smiet, C.B. et al. (2015). Self-organizing knotted magnetic structures in plasma. *Phys. Rev. Lett.* 115, 095001. DOI: [10.1103/PhysRevLett.115.095001](https://doi.org/10.1103/PhysRevLett.115.095001)

[28] Hall, D.S. et al. (2016). Tying quantum knots. *Nature Phys.* 12, 478-483. DOI: [10.1038/nphys3624](https://doi.org/10.1038/nphys3624)

[29] Lee, W. et al. (2018). Synthetic electromagnetic knot in a three-dimensional skyrmion. *Sci. Adv.* 4, eaao3820. DOI: [10.1126/sciadv.aao3820](https://doi.org/10.1126/sciadv.aao3820)

[30] Kent, N. et al. (2021). Creation and observation of Hopfions in magnetic multilayer systems. *Nature Commun.* 12, 1562. DOI: [10.1038/s41467-021-21846-5](https://doi.org/10.1038/s41467-021-21846-5)

[31] Sugic, D. et al. (2021). Particle-like topologies in light. *Nature Commun.* 12, 6785. DOI: [10.1038/s41467-021-26171-5](https://doi.org/10.1038/s41467-021-26171-5)

[32] Zheng, F. et al. (2023). Hopfion rings in a cubic chiral magnet. *Nature* 623, 718-723. DOI: [10.1038/s41586-023-06658-5](https://doi.org/10.1038/s41586-023-06658-5)

### Condensed Matter Hopfions

[33] Ackerman, P.J. & Smalyukh, I.I. (2017). Static three-dimensional topological solitons in fluid chiral ferromagnets and colloids. *Nature Mater.* 16, 426-432. DOI: [10.1038/nmat4826](https://doi.org/10.1038/nmat4826)

[34] Tai, J.-S.B. & Smalyukh, I.I. (2019). Three-dimensional crystals of adaptive knots. *Science* 365, 1449-1453. DOI: [10.1126/science.aay1638](https://doi.org/10.1126/science.aay1638)

[35] Rybakov, F.N. et al. (2022). Magnetic hopfions in solids. *APL Mater.* 10, 111113. DOI: [10.1063/5.0099942](https://doi.org/10.1063/5.0099942)

### Textbooks and Reviews

[36] Arnold, V.I. & Khesin, B.A. (2021). *Topological Methods in Hydrodynamics*. 2nd ed. Springer. DOI: [10.1007/978-3-030-74278-2](https://doi.org/10.1007/978-3-030-74278-2)

[37] Biskamp, D. (1993). *Nonlinear Magnetohydrodynamics*. Cambridge UP. DOI: [10.1017/CBO9780511599965](https://doi.org/10.1017/CBO9780511599965)

[38] Bellan, P.M. (2000). *Spheromaks: A Practical Application of Magnetohydrodynamic Dynamos and Plasma Self-Organization*. Imperial College Press. DOI: [10.1142/p121](https://doi.org/10.1142/p121)

### Added in v0.8

[39] Derrick, G.H. (1964). Comments on nonlinear wave equations as models for elementary particles. *J. Math. Phys.* 5, 1252-1254. DOI: [10.1063/1.1704233](https://doi.org/10.1063/1.1704233)

[40] Freidberg, J.P. (2014). *Ideal MHD*. Cambridge University Press. DOI: [10.1017/CBO9780511795046](https://doi.org/10.1017/CBO9780511795046)

[41] Rakov, V.A. & Uman, M.A. (2003). *Lightning: Physics and Effects*. Cambridge University Press. DOI: [10.1017/CBO9781107340886](https://doi.org/10.1017/CBO9781107340886)

[42] D'Angola, A. et al. (2008). Thermodynamic and transport properties in equilibrium air plasmas in a wide pressure and temperature range. *Eur. Phys. J. D* 46, 129-150. DOI: [10.1140/epjd/e2007-00305-4](https://doi.org/10.1140/epjd/e2007-00305-4)

[43] Spitzer, L. (1962). *Physics of Fully Ionized Gases*. 2nd ed. Interscience.

[44] Paiva, G.S., Pavão, A.C., de Vasconcelos, E.A., Mendes, O. Jr. & da Silva, E.F. Jr. (2007). Production of ball-lightning-like luminous balls by electrical discharges in silicon. *Phys. Rev. Lett.* 98, 048501. DOI: [10.1103/PhysRevLett.98.048501](https://doi.org/10.1103/PhysRevLett.98.048501)

[45] Smirnov, B.M. (1992). Observational properties of ball lightning. *Sov. Phys. Usp.* 35, 650-670. DOI: [10.1070/PU1992v035n08ABEH002254](https://doi.org/10.1070/PU1992v035n08ABEH002254)

[46] An, T., Yuan, P., Cen, J., Xue, S., Wan, R., Deng, H., Liu, G. & Wang, X. (2022). Temperature of apparent natural ball lightning obtained by examination of the spectra. *Phys. Plasmas* 29, 113503. DOI: [10.1063/5.0098329](https://doi.org/10.1063/5.0098329)

[47] Keul, A.G. (1999). Two exceptional ball lightning cases. *J. Meteorol. (UK)* 24, 178-179.

[48] Johnson, P.O. (1965). Ball lightning and self-containing electromagnetic fields. *Am. J. Phys.* 33, 119-123. DOI: [10.1119/1.1971261](https://doi.org/10.1119/1.1971261)

[49] Koloc, P.M. (1999). Some results of artificially produced ball lightning formation in atmospheric air. *IEEE ICOPS'99 Abstracts*, p. 191. DOI: [10.1109/PLASMA.1999.829470](https://doi.org/10.1109/PLASMA.1999.829470)

[50] Seward, C. (1997). Compact toroidal properties compared to ball lightning. *IEEE ICOPS'97 Abstracts*, pp. 320-321. DOI: [10.1109/PLASMA.1997.605182](https://doi.org/10.1109/PLASMA.1997.605182)

[51] Versteegh, A., Behringer, K., Fantz, U., Fussmann, G., Jüttner, B. & Noack, S. (2008). Long-living plasmoids from an atmospheric water discharge. *Plasma Sources Sci. Technol.* 17, 024014. DOI: [10.1088/0963-0252/17/2/024014](https://doi.org/10.1088/0963-0252/17/2/024014)

[52] Dikhtyar, V. & Jerby, E. (2006). Fireball ejection from a molten hot spot to air by localized microwaves. *Phys. Rev. Lett.* 96, 045002. DOI: [10.1103/PhysRevLett.96.045002](https://doi.org/10.1103/PhysRevLett.96.045002)

[53] Peer, J. & Kendl, A. (2010). Transcranial stimulability of phosphenes by long lightning electromagnetic pulses. *Phys. Lett. A* 374, 2932-2935. DOI: [10.1016/j.physleta.2010.05.023](https://doi.org/10.1016/j.physleta.2010.05.023)

[54] Peer, J., Cooray, V., Cooray, G. & Kendl, A. (2010). Erratum and addendum to "Transcranial stimulability of phosphenes by long lightning electromagnetic pulses". *Phys. Lett. A* 374, 4797-4799. DOI: [10.1016/j.physleta.2010.09.071](https://doi.org/10.1016/j.physleta.2010.09.071)

[55] Ivanov, K.G. & Harshiladze, A.F. (1985). Interplanetary hydromagnetic clouds as flare-generated spheromaks. *Solar Phys.* 98, 379-386. DOI: [10.1007/BF00152467](https://doi.org/10.1007/BF00152467)

### Added in v0.9

[56] Zhao, S. et al. (2024). Visualization of a Toroidal Vortex Structure Forming in the Laboratory Ball Lightning of the Gatchina Discharge. *IEEE Transactions on Plasma Science* 52, 1193–1202. DOI: [10.1109/TPS.2024.3382930](https://doi.org/10.1109/TPS.2024.3382930)

[57] Yang, K.E., Wheatland, M.S. & Gilchrist, S.A. (2020). Relative Magnetic Helicity Based on a Periodic Potential Field. *Astrophysical Journal* 894, 151. DOI: [10.3847/1538-4357/ab8810](https://doi.org/10.3847/1538-4357/ab8810)

[58] Franck, E., Hölzl, M., Lessig, A. & Sonnendrücker, E. (2015). Energy conservation and numerical stability for the reduced MHD models of the non-linear JOREK code. *ESAIM: Mathematical Modelling and Numerical Analysis* 49, 1331–1365. DOI: [10.1051/m2an/2015014](https://doi.org/10.1051/m2an/2015014)

[59] Taylor, J.B. & Newton, S.L. (2015). Special topics in plasma confinement. *Journal of Plasma Physics* 81, 205810501. DOI: [10.1017/S0022377815000707](https://doi.org/10.1017/S0022377815000707)

### Added in v0.9.2

[60] Faddeev, L. & Niemi, A.J. (2000). Magnetic geometry and the confinement of electrically conducting plasmas. *Phys. Rev. Lett.* 85, 3416–3419. DOI: [10.1103/PhysRevLett.85.3416](https://doi.org/10.1103/PhysRevLett.85.3416)

[61] Faddeev, L., Freyhult, L., Niemi, A.J. & Rajan, P. (2002). Shafranov's virial theorem and magnetic plasma confinement. *J. Phys. A: Math. Gen.* 35, L133–L139. DOI: [10.1088/0305-4470/35/11/101](https://doi.org/10.1088/0305-4470/35/11/101)

[62] Donoso, J.M., Trueba, J.L. & Rañada, A.F. (2006). The riddle of ball lightning: a review. *The Scientific World Journal* 6, 254–278. DOI: [10.1100/tsw.2006.48](https://doi.org/10.1100/tsw.2006.48)

[63] Tsui, K.H. (2001). Force-free field model of ball lightning. *Phys. Plasmas* 8, 687–689. DOI: [10.1063/1.1343511](https://doi.org/10.1063/1.1343511)

[64] Finkelstein, D. & Rubinstein, J. (1964). Ball lightning. *Phys. Rev.* 135, A390–A396. DOI: [10.1103/PhysRev.135.A390](https://doi.org/10.1103/PhysRev.135.A390)

[65] Shafranov, V.D. (1958). On magnetohydrodynamical equilibrium configurations. *Sov. Phys. JETP* 6, 545–554. Russian original: *Zh. Eksp. Teor. Fiz.* 33, 710–722 (1957). JETP: [e_006_03_0545](https://www.jetp.ras.ru/cgi-bin/dn/e_006_03_0545.pdf)

[66] Wooding, E.R. (1963). Ball lightning. *Nature* 199, 272–273. DOI: [10.1038/199272a0](https://doi.org/10.1038/199272a0)

[67] Seward, C. (2014). Ball lightning events explained as self-stable spinning high-density plasma toroids or atmospheric spheromaks. *IEEE Access* 2, 153–159. DOI: [10.1109/ACCESS.2014.2308476](https://doi.org/10.1109/ACCESS.2014.2308476)

[68] Funaro, D. (2022). Ball lightning as plasma vortexes: a reinforcement of the conjecture. *Appl. Sci.* 12, 3451. DOI: [10.3390/app12073451](https://doi.org/10.3390/app12073451)

[69] Wu, H.-M. & Chen, Y. (1989). Magnetohydrodynamic equilibrium of plasma ball lightning. *Phys. Fluids B* 1, 1753–1755. DOI: [10.1063/1.858903](https://doi.org/10.1063/1.858903)

[70] Kaiser, R. & Lortz, D. (1995). Ball lightning as an example of a magnetohydrodynamic equilibrium. *Phys. Rev. E* 52, 3034–3044. DOI: [10.1103/PhysRevE.52.3034](https://doi.org/10.1103/PhysRevE.52.3034)

[71] Cameron, R.P. (2018). Monochromatic knots and other unusual electromagnetic disturbances: light localised in 3D. *J. Phys. Commun.* 2, 015024. DOI: [10.1088/2399-6528/aa9761](https://doi.org/10.1088/2399-6528/aa9761)

[72] Cameron, R.P., Löffler, W. & Stephan, K.D. (2021). Theoretical proposal for the experimental realisation of a monochromatic electromagnetic knot. *J. Opt.* 23, 064006. DOI: [10.1088/2040-8986/abfc33](https://doi.org/10.1088/2040-8986/abfc33)

[73] Valverde, A.M. et al. (2020). Numerical simulation of knotted solutions for Maxwell equations. *Phys. Rev. E* 101, 063305. DOI: [10.1103/PhysRevE.101.063305](https://doi.org/10.1103/PhysRevE.101.063305)

[74] Bode, B. (2026). Totally tangential C-links and electromagnetic knots. *Topology and its Applications* 384, 109803. DOI: [10.1016/j.topol.2026.109803](https://doi.org/10.1016/j.topol.2026.109803)

[75] Alexeff, I. & Rader, M. (1995). Possible precursors of ball lightning – observation of closed loops in high-voltage discharges. *Fusion Technology* 27, 271–273. DOI: [10.13182/FST95-A30389](https://doi.org/10.13182/FST95-A30389)

### Added in v0.9.3

[76] Garrett, A.J.M. (2001). Comment on "A model of ball lightning as a magnetic knot with linked streamers" by A. F. Rañada et al. *J. Geophys. Res. Atmos.* 106, 2977. DOI: [10.1029/2000JD900233](https://doi.org/10.1029/2000JD900233)

[77] Vlasov, A.N. (1990). Possible formation of a toroidal current layer during a spark discharge. *Sov. Phys. JETP* 70, 259–262. Russian original: *Zh. Eksp. Teor. Fiz.* 97, 468–475. JETP: [e_070_02_0259](https://jetp.ras.ru/cgi-bin/dn/e_070_02_0259.pdf)
