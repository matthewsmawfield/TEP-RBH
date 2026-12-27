# The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate
**Matthew Lukin Smawfield**
Version: v0.7 (Blantyre)
First published: 28 December 2025 · Last updated: 27 December 2026
DOI: 10.5281/zenodo.18059250
Paper: 7 (TEP Series)

---

## Abstract

 The runaway supermassive black hole candidate RBH-1 ($z = 0.964$) is interpreted in the literature as a $2\times10^{7}\,M_\odot$ perturber moving at $v_\bullet = 954$ km/s that shock-heats circumgalactic gas into a 62 kpc star-forming wake. This paper presents a two-sided quantitative audit.

 First, the standard shocked-wake interpretation is tested against conservation laws using only its own published inputs: exact CGM-frame momentum conservation truncates the wake within $L_{\rm brake} \approx 1$–$2$ kpc for any realistic star-formation efficiency (a linear rescaling floor of $v_0 \gtrsim 3.3\times10^{4}$ km/s, above the gravitational-wave recoil ceiling); the intercepted baryon budget falls short of the wake stellar mass by a factor of four (400% required efficiency at the 4 kpc limb, 2,800% at the 1.5 kpc tip); the tip [O III] luminosity exceeds the mechanical power entering the tip aperture by $6.7\times$ ($135$–$673\times$ bolometric); the main-sequence turnoff at the 73 Myr wake age caps bottom-light IMF rescaling at $4.1\times$, twenty to seventy times below the required mass-to-light reduction; Bondi accretion at the inferred speed starves the engine to $0.28\,M_\odot$ over the wake lifetime; and cooling times at the literature's own circumgalactic density and metallicity exceed the dynamical time by $t_{\rm cool}/t_{\rm dyn} \sim 4\times10^{3}$, with incomplete-shock cooling lengths of 5.5–97 kpc against a 1.2 kpc nose.

 Second, the public JWST/NIRSpec IFU dataset (MAST 10.17909/8d8q-r813) is audited directly. The archive processing skipped across-slice distortion correction, flicker-noise removal, bad-pixel self-calibration, and background subtraction. Empirical noise exceeds the formal error model by a factor of 23–53. The co-spatial [O III]+H$\alpha$ tip knot is spectrally unresolved in single 194 km/s channels, with across-spaxel centroid spans of 230–370 km/s — comparable to the documented across-slice distortion budget and a factor of two to three smaller than the published $\sim$650 km/s discontinuity.

 Reprocessing the Level-1b rate files with these corrections (Section 3.5) reduces the empirical-to-formal noise ratio from 23–53$\times$ to $1.25\times$ in the cubes and $2.3\times$ in the extracted spectra, confirming the artifactual origin of the archive noise properties. The tip emission is recovered at 53–72$\sigma$ (archive: 4.4$\sigma$) with the [O III] doublet ratio at the exact theoretical value and all three lines centroided within 2 km/s. The published $\sim$650 km/s coherent step disappears after reprocessing. The upstream–downstream test measures $-2$ to $+16$ km/s, with the coherent tip kinematics consisting of a $\sim$70 km/s shear superposed on a line center $\approx 200$ km/s blueward of systemic — the adopted sensitivity-band scale, consistent with the Keck seeing-integrated width.

 RBH-1 is then examined as a candidate Temporal Topology configuration: a coherent region of altered proper-time rate whose Temporal Shear supplies a conservative body force on pre-existing cold gas. The dynamically consistent treatment requires a potential depth scaling as $(\Delta v)^{2}$ — $2.35\times10^{-6}$ at rest entry and $4.55\times10^{-6}$ in the collinear pattern-speed benchmark for the published 650 km/s step, falling by a factor of 5–19 at the adopted distortion-corrected sensitivity velocities — and the observed negative dip is the infall signature of a two-dimensional double-sided attractive well. The cold-caustic ceiling caps pure trailing-stream focusing at $\lesssim 60$ km/s — closing the focusing channel at every observed velocity scale — so the organized velocity field reads as collapse-triggering structure within the well, a channel the ceiling does not bound. The point-sourced response of a $2\times10^{7}\,M_\odot$ perturber is quantitatively excluded from ballistically driving the full published step (0.5–0.9% of the required depth across all ambient conditions), so the operative channel is not bulk acceleration but gravitational triggering: in the unscreened outer halo of the host galaxy GX — where the baryonic acceleration falls from $2.9\,g_t$ at the core to $5.7\times10^{-4}\,g_t$ at the 71 kpc virial edge — the external-field-truncated gravitational coupling rises monotonically from $1.7\times$ the Newtonian value at 2 kpc to $25.9\times$ at the 70.9 kpc tip — a factor of 15 of outward amplification, the exact inverse of ram-pressure fading — compressing the filament-interior Jeans mass from the Newtonian $9.0\times10^{7}\,M_\odot$ down to $6.8\times10^{5}\,M_\odot$ at linear perturbation onset and $8.2\times10^{6}\,M_\odot$ ($\lambda_J = 0.77$ kpc) when finite clump self-gravity is included self-consistently alongside GX's external field at the 70.9 kpc tip, landing squarely inside the $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot-fragmentation scale inferred from the wake's total stellar mass while the jointly screened distributed core-plus-filament two-branch profile supplies $169$–$186$ km/s of coherent infall speed ($91$–$100\%$ of the re-reduced $-185$ km/s tip offset): pre-existing cold gas is gravitationally sterile in Newtonian gravity, and the enhanced coupling is what fragments it into sub-kpc star-forming knots, with zero free parameters. The operative triggering channel requires no compact lensing mass concentration; the HST lensing non-detection instead constrains any macroscopic deep-well extension. Explicit falsification criteria are stated, including the calibration-clean velocity amplitude from the re-reduced IFU data, deep radio-continuum limits on ballistic relics, and the wake cooling profile.

 *Keywords:* black holes: individual (RBH-1) – dark matter – gravitation – scalar fields – temporal equivalence principle

## 1. Introduction: The RBH-1 Anomaly

*Note:* This paper applies TEP calibrations established from terrestrial GNSS data (Smawfield 2025g) to an astrophysical candidate, and audits both the standard interpretation and the candidate interpretation against public data. No calibration is performed here; every quantitative input is either published literature or public archive data.

In December 2025, JWST spectroscopy confirmed the first candidate runaway supermassive black hole. Designated RBH-1, the object carries an inferred mass of approximately $2\times10^{7}\,M_\odot$ and a proper motion of $v_{\bullet} = 954^{+110}_{-126}$ km/s, trailing a 62 kpc linear feature of active star formation (van Dokkum et al. 2023; van Dokkum et al. 2026). The discovery was interpreted as consistent with theoretical predictions that supermassive black holes can be ejected from their host galaxies via gravitational-wave recoil following a black hole merger (Campanelli et al. 2007).

At $z = 0.964$, RBH-1 appears as a luminous streak extending from the host galaxy GX — a $M_\ast \approx 7\times10^{9}\,M_\odot$, $\sigma_{\rm gal} = 60\pm7$ km/s galaxy serendipitously imaged in the field of the foreground ultra-diffuse dwarf RCP 28, the original target of the HST program. A bow-shaped interaction region marks the wake's leading edge, while star formation extends along its entire length. Within months of the confirmation paper, four independent analyses examined the standard shocked-wake picture: Sánchez Almeida et al. (2026) on the emission-line diagnostics, Islam et al. (2026) on the gravitational-wave recoil progenitor reconstruction, Kaul & Oh (2026) on the hydrodynamic prerequisites for wake star formation, and Su & Faucher-Giguère (2026) on wind-driven alternatives. This paper audits that literature quantitatively and then examines the candidate Temporal Topology interpretation with the same severity.

![RBH-1 Observation](site/figures/figure_01_observation.png)

 Figure 1: Schematic of the RBH-1 System. Conceptual diagram of the 62 kpc linear wake extending from the host galaxy GX at $z = 0.964$ (the foreground ultra-diffuse dwarf RCP 28 was the original HST pointing target), the bow-shaped interaction region at the tip, and the kinematic step reported by van Dokkum et al. (2026), whose intrinsic amplitude is audited in Section 3.

### The Observational Puzzle

While the confirmation of RBH-1 as a runaway black hole candidate is itself remarkable, the object presents a deeper observational anomaly. It appears as a linear streak of light extending 62 kpc from the host galaxy. At its tip lies a bright, bow-shaped interaction region where JWST spectroscopy was reported to reveal a sharp kinematic discontinuity: a line-of-sight velocity change of order $\sim 600$–$650$ km/s across $\sim$1 kpc (van Dokkum et al. 2026). The intrinsic amplitude of this discontinuity is itself an object of audit in this paper (Section 3): the archive data products were processed with the relevant instrumental artifact corrections skipped, the direct archive audit finds the tip emission spectrally unresolved with across-spaxel centroid spans of 230–370 km/s, and the full Level-1b re-reduction with the corrective chain enabled (Section 3.5) shows that the published $\sim$650 km/s step does not survive ($-1.7$ to $+16.3$ km/s), leaving a narrow co-spatial knot at $v_0 \approx -197$ km/s relative to systemic with a $67$–$70$ km/s internal shear.

In a purely hydrodynamic picture, a compact perturber moving at $v \sim 10^{3}$ km/s through circumgalactic gas would be expected to drive a strong bow shock and turbulent wake, producing post-shock temperatures of order $10^{7}$ K and associated hot-phase emission. RBH-1 instead exhibits a narrow, structurally coherent wake whose line diagnostics are consistent with gas cool enough to support ongoing star formation. This creates a fundamental quantitative tension — one that the 2026 literature has progressively sharpened rather than resolved.

### Empirical constraints (primary measurements)

#### Table 1: Fiducial Parameters and Assumptions

| Parameter | Value | Source | Role in Analysis |
| --- | --- | --- | --- |
| RBH-1 Mass ($M_{\bullet}$) | $\sim 2 \times 10^{7} M_{\odot}$ (inferred) | van Dokkum et al. (2026) | Model-dependent; audited in §2 |
| Host galaxy GX mass ($M_\ast$) | $7\times10^{9}\,M_\odot$ | van Dokkum et al. (2026) | Sets virial boundary and unscreening profile |
| GX velocity dispersion ($\sigma_{\rm gal}$) | $60 \pm 7$ km/s | van Dokkum et al. (2026) | Implies $M_{\rm BH}\text{–}\sigma \approx 1.6\times10^{6}\,M_\odot$ |
| Wake Velocity ($v_{\bullet}$) | $954^{+110}_{-126}$ km/s | van Dokkum et al. (2026) | Defines shock Mach number; ref-frame corrected in §2 |
| Velocity Jump ($\Delta v_{\text{obs}}$) | $\sim 600$–$650$ km/s (published); 230–370 km/s (archive spans); $-1.7$ to $+16.3$ km/s step, $v_0 \approx -197$ km/s offset, $67$–$70$ km/s shear (re-reduced §3.5) | JWST NIRSpec; this work §3 | Primary observable; audited and re-reduced in §3 |
| Tip line width (Keck/LRIS) | $\sigma = 31 \pm 4$ km/s | van Dokkum et al. (2026) | Constrains thermal state of emitting gas |
| Wake Radius ($R_{\text{wake}}$) | $\sim 0.7$ kpc | HST WFC3/UVIS | Constrains dynamical time |
| Ambient Density ($n_{\text{CGM}}$) | $10^{-3} \text{ cm}^{-3}$ | Standard CGM model; adopted by all 2026 analyses | Controls cooling efficiency |
| Gas metallicity ($Z$) | $\approx 0.2\,Z_\odot$ | van Dokkum et al. (2026) | Suppresses cooling function |
| Critical Threshold ($t_{\text{cool}}/t_{\text{dyn}}$) | $> 1$ (Inefficient) | Radiative Physics | Criterion for "cold" wake |

 *Note: cooling calculations in this paper adopt the literature's own circumgalactic parameters ($n_{\rm CGM} = 10^{-3}$ cm$^{-3}$, $Z \approx 0.2\,Z_\odot$) unless otherwise noted.*

 - Redshift and extent: $z = 0.964$, wake length 62 kpc projected (70.9 kpc deprojected at the published inclination; van Dokkum et al. 2023, 2026).

 - JWST kinematics at apex: $\Delta v_{\mathrm{LOS}}\sim 650$ km/s across $\sim$1 kpc ($\sim$0.10") at the tip as published; the direct archive audit of Section 3 finds across-spaxel centroid spans of 230–370 km/s at the co-spatial [O III]+H$\alpha$ knot.

 - Best-fit perturber motion: $v_{\bullet}=954^{+110}_{-126}$ km/s, inclination $i=29^{+6}_{-3}\,\mathrm{deg}$ (van Dokkum et al. 2026); the reference-frame audit of Section 2 revises these to $v_\bullet \approx 1330$ km/s, $i \approx 20^{\circ}$ within the model's own assumptions.

Taken together, the kinematics and thermodynamic diagnostics suggest a large perturbation with limited thermalization. The following sections frame this tension through two related problems: the Temperature Paradox and the Geometry Problem, before the conservation-law audit of Section 2 quantifies the full extent of the standard model's difficulties.

### The Cooling Bottleneck

A bow shock at $v_s \sim 10^{3}$ km/s corresponds to Mach numbers $\mathcal{M} \gg 1$ in typical circumgalactic conditions. Standard Rankine–Hugoniot jump conditions mandate substantial conversion of bulk kinetic energy into thermal energy. For the published perturber speed $v_s = v_\bullet = 954$ km/s, the characteristic post-shock temperature is:

 \begin{equation} \label{eq:shock_temp} T_s = \frac{3}{16} \frac{\mu m_p}{k_B} v_s^2 \approx 1.24 \times 10^7 \text{ K} \end{equation}

At this temperature, thermal pressure strongly suppresses gravitational collapse. Since the Jeans mass scales as $M_J \propto T^{3/2}$, raising the temperature from $100$ K to $10^7$ K increases the characteristic collapse mass scale by a factor of $10^{7.5}$ ($\sim 3\times10^{7}$), making in-situ star formation in recently shocked gas difficult without highly efficient cooling.

#### The Cooling Bottleneck ($t_{\mathrm{cool}} \gg t_{\mathrm{dyn}}$) at Literature Parameters

The standard resolution invokes rapid radiative cooling, potentially aided by turbulent mixing or thermal instabilities (e.g., Gronke & Oh 2018). Its viability is quantitatively constrained by the cooling physics — and the constraint is far more severe at the circumgalactic parameters adopted by the 2026 RBH-1 literature itself than under conservative compressed-phase assumptions. At $T \sim 10^{7}$ K, cooling is dominated by free-free emission with metal-line contributions. For the measured wake metallicity $Z \approx 0.2\,Z_\odot$, the cooling function is suppressed to $\Lambda(T) \approx 1.0\times10^{-23}$ erg cm$^{3}$ s$^{-1}$ (Sutherland & Dopita 1993, scaled). The cooling time at the literature's ambient density $n_{\rm CGM} = 10^{-3}$ cm$^{-3}$ is:

 \begin{equation} \label{eq:cooling_time} t_{\mathrm{cool}} = \frac{3 k_B T}{2 n \Lambda(T)} = \frac{3 \times (1.38 \times 10^{-16}) \times (1.24 \times 10^{7})}{2 \times (10^{-3}) \times (1.0 \times 10^{-23})}\ \mathrm{s} \approx 8,140\ \mathrm{Myr} \end{equation}

Even allowing the full $4\times$ strong-shock compression ($n = 4\times10^{-3}$ cm$^{-3}$), the cooling time remains $\approx 2,035$ Myr. The relevant comparison timescale is the sound-crossing time of the wake. The post-shock sound speed for a fully ionized plasma ($\gamma = 5/3$, $\mu = 0.6$) at $T = 1.24\times10^{7}$ K is $c_s \approx 533$ km/s, giving $t_{\mathrm{dyn}} = w/c_s \approx 1.8$ Myr across a $w = 1$ kpc wake width — a conservative choice, since the narrower observed width would shorten $t_{\rm dyn}$ further. The critical ratio is therefore:

\begin{equation} \label{eq:cooling_inequality} \frac{t_{\mathrm{cool}}}{t_{\mathrm{dyn}}} = 4,440\ \text{(pre-compression)};\quad 1,110\ \text{(post-shock compression)} \end{equation}

The incomplete-shock analysis of Jin & Raymond (2025) sharpens the same constraint spatially: the MAPPINGS-class cooling column scales as $\Delta r_{\rm cool} \propto v_s^{4}/(n_H \Lambda)$, yielding $\Delta r_{\rm cool} \approx 0.95$ kpc at $v_s = 300$ km/s, $\approx 5.5$ kpc at $v_s = 465$ km/s, and $\approx 97$ kpc at $v_s = 954$ km/s — against a bow nose only $0.8$–$1.2$ kpc long. Complete one-dimensional shock models truncated at the observed nose are therefore physically inconsistent with their own microphysics (cf. Alarie & Drissen 2019), and collisionless-shock electron–ion non-equilibration ($T_e \ll T_i$) further violates the equilibration assumptions hard-coded into the published photoionization fits. Only at densities $n \gtrsim 1$ cm$^{-3}$ — three orders of magnitude above the circumgalactic value — does the ratio approach unity. Dust-assisted cooling is unavailable because high-velocity shocks efficiently destroy grains via sputtering (Draine & Salpeter 1979).

![Cooling Sensitivity Analysis](site/figures/figure_02_sensitivity.png)

 Figure 2: Cooling Sensitivity Analysis at Literature CGM Parameters. The ratio of cooling time to dynamical time ($t_{\text{cool}}/t_{\text{dyn}}$) as a function of gas density, evaluated at the published post-shock temperature $T = 1.24\times10^{7}$ K for $Z = 0.2\,Z_\odot$ (RBH-1's measured metallicity, solid) and $Z = Z_\odot$ (dotted). At the circumgalactic density adopted throughout the 2026 literature ($n \sim 10^{-3}$ cm$^{-3}$), the ratio is $t_{\rm cool}/t_{\rm dyn} = 4,440$ pre-compression, more than three orders of magnitude beyond the inefficient-cooling threshold; the compressed-phase estimate adopted in earlier shock-modeling ($n = 0.1$ cm$^{-3}$, solar metallicity, ratio $\approx 18$) is shown for comparison.

#### The Observational Verdict

Yet the RBH-1 wake exhibits active star formation immediately behind the apex. The observed stellar continuum colors were initially reported as well fit by monotonically increasing age with distance from the tip (van Dokkum et al. 2023), though Cycle 30 HST F200LP–F350LP colors are in tension with simple monotonic aging (Montes et al. 2024), and the confirmation paper itself revised several of the original inferences (van Dokkum et al. 2026). The thermodynamic tension in its sharpest form is:

 - If the gas was heated to $10^{7}$ K, it cannot cool fast enough to form stars anywhere along the wake ($t_{\rm cool}/t_{\rm dyn} \sim 10^{3}$–$10^{4}$).

 - If the gas was never heated, the observed velocity structure cannot arise from a collisional shock — and must either be instrumental, gravitational, or both.

Standard hydrodynamic resolutions require invoking multiple mechanisms simultaneously: magnetic draping to suppress turbulence (explaining the 50:1 aspect ratio), turbulent mixing to bypass the cooling bottleneck (explaining the cold wake), and non-equilibrium ionization to reconcile line ratios. Critically, these mechanisms are dynamically antagonistic — magnetic draping creates the laminar sheath that suppresses the turbulent mixing required to solve the cooling problem. The 2026 literature additionally requires a hand-seeded cold-gas shell surviving unrealistic cloud-crushing conditions (Kaul & Oh 2026) or a wind-driven double shock whose energetic prerequisites fail independent audit (Su & Faucher-Giguère 2026; Section 2).

This motivates the two-sided structure of this paper. The standard interpretation is first audited against conservation laws using only its own published inputs (Section 2). The primary JWST dataset is then audited directly against its own calibration artifacts (Section 3). Only then is the candidate non-thermal driver — coherent acceleration by a proper-time gradient, a metric shock in the dynamical rather than endpoint-redshift sense — examined with the same quantitative severity (Sections 4, 5, 6).

### The Geometry Problem

The wake's geometry is also nontrivial. Hydrodynamic wakes generally broaden with distance: drag induces turbulence, and Kelvin–Helmholtz instabilities disrupt linear features, causing them to widen and disperse over time. Yet, the RBH-1 wake remains needle-thin and coherent over $\sim$200,000 light-years. It does not broaden as a typical turbulent wake; it remains exceptionally collimated. This linearity has motivated alternative interpretations, including the possibility that the feature is a thin, edge-on galaxy (Sánchez Almeida et al. 2023). However, the velocity structure at the tip favors a localized interaction at the apex.

### Implications

The coexistence of a large kinematic discontinuity and weak thermalization places simple single-phase hydrodynamic bow-shock interpretations under quantitative tension — a tension the conservation-law audit of Section 2 converts into a set of independent, order-of-magnitude failures spanning momentum, baryon budget, radiative power, accretion accounting, and host-galaxy virial consistency.

Section 2 presents the conservation-law audit of the standard literature. Section 3 audits the public JWST dataset directly. Section 4 establishes the theoretical framework for the candidate soliton/wake interpretation, including the corrected two-dimensional transport kinematics. Section 5 develops the quantitative forward model. Section 6 confronts the candidate model with observation, Section 7 states explicit falsification criteria, Section 8 discusses implications, and Section 9 concludes.

## 2. The Conservation-Law Audit of the Standard Model

 Before any candidate interpretation is examined, the standard shocked-wake model is tested against conservation laws using only its own published inputs. Every quantity in this section is computed reproducibly in `scripts/steps/step_03_literature_conservation_audit.py` (`results/step_03_literature_conservation_audit.json`) from the published parameters of van Dokkum et al. (2026), Su & Faucher-Giguère (2026), Kaul & Oh (2026), and Islam et al. (2026). The audit is not a rhetorical comparison of models: each line below is an independent arithmetic failure internal to the standard interpretation.

### 2.1 Momentum Conservation: The Braking Catastrophe

 A perturber that transfers its momentum to swept-up gas obeys exact exponential braking in the CGM frame: $v_f = v_0 \exp(-f_p M_{\rm gas}/M_\bullet)$, with compression factor $f_p = 1 - 1/\chi = 2/3$ for a strong shock. To manufacture $2\times10^{8}\,M_\odot$ of wake stars at star-formation efficiency $\epsilon_{\rm SF}$, the black hole must sweep $M_{\rm gas} = 2\times10^{8}/\epsilon_{\rm SF}\,M_\odot$. Over the deprojected wake length $L_{\rm 3D} = 70.9$ kpc and flight time $t_{\rm wake} = 72.7$ Myr:

 - At $\epsilon_{\rm SF} = 1.0$ (100% efficiency, already unphysical): braking length $L_{\rm brake} = 10.6$ kpc — the perturber stalls after one-seventh of the wake; even the linear (optimistic) rescaling floor requires $v_0 \geq 7,314$ km/s.

 - At $\epsilon_{\rm SF} = 0.2$ (a generous realistic value): $L_{\rm brake} = 2.1$ kpc; linear floor $v_0 \geq 32,754$ km/s — an order of magnitude above the gravitational-wave recoil ceiling.

 - At $\epsilon_{\rm SF} = 0.1$: $L_{\rm brake} = 1.1$ kpc; linear floor $v_0 \geq 64,554$ km/s.

 Rescue by mass-to-light revision fails independently. A realistic recoil ($v_0 = 1,500$ km/s) requires the wake stellar mass to be overestimated by $R_{M/L} = 74$–$147\times$ at $\epsilon_{\rm SF} = 0.2$–$0.1$; even the GR super-kick ceiling ($v_0 = 5,000$ km/s) requires $20$–$40\times$. Yet exact Kroupa IMF integration against the 72.7 Myr main-sequence turnoff ($m_{\rm TO} \approx 6\,M_\odot$) caps the bottom-light reduction at $1/0.245 = 4.1\times$ — deleting every star below the turnoff recovers less than one-fifth of the factor required at realistic recoil, and extreme top-heavy slopes gain at most another factor of two. Momentum conservation alone closes the swept-up star-formation channel.

### 2.2 Baryon Conservation and the Tip Radiative-Power Violation

 The published interception rate $\dot{M}_{\rm in} = 0.7\,M_\odot\,{\rm yr}^{-1}$ across the $R_{\rm limb} = 4$ kpc bow limb sweeps $5.1\times10^{7}\,M_\odot$ over the 72.7 Myr flight time — one-quarter of the $2\times10^{8}\,M_\odot$ wake stellar mass, a required efficiency of 393%. Across the actual $1.5$ kpc tip aperture the intercepted mass is $7.2\times10^{6}\,M_\odot$, a required efficiency of 2,796%. Baryon conservation therefore independently requires the wake gas to be pre-existing cold material the perturber encounters rather than ambient CGM it sweeps up.

![Conservation-law audit](site/figures/figure_03_conservation_audit.png)

 Figure 3: Conservation-Law Failure of the Standard Model (`step_03`). (a) Exact CGM-frame momentum braking truncates the wake within $L_{\rm brake} = 1$–$11$ kpc across the efficiency range; sustaining the full 70.9 kpc length requires initial velocities of $7,300$–$128,000$ km/s across the two mass normalizations even under the linear-rescaling floor, against the gravitational-wave recoil band (realistic $1{,}500$ km/s up to the GR super-kick ceiling of $5{,}000$ km/s); both mass normalizations are shown. (b) The intercepted baryon budget requires conversion efficiencies of 393% at the 4 kpc limb and 2,796% at the 1.5 kpc tip — 4 to 28 times the 100% physical ceiling.

 The power budget fails in the same direction. The mechanical power entering the tip aperture is $\dot{E}_{\rm kin,tip} = \tfrac{1}{2}\dot{M}_{\rm in,tip} v_\bullet^2 = 2.8\times10^{40}$ erg s$^{-1}$, while the observed tip [O III]$\lambda 5007$ luminosity alone is $1.9\times10^{41}$ erg s$^{-1}$ — $6.7\times$ the total mechanical input. At the standard 1–5% [O III]-to-bolometric conversion for shock emission, the implied bolometric output exceeds the tip mechanical power by $135$–$673\times$, and the full 4 kpc limb power by $19$–$95\times$. The tip radiates far more energy than the standard model supplies to it.

### 2.3 The Reference-Frame Audit

 The kinematic inference chain of van Dokkum et al. (2026, Eqs. 1–5) omits the CGM-frame compression factor $(1 - 1/\chi) = 2/3$ in the post-shock velocity projection and the $\cos^2\theta = 0.25$ limb factor at the fitted $\theta = 60^{\circ}$. Restoring both within the model's own assumptions shifts the solution to $v_\bullet \cos i = 1,252$ km/s, $i = 20.3^{\circ}$, $v_\bullet = 1,334$ km/s, and raises the post-shock temperature from $1.24\times10^{7}$ K to $2.43\times10^{7}$ K — a factor of 1.96. Every downstream quantity in the standard analysis (Mach number, cooling length, shock age) inherits this shift; the corrected values worsen the cooling bottleneck rather than relieving it.

### 2.4 The Host-Galaxy Virial Audit

 GX's measured properties bound the environment independently of any wake model. The Kormendy & Ho (2013) $M_{\rm BH}$–$\sigma$ relation at $\sigma_{\rm gal} = 60\pm7$ km/s implies $M_{\rm BH} \approx 1.6\times10^{6}\,M_\odot$ ($1.7\times10^{6}\,M_\odot$ on the Reines & Volonteri 2015 star-forming calibration) — the inferred $2\times10^{7}\,M_\odot$ perturber is $12.6\times$ above the scaling relation for its host, an inflation requiring RBH-1's progenitor to have been essentially the entire bulge. The virial temperature of GX's halo is $T_{\rm vir} = (\mu m_p/k_B)\sigma_{\rm gal}^2 = 2.6\times10^{5}$ K and the virial radius at $z = 0.964$ is $R_{\rm vir} \approx 70$ kpc — placing the deprojected wake tip (70.9 kpc) at the virial edge, where the hydrostatic corona assumed by the shock models ($T_{\rm pre} = 1.6\times10^{6}$ K fitted at 64 kpc, $6.1\times$ the virial temperature) cannot exist in pressure equilibrium. The circumgalactic medium at the tip is the low-density halo outskirts, not the hot inner corona the photoionization fits assume.

### 2.5 The Wind-Fuel Audit (Su & Faucher-Giguère 2026)

 The wind-driven double-shock alternative requires sustained momentum flux $\dot{p}_{\rm wind} = 6\times10^{32}$ dyn over the wake lifetime. At $v_\bullet = 954$ km/s in an $n = 10^{-3}$ cm$^{-3}$ medium, Bondi accretion delivers $3.8\times10^{-9}\,M_\odot\,{\rm yr}^{-1}$ — a total of $0.28\,M_\odot$ over 72.7 Myr, against a required wind mass of $6.9\times10^{6}\,M_\odot$ at a 1,000 km/s terminal speed. The gravitationally bound radius at the perturber's speed is $R_{\rm bound} = GM_\bullet/v_\bullet^2 = 0.095$ pc, inside which a Toomre-stable disk holds at most $2\times10^{4}$–$2\times10^{5}\,M_\odot$ — the required wind mass exceeds the available bound reservoir by $35$–$346\times$. The engine is starved by more than an order of magnitude even before radiative efficiency is considered. The admitted X-ray luminosity in this picture ($L_{2\text{–}10\,{\rm keV}} \approx 2\times10^{42}$ erg s$^{-1}$) would imply an unobscured UV apparent magnitude $m_{\rm AB} \approx 24.5$ at the tip — four magnitudes brighter than the Cycle 30 HST point-source limit.

### 2.6 The Multiphase Cloud-Survival Collapse

 The hydrodynamic prerequisite for wake star formation — cold gas surviving the interaction — fails under current cloud-crushing physics (George, Das, & Gronke 2025). At the post-shock overdensity $\chi \approx 1,400$, Mach $\mathcal{M} \approx 8$, $Z = 0.2\,Z_\odot$ conditions of the wake, the critical survival radius exceeds the tip width (0.6–6 kpc against a $\sim$1 kpc nose), and high-$\chi$ penalties lengthen destruction further. The Kaul & Oh (2026) rescue requires a hand-seeded cold shell already in place — which is precisely the pre-existing-gas configuration the conservation audits independently demand, and which no longer requires the black hole to have manufactured anything.

### 2.7 The Progenitor-Reconstruction Audit (Islam et al. 2026)

 Islam et al. (2026) reconstruct the progenitor binary of the recoiling black hole, combining the measured runaway velocity with numerical-relativity and perturbation-theory recoil predictions to infer a precessing binary at mass ratio $m_1/m_2 \lesssim 6$ with a highly spinning primary ($\chi \sim 0.75$), merged $\sim 70$ Myr ago, and concluding that GX formed through a major gas-rich merger at mass ratio $\lesssim 4$. The reconstruction is internally consistent as far as it goes, but three features of its load-bearing structure survive audit poorly.

 - **The inference chain is circular in the audited velocity.** Every constraint in the reconstruction — the mass-ratio ceiling, the high-spin requirement, the precession inference — is keyed to the runaway speed $954^{+110}_{-126}$ km/s, which is not measured independently of the wake kinematics. It is inferred from the same tip velocity discontinuity whose amplitude Section 3 shows to be artifact-contaminated in the archive reduction. A downward revision of the kinematic step propagates nonlinearly through the recoil mapping: lower recoil requires neither the extreme spin nor the finely tuned precessing configuration, and the wet-merger inference weakens with it. The reconstruction therefore inherits the calibration systematic quantified in this paper rather than constraining the object independently of it.

 - **The dead engine against the live wind.** The same literature that adopts the recoil reconstruction also requires, in the wind-driven wake model, a sustained radiatively efficient engine powering the interaction. The ejection reconstruction forbids it: a recoiling black hole carries only its gravitationally bound reservoir — computed in Section 2.5 to a Bondi-starved $0.28\,M_\odot$ over the wake lifetime at the inferred speed — and cannot sustain the wind momentum flux the double-shock model requires. The two papers' premises are mutually exclusive: either the engine remained active, in which case it was not ejected with a starved reservoir, or it was ejected as reconstructed, in which case the wind model's power source does not exist.

 - **The violent origin against the quiescent medium.** A major gas-rich merger 70 Myr before the observations — short against halo relaxation timescales — should leave a kinematically disturbed circumgalactic environment. The observed wake gas is instead cold and quiescent, with line widths of tens of km/s rather than the merger-driven turbulent widths expected on these timescales. The merger hypothesis sits in tension with the medium it must invoke the gas to reside in — while, notably, independently motivating exactly the abundant cold-gas supply that the pre-existing-filament interpretation requires.

 None of this excludes the recoil reconstruction; it establishes that the reconstruction is not independent evidence for the standard picture, since its central input is the quantity the data audit places in question, and its environmental implications are selectively adopted.

 **Audit verdict.** The standard model fails six independent conservation or boundary-condition tests at the order-of-magnitude level: momentum (braking within 1–2 kpc at realistic efficiency), baryon budget (400–2,800% required efficiency), radiative power (6.7–673$\times$ deficit), reference frame (internal inconsistency shifting $v_\bullet$ to 1,334 km/s), host virial structure (hot corona impossible at the tip radius), and engine fuel supply (35–346$\times$ shortfall). These failures do not by themselves validate any alternative. They establish that the published parameter values — in particular the 650 km/s velocity step and the $2\times10^{7}\,M_\odot$ mass — are model-dependent products of an interpretation that violates its own inputs, and cannot be adopted as hard constraints on any theory, including this one.

## 3. Direct Audit of the JWST/NIRSpec Dataset

 The sharpest empirical question — the intrinsic amplitude of the tip velocity step — is a property of the data, not of any model. The public MAST archive (10.17909/8d8q-r813, Program GO-3149) is therefore audited directly in this work (`scripts/steps/step_04_mast_ifu_audit.py`, `results/step_04_mast_ifu_audit.json`); to the authors' knowledge this is the first independent examination of the reduced products.

### 3.1 Archive Processing State

 The archive Level-3 cubes were processed with JWST Calibration Pipeline CAL_VER = 3.0.0 (CRDS context jwst_1584.pmap). The PRIMARY headers record the processing state of every mitigation step relevant to compact-source IFU kinematics: the adaptive trace model correction for across-slice distortion (S_TRCMOD — the Build 12.3 remedy for the artifacts documented in STScI memo JWST-STScI-009029), flicker-noise removal (S_CLNFNS), bad-pixel self-calibration (S_BPXSLF), pixel replacement (S_PXREPL), and background subtraction (S_BKDSUB) are all recorded as SKIPPED. The cubes in the archive are therefore not the artifact-corrected products the current pipeline generation is capable of producing.

### 3.2 Empirical Noise Versus the Formal Error Model

 Line-free continuum channels yield an empirical noise floor (median absolute deviation across spaxels) exceeding the formal ERR extension by a median factor of $22.9\times$ around [O III] and $22.6\times$ around H$\alpha$ in the cubes, and $53\times$ in the extracted 1D spectra. The pipeline error model is not a faithful noise estimate for this dataset: significance estimates, centroiding precision, and any sub-channel analysis that adopt the formal errors are optimistic by more than an order of magnitude in amplitude.

 Two scope statements define what this audit does and does not establish. First, the noise-inflation measurement characterizes the archive Level-3 products; the published analysis of van Dokkum et al. (2026) employed a custom reduction with dedicated $1/f$ noise removal and shifted nod subtraction rather than the automated archive cubes, and the inflation factor therefore does not transfer one-to-one to their processed data. Second, the across-slice distortion systematic is in a different category entirely: it is a wavelength-dependent *centroid displacement*, not additive noise, and no noise-cleaning procedure can remove it. The adaptive-trace remedy for the artifacts documented in Beck (2025, JWST-STScI-009029) entered the calibration pipeline only in the Build 12.3 generation — posterior to the pipeline version of the published analysis — so no reduction of this dataset in the literature to date carries the correction, in either the archive or the custom processing chain. It is precisely this systematic that the corrected re-reduction of Section 3.5 isolates: same pipeline generation as the archive products, same CRDS context family, with the trace-model, flicker-noise, bad-pixel, and background corrections switched on — so that any change in the measured velocity field is attributable to the corrections and nothing else.

### 3.3 The Tip Kinematics Measured Directly

 The two nodded pointings (WAKEPOS1/WAKEPOS2, separated by 1.07 arcsec perpendicular to the wake axis) permit a self-referenced nod-difference reconstruction that cancels detector artifacts to first order. The WCS-verified pairing isolates a compact co-spatial [O III]$\lambda 5007$ + H$\alpha$ knot at RA = 40.440485, Dec = $-8.350471$ — the apex tip. Three findings follow:

 - *The tip emission is spectrally unresolved.* [O III]$\lambda 5007$ peaks in a single 6.36 Å (193.9 km/s) channel at $v = -93$ km/s with both adjacent channels at insignificant flux — a line narrower than the instrumental resolution, consistent with the Keck/LRIS $\sigma = 31\pm4$ km/s measurement and inconsistent with hot-phase thermal widths.

 - *The across-spaxel centroid spans are modest.* Across the $0.3''\times0.5''$ tip region the H$\alpha$ centroids span 228 km/s (dispersion-fit central value $v_0 = -151\pm46$ km/s, deconvolved width $\sigma_{\rm int} \approx 125$ km/s) and the [O III] centroids span 366 km/s, with a per-spaxel sensitivity to sub-pixel nod registration of 71 km/s at [O III] (28 km/s at Hα). These spans are a factor of two to three smaller than the published $\sim$650 km/s discontinuity.

 - *The deconvolved H$\alpha$ width is an aperture-blend, not a thermal width.* The $\sigma_{\rm int} \approx 125$ km/s value is measured across a $0.3''\times0.5''$ region within which the line centroids themselves gradient by $230$–$370$ km/s; a spectrum blending spatially displaced narrow components necessarily broadens by the internal gradient. It is additionally a low-significance deconvolution ($\pm 46$ km/s centroid uncertainty) against a line-spread function of comparable width ($\sigma_{\rm LSF} \approx 116$ km/s), so the quadrature subtraction is dominated by the subtraction error. The thermal-width falsifier of Section 7 is conditioned on spatially resolved, high-S/N line profiles; neither condition is met by the present aperture blend, and the consistent interpretation of the archive data is that the width field is gradient-dominated rather than thermally dominated.

 - *The spans are comparable to the documented artifact budget.* The JWST-STScI-009029 across-slice distortion for compact sources corresponds to 1.2–2.0 spectral pixels, i.e. 233–388 km/s at [O III] and 178–296 km/s at Hα. The measured centroid structure is of the same order as the uncorrected instrumental systematic — it cannot be interpreted as astrophysical kinematics until the artifact correction is applied.

### 3.4 The Keck Consistency Check

 An independent constraint comes from the ground. The Keck/LRIS tip measurement was obtained at 0.7–1.0 arcsec seeing, integrating the entire 0.1 arcsec JWST apex region into one resolution element. A genuine 650 km/s velocity spread across that region would convolve to a broad, possibly multi-component profile; the observed spectrum is a single narrow Gaussian at $\sigma = 31\pm4$ km/s. The seeing-integrated measurement therefore bounds the flux-weighted intrinsic velocity swing of the cold tip gas to values far below the published step, independently of any IFU calibration question.

### 3.5 The Re-Reduction Program

 A full re-reduction from the Level-1b rate files with the corrective chain enabled has been completed as part of this work (`scripts/steps/step_06_mast_rereduce.py`, jwst 3.0.0 — the same pipeline generation as the archive products). Two structural properties of the dataset govern the design. First, the sixteen NRS1 exposures split into eight long 3501.3 s science integrations ($N_{\rm ints}=3$, $N_{\rm groups}=16$, `IS_IMPRT = False`; activities 02101 and 04101) and eight short 145.9 s MSA-imprint (leakcal) exposures ($N_{\rm ints}=1$, $N_{\rm groups}=2$, `IS_IMPRT = True`; activities 06101 and 08101). Direct inspection of the rate files shows that the two-group imprint exposures carry $14.5\times$ the empirical read noise of the science integrations ($0.0664$ versus $0.0046$ DN/s) and $\sim 1.5\times10^{4}$ unrejectable two-group cosmic-ray spikes above $5$ DN/s per dither (spatial overlap $<1.5\%$ between adjacent dithers), while `jwst.imprint.ImprintStep` subtracts the imprint data array without propagating its variance into `output_model.err` — yielding an empirical-to-formal noise ratio of $29.7\times$ at the rate level, independently sufficient to produce the archive's noise inflation. Omitting the noisy two-group imprint subtraction is physically safe for emission-line kinematics because MSA failed-open shutter leakage is spectrally smooth background continuum (median rate $\sim 0.003$ DN/s, below the science read-noise floor), which cancels in the self-referenced nod-pair difference and is removed exactly by the per-spaxel line-free continuum median subtraction. Second, the artifact corrections skipped in the archive — bad-pixel self-calibration across the eight-exposure science pool, $1/f$ flicker-noise removal, the Build 12.3 adaptive trace model (run at the operational CRDS setting oversample $=3$), pixel replacement, and Stage-3 IFU outlier detection — are all enabled here, with completion recorded in the Stage-3 product headers (S_BPXSLF, S_CLNFNS, S_TRCMOD, S_PXREPL, S_OUTLIR all COMPLETE).

 The verdict metrics, fixed prior to execution, evaluate as follows. The noise test passes decisively: the empirical-to-formal noise ratio collapses from the archive's 23–53$\times$ to $1.25\times$ in the corrected cubes and $2.31$–$2.35\times$ in the default Level-3 1D extracted spectra. At the co-spatial tip knot the corrected nod-difference reconstruction detects [O III]$\lambda 5007$ at 53.4$\sigma$, [O III]$\lambda 4959$ at 18.3$\sigma$, and H$\alpha$ at 71.7$\sigma$ (archive: 4.4$\sigma$ at [O III]$\lambda 5007$), with three internal validations: (i) the [O III]$\lambda\lambda 4959,5007$ Gaussian amplitude ratio measures $2.98$, matching the theoretical $2.98$ atomic transition ratio; (ii) all three lines agree on a common systemic-frame velocity centroid within 2 km/s ([O III]$\lambda 5007$: $v_0 = -198.3 \pm 3.0$ km/s; [O III]$\lambda 4959$: $-196.3 \pm 9.3$ km/s; H$\alpha$: $-196.7 \pm 1.8$ km/s); and (iii) independent extractions of the two nod pointings prior to combination reproduce the centroid to $5.1$ km/s in H$\alpha$ ($-194.2 \pm 2.6$ versus $-199.3 \pm 2.5$ km/s, flux amplitudes $20.64 \pm 0.37$ and $21.16 \pm 0.39$) and $16.4$ km/s in [O III]$\lambda 5007$ ($-189.3 \pm 4.5$ versus $-205.7 \pm 4.0$ km/s, amplitudes $16.59 \pm 0.39$ and $16.89 \pm 0.46$). Across the $0.3''\times0.5''$ tip region the corrected centroids in the two well-sampled lines describe a coherent transverse shear field of span $70.4$ km/s ([O III]$\lambda 5007$) and $67.3$ km/s (H$\alpha$), with flux-weighted inter-spaxel dispersion $18.9$ and $17.7$ km/s ($[O\ {\rm III}]\lambda 4959$ lies at $\lambda_{\rm obs} = 9738$ Å, just $35$ Å above the $9703$ Å G140M/F100LP blue cutoff where only 2 blue continuum channels survive versus 18 red, and is therefore used for the integrated doublet ratio rather than per-spaxel spatial mapping). This transverse gradient ($x=25\to27$ column means shifting monotonically from $-164.1$ to $-207.1$ km/s in H$\alpha$ and $-160.8$ to $-192.2$ km/s in [O III]$\lambda 5007$) is present in each nod pointing independently before differencing (`WAKEPOS1`: $-159.0\to-209.7$ km/s; `WAKEPOS2`: $-170.2\to-203.0$ km/s in H$\alpha$) and is insensitive to registration systematics: the per-spaxel RMS centroid shift between integer-pixel and sub-pixel WCS registration drops from $70.6$ km/s ([O III]) and $27.7$ km/s (H$\alpha$) in the archive to $3.95$ and $1.88$ km/s in the corrected cubes ($4.31$ and $2.39$ km/s across a $\pm 0.1$–$0.2$ pixel perturbation grid). Along the wake axis, the direct upstream–downstream step test measures $-1.7$ km/s in H$\alpha$ and $+16.3$ km/s in [O III]$\lambda 5007$ — the published $\sim$650 km/s coherent discontinuity is absent in the corrected data by two orders of magnitude. Deconvolving the nominal G140M line-spread function ($\sigma_{\rm LSF} \approx 116$ km/s at H$\alpha$, $127$ km/s at [O III]$\lambda 5007$) from the $0.3''\times0.3''$ aperture profiles ($\sigma_{\rm obs} = 124.0 \pm 1.9$ and $158.1 \pm 3.4$ km/s) gives $\sigma_{\rm int} = 43.8 \pm 5.4$ km/s (stat) for H$\alpha$ — or $\sigma_{\rm int,local} = 40.0 \pm 5.9$ km/s after quadrature removal of the $17.7$ km/s inter-spaxel shear across the aperture, consistent within $1.3\sigma$ with the Keck/LRIS $\sigma = 31 \pm 4$ km/s measurement — and $\sigma_{\rm int} = 94.2 \pm 5.7$ km/s ($92.3$ km/s shear-deconvolved) for [O III]$\lambda 5007$, where the coarser $193.9$ km/s velocity channel width at $0.98\,\mu{\rm m}$ (versus $148.0$ km/s at H$\alpha$) dominates the marginal quadrature subtraction. The kinematic amplitude of the tip region — a bulk line center at $\approx -197$ km/s relative to the host systemic frame, with coherent internal shear of $67$–$70$ km/s and no shock-front step — sits inside the adopted $150$–$280$ km/s sensitivity band rather than at the published step amplitude.

 Two points of reconciliation with the published analysis follow, and both favour the corrected reading. First, the reported kinematic structure is real *as a property of the pre-correction data products*: across-spaxel centroid spans of 230–370 km/s are genuinely measured in the archive-generation cubes, and no reduction of this dataset extant at the time of the published analysis — archive or custom — carries the Build 12.3 across-slice distortion correction, which is a centroid displacement systematic that no noise-cleaning procedure can remove. A measurement of large apparent velocity structure in such products is therefore the expected outcome of careful work on artifact-carrying data, not an error of execution; the corrected re-reduction attributes the structure to the instrument by construction, since the corrections are the only changed ingredient. Second, the fast tip gas itself is confirmed, not refuted: the corrected cubes detect narrow co-spatial [O III]+H$\alpha$ emission at high significance moving at $\approx 200$ km/s blueward of systemic. What the corrected measurement revises is the amplitude and geometry of the motion — a coherent shear flow at the sensitivity-band scale rather than a $\sim 650$ km/s discontinuity — and it is the discontinuity, not the fast gas, on which the shock-front inference rests.

 The direct audit establishes three model-independent facts: the archive products lack the standard artifact corrections; their formal errors underestimate noise by 23–53$\times$; and the tip emission is narrow, co-spatial in two lines, and structurally consistent with the distortion budget rather than demonstrably in excess of it. A symmetric caution applies in the opposite direction: the reduced spans measured here are themselves biased low by the same noise inflation, since faint high-velocity emission away from the brightest knot drops below the elevated noise floor of the uncleaned cubes and escapes the centroid measurement. Neither the published 650 km/s discontinuity nor the reduced 230–370 km/s archive spans are therefore established values; both are properties of artifact-carrying reductions. The corrected re-reduction of Section 3.5 resolves both. The noise inflation collapses to $1.25\times$ ($2.3\times$ in 1D), confirming its artifactual origin — with the archive's unpropagated subtraction of the short two-group imprint exposures identified as a sufficient mechanism. The emission itself is recovered at 53–72$\sigma$ where the archive showed 4.4$\sigma$, with the [O III] doublet ratio at the exact theoretical value 2.98 and all three lines centroided within 2 km/s of one another — internal validations no artifact-driven reduction can produce. The 650 km/s step does not survive: the upstream–downstream test measures $-2$ to $+16$ km/s, and the coherent velocity field of the tip is a $\sim$70 km/s shear superposed on a line center $\approx 200$ km/s blueward of systemic — the sensitivity-band scale, independently concordant with the Keck seeing-integrated width.

## 4. Theoretical Framework: The Soliton/Wake Interpretation

The driver of the RBH-1 wake may include a propagating structure in spacetime itself — explored here as a candidate Temporal Topology soliton/wake.<sup>†</sup> This *would be* a coherent region of altered proper-time rate moving with the compact object (consistent with non-topological soliton solutions; see Kusenko 1997). Universal coupling makes the associated Temporal Shear dynamically active: as the structure traverses a gas cloud, matter experiences the conservative acceleration $\mathbf a_\phi=-c^2\boldsymbol\nabla\ln A$. The proposed distinction from a collisional shock is therefore coherent body-force acceleration rather than force-free refraction.

<sup>†</sup> *Terminology note:* Here, "soliton" refers specifically to a non-topological defect in a scalar field (a Q-ball or oscillon analog) that saturates at a finite density $\rho_T$, distinct from the vacuum singularity solutions of pure General Relativity. Two distinct existence questions should not be conflated: the configuration invoked here is *matter-sourced* — bound to the compact object as its temporal well — so its existence reduces to a forced boundary-value problem, to which self-binding (Derrick-type) obstructions for free field lumps do not apply; the Q-ball/oscillon language is morphological analogy only.

#### Box 4.0: Phenomenological vs. Microphysical Reading

 This section can be read at two levels:

 - *Phenomenological (model-agnostic):* A compact object carrying a coherent proper-time gradient can organize bulk-velocity structure without assigning the full velocity span to random thermal motion. The observational consequences — locally narrow lines, prompt collapse, extreme collimation — follow from the coherence and work integral of the body-force profile.

 - *Microphysical (TEP-specific):* The Temporal Equivalence Principle (TEP) provides one theoretical realization via a bi-metric scalar-tensor theory. Readers who reject TEP may still evaluate the phenomenological model on its empirical merits.

 **Crucial Concept: Permeability.** Unlike a black hole with an event horizon, the configuration is a field profile permeable to matter. Gas flows *through* the potential structure rather than colliding with a hard surface: momentum is transferred coherently by the universal scalar force, with heating controlled by unresolved differential motion and streamline crossing rather than by the bulk centroid span itself.

### Endpoint Transport and Matter Dynamics

In the TEP framework, matter propagates on the canonical $\sigma=1$ causal matter metric (Paper 0, §2.2)

\begin{equation} \label{eq:matter_metric}
\begin{aligned}
\tilde{g}_{\mu\nu} &= -A_{\rm loc}^2\bigl(u_{\rm grav}(\mathbf x)\bigr)\,U_\mu U_\nu + A_{\rm loc}^{-2}\bigl(u_{\rm grav}(\mathbf x)\bigr)\,A_{\rm sp}^2\bigl(u_{\rm drift}(t,\mathbf x)\bigr)\,\Pi_{\mu\nu} \\
&\quad + B_{\rm eff}(\phi,X)\bigl[\nabla_\mu\phi\,\nabla_\nu\phi - (U\cdot\nabla\phi)^2 U_\mu U_\nu\bigr],
\end{aligned}
\end{equation}

with $U_\mu \equiv -\nabla_\mu\theta/\sqrt{-(\nabla\theta)^2}$ the chronometric temporal-flow four-velocity and $\Pi_{\mu\nu} = g_{\mu\nu} + U_\mu U_\nu$ the spatial projector. The first two terms are the canonical $\sigma=1$ reciprocal lapse-and-ruler sector ($M_{\rm lens}/M_{\rm dyn}\equiv 1$); the third is the kinetically dressed disformal coupling, which is set to zero in the present slow-matter and static-lensing analysis — the transport and response calculations below are therefore statements about the $\sigma=1$ chronometric scalar sector. In the local clock projection, $A_{\rm loc}(\phi)=\exp(\beta_A\phi/M_{\rm Pl})$ ($\beta_A=-1$) relates the proper time of a comoving observer to coordinate time:

\begin{equation} \label{eq:proper_time} d\tau = A(\phi) dt, \qquad 1 + z_{\text{metric}} = \frac{1}{A(\phi)} \end{equation}

A conformal profile encountered only in the middle of the photon path contributes no additional open-path shift beyond this endpoint ratio. When comparing an emission region against a galaxy systemic reference $z_{\rm sys}$, the observed spectral offset combines the endpoint clock-rate ratio with the line-of-sight velocity relative to the host: $v_{\rm app}/c \simeq v_{\rm los}/c - \ln(A_{\rm emit}/A_{\rm sys})$. Because the systemic redshift $z = 0.964$ is anchored at the deep potential well of GX's core ($A_{\rm core} < 1$) while the wake tip lies at $r_{\rm 3D} = 70.9$ kpc in the unscreened outer halo, the ambient clock at the tip runs faster than at the host core ($\ln(A_{\rm tip,amb}/A_{\rm core}) = +8.28\times10^{-7}$, a direct endpoint clock blueshift of $-0.25$ km s$^{-1}$ relative to systemic; `results/step_02b_filament_geometry.json`), while the local wake well slows clocks relative to that outer-halo background by $+0.05$–$0.06$ km s$^{-1}$. More importantly for a propagating configuration, the same spatial profile cannot leave universally coupled gas static. Expanding the matter geodesic in the nonrelativistic limit gives

\begin{equation} \label{eq:matter_acceleration} \mathbf a_\phi=-c^2\boldsymbol\nabla\ln A, \qquad \Delta\!\left(\frac{u^2}{2}\right)=-c^2\Delta\ln A , \end{equation}

where $u$ is the gas speed in the rest frame of a quasi-steady field profile. The endpoint and dynamical assignments are therefore separated by their scaling with potential depth: the direct clock shift is linear ($c|\Delta\ln A| \sim 0.05$–$0.25$ km s$^{-1}$ at $|\Delta\ln A| \sim 10^{-7}$), whereas the dynamical matter speed scales as the square root ($c\sqrt{2|\Delta\ln A|} \sim 180$ km s$^{-1}$). Assigning $\Delta v=650$ km s$^{-1}$ to $|\Delta\ln A|\simeq\Delta v/c$ predicts a traversing-matter speed $c\sqrt{2|\Delta\ln A|}\simeq1.97\times10^4$ km s$^{-1}$ and is excluded internally. The consistent branch assigns the hundred-km s$^{-1}$ kinematic offset to coherent matter motion driven by the potential gradient:

\begin{equation} \label{eq:dynamical_depth} |\Delta\ln A|_{\rm dyn}=\frac{|u_{\rm out}^2-u_{\rm in}^2|}{2c^2}=\frac{\bar u\,|\Delta u|}{c^2}\equiv\eta\frac{\Delta v^2}{2c^2}. \end{equation}

The rest-entry normalization has $\eta=1$ and $|\Delta\ln A|=2.35\times10^{-6}$ at the published $\Delta v = 650$ km/s. The required depth scales quadratically with the intrinsic velocity amplitude — a dependence of direct consequence for this paper, since the direct archive audit of Section 3 finds across-spaxel centroid spans of 230–370 km/s at the tip knot and the corrective Level-1b re-reduction (Section 3.5) eliminates the 650 km/s step ($-1.7$ to $+16.3$ km/s), recovering a coherent bulk offset of $v_0 \approx -197$ km/s with a $67$–$70$ km/s internal shear. At an intrinsic velocity scale of 150–280 km/s the required depth falls by a factor of 5–19 below the 650 km/s rest-entry value (`results/step_01_transport_consistency.json`).

#### Why One-Dimensional Bookkeeping Misleads: The Two-Dimensional Resolution

The sign structure is already fixed by the direction of the observed kinematics: the tip dip is negative — gas pulled backward toward the interaction region in the host/CGM frame — which is the infall signature of an *attractive slow-time well* ($A < 1$): ambient gas accelerates as it falls in, reaching profile-frame speeds above the entry value, with instantaneous depth assignments of order $\Delta\ln A \sim -(u_{\rm bottom}^2 - u_{\rm in}^2)/(2c^2) < 0$. A one-dimensional collinear treatment nevertheless fails on a sharper point, and the failure is instructive: across any localized double-sided static potential ($A \to 1$ both ahead of and behind the configuration), profile-frame energy conservation returns every strictly collinear streamline to its entry speed at exit, so the 1D version of the mechanism produces zero permanent velocity change no matter how deep the well. Any permanent organized velocity field therefore requires the transverse structure that only a two-dimensional treatment supplies. (Conversely, mapping the velocity step as a forward push in one dimension returns a positive $\Delta\ln A$ — a repulsive hill — which is the first indication that the standard reading of the step as outwardly driven material sits in tension with the sign of the observed dip.)

The two-dimensional treatment (`results/step_01_transport_consistency.json`, benchmarked on a Gaussian attractive well of depth $\Phi_0 = 4.55\times10^{-6}c^2$ and width $a = 1$ kpc) resolves both. On the leading face, incoming gas falls into the attractive well and is accelerated forward in the profile frame; in the host/CGM frame this appears as a backward pull of order $-230$ to $-360$ km/s across the front half. Off-axis trailing streamlines at impact parameter $b = a$ are laterally focused by an impulse deflection $\Theta \approx 39^{\circ}$ for the full-depth benchmark, exiting with longitudinal velocity $v_x \approx +214$ km/s — the polarity flip of the observed front-to-back kinematic structure, and opposite in sign to the outward-pushing double shock of a wind-driven model (Su & Faucher-Giguère 2026). The front-to-back longitudinal swing in the full-depth benchmark is $\Delta v_x \approx 575$ km/s.

The same calculation exposes the mechanism's internal thermal constraint. Laterally focused streams converging on the trailing axis collide at transverse speed $|v_\perp|$; head-on convergence at the full-depth benchmark value $|v_\perp| \approx 602$ km/s would thermalize at $T_{\rm caustic} \approx 4.9\times10^{6}$ K, reintroducing the cooling bottleneck the mechanism exists to avoid. Keeping the trailing caustic below the cold-gas ceiling $T_{\rm caustic} \lesssim 10^{5}$ K requires $|v_\perp| \lesssim 86$ km/s, i.e. deflection angles $\Theta \lesssim 5^{\circ}$. Two consequences follow. First, in the finite-amplitude benchmark the longitudinal swing tracks transverse convergence nearly one-to-one ($\Delta v_x/v_\perp \simeq 0.95$); in the small-deflection cold branch the same fixed-geometry scaling evaluated at $\Theta_{\rm cold}$ gives $\Delta v_x = 58.7$ km/s. The cold-caustic ceiling therefore caps the organized longitudinal swing at $\Delta v_x \lesssim 60$ km/s for the published pattern speed — far below even the distortion-corrected centroid spans of Section 3. Pure lateral focusing behind a translating attractive well therefore cannot organize the observed kinematics at any velocity scale without re-thermalizing the gas: the ceiling is a constraint on the focusing channel itself, not a parameterization of its success. Second, this constraint does not bind the operative channel established below. In the gravitational-triggering interpretation the wake velocity field is the collapse and shear organization of pre-existing cold gas along the filament, not streams converging on a trailing caustic behind a ballistically driven perturber; no head-on trailing-axis collision occurs because there is no deep translational well focusing one. The caustic analysis thus performs its real service in the logic of the paper: it closes the focusing interpretation quantitatively and independently of the amplitude deficit established in this section, while leaving the triggering channel — in which the velocity amplitude reflects collapse kinematics rather than well depth — as the viable mechanism.

The collapse-kinematics assignment comes with a quantitative budget that constrains it honestly, because gravitational infall speeds are set by the mass enclosed at the collapsing scale. Two scales must be distinguished. At the Jeans-clump scale, free-fall in the enhanced field — $\sim\sqrt{2\tilde G M_{\rm cl}/r_{\rm cl}}$ for a $5\times10^{6}\,M_\odot$ clump over $0.5$ kpc at the tip coupling — reaches only $\sim 50$ km/s, and as a random virial component it contributes to line widths, not coherent centroid offsets; this is the correct scale for the narrow widths actually observed ($31\pm4$ km/s at Keck resolution). The coherent centroid field along the wake belongs to the larger assembly scale, where a precision constraint enters: the scalar response is set by the total local field, so the external EFE-truncated coupling cannot be applied to the internal dynamics of a self-gravitating gas mass — the gas self-screens. For the random virial component this self-screening is quantitatively benign: a self-gravitating mass of several $10^{8}\,M_\odot$ in the deep nonlinear branch obeys the radius-independent ceiling $v_c = (GM a_0)^{1/4} \approx 42$–$47$ km/s (infall moments $\lesssim 60$–$85$ km/s), consistent with the narrow line widths observed. The coherent assembly flow, by contrast, is not self-gravitating in this sense: individual gas elements falling along the filament move as test particles in a potential generated externally — by GX and the wake's own halo — and a test particle cannot self-screen a potential it does not source. The amplitude of that organized infall is set by the depth and gradient of the external enhanced potential along the filament rather than by the gas mass itself; quantifying it requires the solved halo-scale potential and is not a number this paper assigns freely. What can be stated rigorously is the exclusion bound in both directions: internal self-gravitating assembly alone cannot organize a coherent step above $\sim 100$ km/s, and a coherent $650$ km/s step is beyond the gravitational budget of any mass locally available, in this interpretation as in the standard one. The re-reduction of Section 3 therefore discriminates sharply: a distortion-corrected coherent amplitude in the $150$–$280$ km/s band lies in the regime where external-field infall is the only candidate gravitational driver, closing the budget if the external potential is confirmed to supply it, while the full published step, if it survives, falsifies this channel alongside the ballistic one (§7.1).

#### No Scalar Mach-Cone Amplification

One might ask whether a retarded scalar Mach cone could amplify the interaction. In the two-branch kinetic sector the scalar sound speeds are relativistic in every regime — $c_s$ between $\sqrt{1/3}\,c$ and $\sqrt{1/2}\,c$ on the timelike branch, and $c_\perp = c$, $c_\parallel$ up to $\sqrt{3}\,c$ on the spacelike branch — so the scalar Mach number of the perturber is $\mathcal{M}_\phi = v_\bullet/c_s \in [1.8\times10^{-3},\,5.5\times10^{-3}]$, with leading retardation corrections of order $\mathcal{M}_\phi^2 \sim (0.3$–$3)\times10^{-5}$ (`results/step_01_transport_consistency.json`). There is no Mach cone; the interaction is quasi-static and set by the instantaneous field profile.

### The Amplitude Audit: What the Point Source Can and Cannot Do

The central quantitative question is whether the matter-sourced field of a $2\times10^{7}\,M_\odot$ perturber can supply the required potential depth. This paper now answers that question transparently, because the answer determines which physical channel is operative.

The forced spherical boundary-value solution on Paper 0's selected two-branch kinetic sector $P_{,X}=k\sqrt{\xi}+2\xi$ ($k=16.03$, zero free parameters) returns, for the baryonic mass alone, a shear-recovery radius $R_s=\sqrt{GM/g_t}\approx90$ pc and an exterior circular speed $V_{\rm circ}(1\ {\rm kpc}) \approx 25$ km/s. Isolated-integration enhancement factors (3.28$\times$ at 1 kpc, 32.8$\times$ at 10 kpc) are artifacts of unbounded isolated tails: the embedded nonlinear solver (`results/step_05_embedded_bvp.json`) solves the full two-branch problem in the ambient scalar background of the host galaxy and finds the ambient truncation caps the exterior response. Across the entire outward-unscreening trajectory — ambient parameter $u_0$ spanning 0.30 at the screened host core to 0.005 at the deeply unscreened tip — the integrated point-mass depth is $(1.1$–$2.2)\times10^{-8}$, between 0.45% and 0.93% of the rest-entry ballistic requirement at the published 650 km/s step. The corresponding direct ballistic impulse on passing gas is below 1 km/s. The regulator sensitivity is null inside the computational box, and the orientation-mean solver response passes both regression harnesses (isolated-limit analytic ratio $1.005\pm0.001$). Two structural properties of the configuration matter for everything that follows. First, the interior amplitude sector is not free: it saturates at the corpus quartic equilibrium $\varphi_{\min}(\rho_T)\simeq6.9\times10^{-9}$ on the operative Cassini-compatible branch (Paper 6, Appendix C), so the well depth is bounded microphysically rather than tuned. Second, because the halo relaxes on its light-crossing time $R_s/c\approx300$ yr — four orders of magnitude faster than the $\sim$Myr gas-transit time — the moving object adiabatically carries its well: no metastability timescale is required of the configuration, and the encounter is quasi-steady in the profile frame at every instant of the wake's formation.

 **The point-sourced ballistic channel is therefore falsified as the driver of a 650 km/s step.** The scope of this verdict is exact: it applies to a bare baryonic point mass sourcing the purely conformal two-branch sector. It does not extend to a self-consistently sourced macroscopic field configuration whose scalar charge is decoupled from the baryonic mass, nor to the disformal coupling $B(\phi)\nabla_\mu\phi\nabla_\nu\phi$ of the master matter metric, which is set to zero in this analysis; whether either extension modifies the moving-perturber response is an open calculation, not an assumption. If the full published velocity discontinuity survives the calibration-clean re-reduction of Section 3, no matter-sourced configuration of a $2\times10^{7}\,M_\odot$ object within the canonical scalar sector can have produced it ballistically — and the interpretation would require either a decoupled macroscopic field configuration or abandonment. If the intrinsic step instead settles in the 150–280 km/s distortion-corrected band, the required depth falls by 5–19$\times$ but the point-source deficit remains order-of-magnitude, and the operative channel must be the one quantified next: gravitational triggering of collapse in pre-existing cold gas, not bulk acceleration of swept-up circumgalactic material.

This conclusion converges with the conservation-law audit of Section 2 from the opposite direction: the standard literature's own baryon accounting independently requires the wake gas to be pre-existing cold material rather than swept-up ambient CGM, because the intercepted ambient mass falls short of the stellar mass by a factor of four or more. Both audits therefore point at the same gas supply — cold, filamentary, and present before the perturber arrived.

### Outward Unscreening Along the GX Trajectory

The external-field environment is dominated by the host galaxy GX, and it is here that the theory makes a positive structural prediction rather than a post-hoc fit. GX ($M_\ast \approx 7\times10^{9}\,M_\odot$) contributes a baryonic acceleration falling from $g_{\rm bar} \approx 9.7\times10^{-10}$ m s$^{-2}$ $\approx 2.9\,g_t$ at $r = 1$ kpc — the screened/transition regime — to $g_{\rm bar} \approx 1.9\times10^{-13}$ m s$^{-2}$ $\approx 5.7\times10^{-4}\,g_t$ at the deprojected tip radius $r_{\rm 3D} = 70.9$ kpc, deep in the unscreened low-gradient regime, where the two-branch response to GX's field reaches $y_{\rm GX} = 12.4$ (`results/step_02_soliton_existence.json`). This is the same dimensionless response variable throughout: $\tilde G/G = 1 + 2\beta_A^2 y$ with $\beta_A = -1$ ($\beta_A^2 = 1$), so $y = 12.4$ at the tip corresponds to a coupling of $25.9\times$ Newtonian — the linear-onset EFE-truncated value of Section 4's Jeans analysis — while the $y_{\rm far}$ series below is the distinct embedded self-field response of the perturber, not a different normalization. The embedded nonlinear response of the perturber's scalar field amplifies outward along the same trajectory: the far-field response parameter rises from $y_{\rm far} = 0.217$ at the screened core through $0.440$ at $u_0 = 0.15$ and $1.39$ at $u_0 = 0.045$ to $2.77$ at the deeply unscreened tip — a factor of 12.8 of outward amplification (`results/step_05_embedded_bvp.json`).

This is the exact inverse of the ram-pressure scaling of a hydrodynamic bow shock, whose driving pressure $\rho_{\rm CGM}(r)\,v_\bullet^2$ weakens by orders of magnitude as the halo density falls toward the virial radius. The standard model therefore predicts the interaction should fade outward, while the Temporal Shear reading predicts it should strengthen outward — and the observed wake is brightest and sharpest at its outermost tip, at the virial edge of GX where the circumgalactic density is lowest. The external-field effect must be applied consistently: the Jeans enhancement quantified below operates in the low-gradient outer-halo environment the wake actually inhabits — not inside the high-gradient front itself, where the total local field is deep in the screened branch and the enhancement is suppressed.

### Gravitational Triggering: The Modified Jeans Mass in the Outer Halo

In the TEP framework, the collapse criterion is modified through the effective inter-particle force: in Einstein-frame bookkeeping the scalar charge contributes an additional attractive acceleration, $\tilde{G} = G(1 + \alpha_{\rm eff}^2)$, with the environment-dependent screened charge $\alpha_{\rm eff}$. In any nonlinear $P(X)$ kinetic sector, however, the screening response is set by the *total* local gravitational field — not by a condensing clump's internal self-gravity alone. This external-field effect is decisive in the present context: across the wake trajectory, GX's own baryonic acceleration exceeds the self-gravity of a fiducial cold clump ($R = 0.5$ kpc, $n = 10^{-3}$ cm$^{-3}$) by a factor of $19$ at the 70.9 kpc tip, rising to $10^{3}$–$10^{4}$ further inward. The enhancement operating on outer-halo gas is therefore the external-field-truncated value $y_{\rm EFE}(r) = y_{\rm tb}(g_{\rm GX}(r))$, evaluated on the host's acceleration profile rather than on the clump's internal field (`results/step_07_efe_jeans.json`).

Because $g_{\rm GX}$ declines as $r^{-2}$ while the two-branch response strengthens as the field weakens, the effective coupling grows monotonically outward along the very trajectory the wake inhabits:

 - at $r = 2$ kpc: $g_{\rm GX}/g_{\rm self} \approx 2.4\times10^{4}$, $\tilde{G}/G \approx 1.7\times$ — the inner halo is effectively Newtonian;

 - at $r = 30$ kpc: $\tilde{G}/G \approx 11.5\times$;

 - at $r = 62$ kpc: $\tilde{G}/G \approx 22.7\times$;

 - at the $r = 70.9$ kpc tip: $\tilde{G}/G \approx 25.9\times$ — a $15\times$ outward amplification of the coupling from the inner halo to the virial edge.

The collapse consequences are quantified for the dense interior of a pre-existing cold filament ($n \sim 1$ cm$^{-3}$, $T \sim 10^{4}$ K), the environment in which star-forming fragments actually condense, using the standard dispersion-relation Jeans mass $M_J = (\pi^{5/2}/6)\,c_s^3 / (\tilde{G}^{3/2}\rho^{1/2})$ (`results/step_07_efe_jeans.json`). The Newtonian Jeans mass there is $M_J \simeq 9.0\times10^{7}\,M_\odot$, roughly an order of magnitude above the characteristic $\sim 10^{6}$–$10^{7}\,M_\odot$ knot mass scale inferred from the wake's $\sim 2\text{--}3\times10^{8}\,M_\odot$ total stellar mass distributed across sub-kpc star-forming knots (no direct individual clump-mass spectrum is yet measured in the public catalog). The external-field-truncated linear-onset enhancement ($\delta\rho/\rho \ll 1$, pure $g_{\rm GX}$) reduces the fragmentation threshold to $\tilde{M}_J \approx 6.8\times10^{5}\,M_\odot$ at the tip, while solving the nonlinear total-field closure $g_{\rm tot}(r) = \sqrt{g_{\rm GX}(r)^2 + g_{\rm self}(R_J)^2}$ self-consistently with finite clump self-gravity at radius $R_J = \lambda_J/2$ gives $\tilde{M}_J \approx 8.2\times10^{6}\,M_\odot$ ($\lambda_J = 0.77$ kpc) at the tip versus a negligible inner-halo reduction ($\tilde{M}_J \approx 4.1\times10^{7}\,M_\odot$, $\lambda_J = 1.31$ kpc at $2$ kpc) — bracketing the observed $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot band from initial linear instability through nonlinear self-gravitating saturation. An isolated-clump control suite (`results/jeans_analysis.json`) confirms that the action-derived additive force law $\tilde{G}/G = 1 + 2y_{\rm tb}$ recovers the bare-coupling limit $\tilde{G}/G = 3$ at $y_{\rm tb} = 1$ (with exact low-gradient asymptote $y_{\rm tb} \to \sqrt{a_0/(4 g_N)}$) and yields a nearly density-independent self-consistent fragmentation scale across five decades in density, while showing explicitly that GX's external field dominates clump self-gravity throughout the outer halo so that the embedded EFE profile is the physically operative closure. The radial ordering is the physical content of the prediction: collapse becomes *easier* toward the outer tip, precisely inverting the ram-pressure scaling of a hydrodynamic wake — whose driving pressure $\rho_{\rm CGM}(r)\,v_\bullet^2$ fades by orders of magnitude over the same baseline — and matching the observed structure in which the wake is brightest and sharpest at its outermost extremity.

This dependence is load-bearing rather than decorative: without the enhanced coupling, the pre-existing cold gas explains nothing on its own. A Newtonian cold filament at these radii is gravitationally sterile. At the filament-interior density the Newtonian Jeans mass is $9.0\times10^{7}\,M_\odot$ with a Jeans length $\lambda_J \approx 1.7$ kpc — too massive and too stiff to fragment into the observed sub-kpc knots; at the diffuse circumgalactic density the Newtonian Jeans length is $30$ kpc, excluding condensation altogether. A cold streamer left to Newtonian gravity at the virial edge of GX therefore persists as smooth, invisible, starless gas — consistent with the fact that GX's halo is not already lined with star-forming filaments. What changes in the two-branch sector is precisely the collapse threshold: the enhanced outer-halo coupling compresses the Jeans length to $0.19$–$0.77$ kpc and the Jeans mass to $6.8\times10^{5}$–$8.2\times10^{6}\,M_\odot$ (from linear onset to self-consistent clump saturation) at the outer tip, converting an otherwise stable filament into a chain of collapsing sub-kpc knots — preferentially at large radius, where the enhancement is strongest and where the observed wake is brightest. The enhanced gravity is not an optional ornament on an already-sufficient cold-gas picture; it is the specific ingredient that determines whether any stars form at all.

![EFE-truncated outward unscreening](site/figures/figure_04_efe_unscreening.png)

 Figure 4: Outward Unscreening Along GX's Trajectory. (a) The external-field-truncated two-branch coupling $\tilde{G}_{\rm EFE}/G$ grows monotonically from $1.7\times$ at 2 kpc to $25.9\times$ at the 70.9 kpc tip (`step_07`), while the ram pressure of a hydrodynamic wake fades steeply over the same baseline — opposite-sign radial scalings. (b) The filament-interior Jeans mass falls from the Newtonian $9.0\times10^{7}\,M_\odot$ into the $\sim 10^{6}$–$10^{7}\,M_\odot$ knot-fragmentation scale precisely at the large radii where the wake is brightest; Newtonian gravity never enters that scale at any radius.

**Caveats.** The derivation assumes the sound speed is set externally (CMB floor plus radiation field) rather than by local shock thermodynamics; it is a quasi-static weak-field linearization whose nonlinear completion is the embedded solver quoted above; and the enhancement applies only where the total local gradient — GX plus configuration — sits on the low-gradient branch, which is the downstream wake and outer halo rather than the front itself.

### Predicting Line Widths (The Discriminator)

The key distinction lies in the second moment of the line distribution. In a thermal shock, the velocity jump comes from chaotic thermalization: for $v \sim 1000$ km/s the thermal width is $\sigma \sim 100$ km/s, and even multiphase variants must hide a substantial hot-phase contribution. In a metric shock, the velocity structure is an ordered bulk-flow gradient: the local centroid changes with position while the width of each element stays narrow,

\begin{equation} \label{eq:line_width} \sigma_{\text{obs}}^2 = \sigma_{\text{th,cold}}^2 + \sigma_{\text{grad}}^2 + \sigma_{\text{inst}}^2 . \end{equation}

The Keck/LRIS measurement $\sigma = 31\pm4$ km/s at the tip — obtained at seeing of 0.7–1.0 arcsec, integrating the entire 0.1 arcsec JWST apex region — is itself a quantitative bound on the flux-weighted intrinsic velocity swing of the cold tip gas, independent of the IFU calibration questions raised in Section 3. A coherent shear field with rms depth non-uniformity below $\sim 0.1$ across the beam satisfies this bound trivially; a 10$^7$ K shocked flow cannot.

### The Temporal Scale $R_T$: A Secondary Consistency Check

The coincidence $R_T \approx 1.3\,R_S$ between the terrestrial-calibrated temporal scale for $M = 2\times10^{7}\,M_\odot$ and the Schwarzschild radius is assigned secondary status for three reasons: it sits $\sim 8.6$ orders of magnitude below the resolved scale ($\xi \approx 4\times10^{8}$ in $R_{\rm trans} = \xi R_T$); it falls within the unharmonized GNSS calibration scatter ($0.59$–$1.45\,R_S$); and it inherits the literature's inferred perturber mass, which is itself model-dependent — GX's measured velocity dispersion implies $M_{\rm BH}\text{–}\sigma \approx 1.6\times10^{6}\,M_\odot$ on the Kormendy & Ho relation. Because $R_T/R_S \propto M^{-2/3}$, the lower mass shifts the ratio upward to $\sim 7\,R_S$: the specific $1.3\,R_S$ crossover coincidence dissolves, but the object moves deeper into the horizonless soliton regime ($R_T > R_S$) and further from the compactness crossover, so the mass uncertainty does not threaten the interior-structure assignment either way. The mass-independence of the theory's operative predictions — the outward-unscreening sign, the Jeans clump band, the cold line widths — does not depend on it.

The translational speed $v_{\bullet} = 954$ km s$^{-1}$ is adopted throughout as the literature's frame speed, setting the wake age $t_{\rm wake} \sim 70$ Myr and encounter geometry. It is not an independent measurement: no proper motion exists at $z = 0.964$, and the value is itself inferred from the same wake kinematics the data audit places in question. Because the quantities that scale with it — the trailing-collision temperature $T_{\rm caustic} \propto v_{\bullet}^2\Theta^2$ among them — soften quadratically if the frame speed is revised downward alongside a distortion-corrected velocity step, adopting 954 km/s is the conservative choice for every constraint derived in this section; $\Delta v$ constrains the scalar profile's integrated dynamical depth. The next section develops the quantitative forward model, including the consistent two-branch bookkeeping of the scalar stress-energy and lensing.

## 5. Quantitative Predictions: Testing the Dynamical Metric Shock

The metric-shock hypothesis proposes that the observed velocity structure is coherent matter motion organized by a spatial gradient in the local chronometric lapse $A_{\rm loc}(\phi)=\exp(\beta_A\phi/M_{\rm Pl})$ ($\beta_A=-1$), which relates the canonical $\sigma=1$ matter metric to the gravitational metric via Eq. (\ref{eq:matter_metric}) ($B_{\rm eff}=0$ limit for this analysis, where $\Phi_{\rm lens}\equiv\Phi_{\rm dyn}$). This section derives the required field parameters and checks for internal consistency, with all bookkeeping evaluated on the same two-branch kinetic sector used for the field solution itself.

Screening in TEP is represented at the theory level by the environmental operator
$S_\Sigma(\mathcal{E})$.
Quantities such as
$\rho_T$,
$R_T(M)$,
$S_\oplus(r)$,
compactness $\Phi/c^2$,
local stellar density,
geometric coherence length,
and channel-specific response coefficients
are domain-specific projections of $\mathcal{E}$,
not independent screening mechanisms
and not interchangeable universal thresholds.
Each is an observational transfer model
that parameterizes the same underlying operator
in a regime-appropriate form.

A distinction is maintained throughout between geometry and amplitude. The geometric scales are fixed *a priori* by the scalar sector, while the magnitude of the coherent kinematic structure depends on the intrinsic velocity amplitude — which is itself under direct audit (Section 3) — and is therefore treated as an empirical constraint rather than an independent free fit. The amplitude audit of Section 4 has already established the central structural fact: the point-sourced ballistic channel cannot supply the required depth at any published velocity normalization, so the forward model below is a model of *gravitational triggering in pre-existing cold gas*, with bulk kinematic organization where the shear is coherent.

### Table 2: Model Inputs vs. Predictions

| Parameter | Type | Source | Value/Role |
| --- | --- | --- | --- |
| **Characteristic Density** ($\rho_T$) | **Fixed Input** | TEP-UCD (Paper 6) | $\approx 20$ g/cm³ (derived from GNSS). Sets core saturation scale. |
| **Baryonic Mass** ($M$) | Observation (model-dependent) | van Dokkum et al. (2026) | $\sim 2 \times 10^7 M_\odot$ inferred; GX $M_{\rm BH}\text{–}\sigma$ implies $\sim 1.6\times10^{6}\,M_\odot$ (§2). |
| **Shear-recovery scale** ($R_s$) | **Prediction** | Two-branch forced BVP | $R_s = \sqrt{GM/g_t} \approx 90$ pc for the baryonic mass; zero free parameters (`step_02`). |
| **Velocity structure** ($\Delta v$) | Constraint (under audit) | Observation; §3 | Published 650 km/s; direct-audit spans 230–370 km/s, with an adopted distortion-corrected sensitivity band of 150–280 km/s over which all normalizations are tabulated. Depth scales as $(\Delta v)^2$. |
| **Line Width** ($\sigma$) | **Prediction** | Soliton Physics | Locally narrow ($\ll \Delta v$) where Temporal Shear is coherent; Keck/LRIS $\sigma = 31\pm4$ km/s is the seeing-integrated bound. |
| **Outward amplification** | **Prediction** | Embedded solver (step_05) | The embedded perturber response strengthens outward by 12.8$\times$ ($y_{\rm far}=0.217\rightarrow2.77$); the GX external-field-truncated coupling rises by 15.3$\times$ ($1.7\rightarrow25.9$) — the inverse of ram-pressure fading. |
| **Jeans clump band** | **Prediction** | Two-branch low-gradient sector | Filament-interior Jeans mass falls from $4.1\times10^{7}\,M_\odot$ at 2 kpc to $6.8\times10^{5}\,M_\odot$ (linear onset) and $8.2\times10^{6}\,M_\odot$ ($\lambda_J = 0.77$ kpc, self-consistent total field $g_{\rm GX}\oplus g_{\rm self}$) at the 70.9 kpc tip (Newtonian value $9.0\times10^{7}\,M_\odot$, sterile), matching the $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot-fragmentation scale in the outer halo; zero free parameters. |

#### Box 5.0: Origin of the Characteristic Density ($\rho_T \approx 20$ g/cm³)

 The value $\rho_T \approx 20$ g/cm³ is not a free parameter tuned for
 RBH-1. It is derived in the companion paper
 *Temporal Topology Saturation Scale* (Smawfield 2025g) strictly from an
 analysis of terrestrial atomic clocks, independent of any astrophysical
 data: TEP posits that atomic clock rates show distance-dependent correlations
 (Global Time Echoes) not predicted by GR, and 25 years of GNSS
 clock data map the characteristic decoherence length to a universal density scale $\rho_T$.

 *Calibration status:* propagating the measured product-level
 calibration ensemble ($\lambda_T \approx 1,900$–$4,500$ km across
 the CODE/IGS/ESA pooled and held-out MGEX products) returns $\rho_T \approx 15$–$221$ g/cm³.
 The crossover coincidence $R_T \approx 1.3\,R_S$ is assigned secondary status as a consistency note (§4): it falls inside this calibration scatter and inherits the model-dependent perturber mass.

### Transport-Consistent Depth and the Velocity-Amplitude Dependence

The transport analysis of Section 4 fixes the dynamical depth as a function of the intrinsic velocity step:

 \begin{equation} \label{eq:log_a} |\Delta\ln A|_{\rm dyn}=\frac{|u_{\rm out}^2-u_{\rm in}^2|}{2c^2}
 =\eta\frac{\Delta v^2}{2c^2}=2.350\times10^{-6}\,\eta \times \left(\frac{\Delta v}{650\ {\rm km/s}}\right)^2 . \end{equation}

At the published 650 km/s step and rest-entry normalization ($\eta = 1$), the depth is $2.35\times10^{-6}$; the full collinear pattern-speed benchmark gives $\eta = 1.94$ and $4.55\times10^{-6}$. At the distortion-corrected velocities indicated by the direct data audit (150–280 km/s; Section 3), the same expression returns $(1.3$–$4.4)\times10^{-7}$ — a factor of 5–19 shallower. Across 1 kpc the rest-entry normalization gives $|\nabla\ln A|=7.62\times10^{-26}$ m$^{-1}$ and $|a_\phi|=6.85\times10^{-9}$ m s$^{-2}$ at the full step, scaling down proportionally. The point-source amplitude audit of Section 4 applies at every normalization: the embedded two-branch solution supplies $(1.1$–$2.2)\times10^{-8}$, so the bulk-acceleration channel is excluded at 0.45–0.93% of the requirement even before the velocity correction, and the operative physics is the gravitational triggering channel.

Supply-side closure in the observed filament geometry. The wake mass is not a point source but an extended filament; solving the two-branch response for the realistic superposition — the compact $2\times10^{7}\,M_\odot$ perturber core plus the observed $4\times10^{8}\,M_\odot$ total baryonic wake (stars plus gas, compared with $\sim 2\times10^{8}\,M_\odot$ in stars alone) distributed along the 62 kpc trail, with nonlinear two-branch screening evaluated directly on the joint total local field $g_{\rm core} + g_{\rm wake}$ — supplies depths of $(1.72$–$1.93)\times10^{-7}$ across uniform, triangular, exponential, and discrete-knot ($50$–$75\%$ clumped) profiles. Under the rest-entry work integral these depths imply coherent transport speeds of $176$–$186$ km/s: closing the 150 km/s band end with margin (ratio $1.38$–$1.54$), supplying $0.78$–$0.87$ of the depth at 200 km/s ($0.59$–$0.66$ at 230 km/s), and failing at the published 650 km/s step (ratio $0.07$–$0.08$) — the exact discriminating structure required by the consistency framing, with zero free parameters. Whereas the spherical point-mass surrogate concentrates all wake mass at the origin and is therefore an optimistic upper limit, the distributed core-plus-filament calculation is the realistic geometric baseline. Confronting this zero-parameter supply band with the calibration-clean re-reduction of Section 3.5 reveals direct quantitative concordance: across the $3\times5$ spaxel tip region, the flux-weighted mean centroid is $-185.1$ km/s in [O III]$\lambda 5007$, $-183.8$ km/s in [O III]$\lambda 4959$, and $-188.0$ km/s in H$\alpha$ (with aperture-summed Gaussian line centers at $-196.3$ to $-198.3$ km/s, internal shear span $67$–$70$ km/s, and an absent upstream–downstream step of $-1.7$ to $+16$ km/s). To verify that evaluating two-branch screening on the 1-D algebraic sum $g_{\rm core} + g_{\rm wake}$ (which already suppresses joint depth to $0.829\times$ the unscreened linear sum of separate solves) accurately captures the full 2-D nonlinear elliptic PDE, the validated embedded nonlinear boundary-value solver of Section 4 is solved on combined core-plus-filament source distributions in both point-overlap and distributed-line geometries, yielding a 2-D joint-to-linear ratio of $0.766$ at the realistic inner-kpc filament-to-core mass ratio $Q_{\rm fil}/Q_{\rm core} = 0.3$ ($0.754$ at $Q_{\rm fil}/Q_{\rm core} = 1.0$). Applying only the residual 2-D-versus-1-D geometric refinement ($\sqrt{0.766/0.829} = 0.961$, avoiding double-counting the nonlinear sub-additivity already included in the jointly screened $176$–$186$ km/s profile) places the 2-D BVP-refined zero-parameter supply band at $169.2$–$178.5$ km/s. This zero-parameter supply closes $91.4\%$–$96.4\%$ ($95.1\%$–$100.3\%$ in 1-D joint geometry) of the measured $-185.1$ km/s flux-weighted tip offset and $85.9\%$–$90.6\%$ of the $-197$ km/s aperture-summed Gaussian center, carries the negative (infall-directed) sign required by an attractive slow-time well, and exhibits smooth interior shear rather than a discontinuous shock jump. Any remaining few-percent margin lies well within the conservatism of the observed stellar-plus-gas source census, which excludes any gathered circumgalactic envelope.

### Lensing on the Consistent Two-Branch Sector

All lensing quantities below are evaluated on the same two-branch kinetic sector that supplies the dynamics, so that the stress-energy bookkeeping and the field configuration are mutually consistent. Two branches must be distinguished.

*Point/compact-source branch.* For light passing the wake boundary ($b \sim 1$ kpc), the compact baryonic deflection for $M \approx 2\times10^{7}\,M_\odot$ is $\theta_{\rm lens} \sim 4GM/(c^2 b) \approx 0.8$ milliarcseconds — far below HST resolution, consistent with non-detection. The embedded scalar point-source response is likewise shallow and spatially extended at the depths it can actually reach; it therefore predicts no compact strong-lensing feature in the HST field.

*Macroscopic-configuration branch.* If the depth is carried by a kpc-scale temporal-field configuration decoupled from the point mass, lensing cannot be assessed by converting the dynamical depth into a compact Newtonian mass alone. Under the canonical $\sigma=1$ reciprocal light-cone metric ($\Phi_{\rm lens}\equiv\Phi_{\rm dyn}$, $M_{\rm lens}/M_{\rm dyn}\equiv 1$; Paper 0), optical refraction carries the full dynamical scalar-potential weight, while convergence and shear are governed by the solved two-dimensional temporal profile (whereas the KiDS-excluded $\sigma=0$ lapse-only diagnostic carried half the dynamical scalar weight). The point-mass-equivalent audit is therefore a scale comparison rather than a distributed-profile prediction. For the distortion-corrected velocity band 150–280 km/s, the depth-equivalent mass scale is $M_{\rm eff} \sim (2.6$–$9.1)\times10^{9}\,M_\odot$; a compact point-like realization would have Einstein-radius scales $\theta_E \approx 0.074''$–$0.137''$ on canonical $\sigma=1$ ($0.052''$–$0.097''$ on the $\sigma=0$ diagnostic). At the full 650 km/s rest-entry depth ($M_{\rm eff} \approx 4.9\times10^{10}\,M_\odot$), the corresponding $\sigma=1$ scale is $\theta_E \approx 0.319''$ ($0.226''$ on $\sigma=0$), exceeding the angular scale of a 1 kpc core ($\approx 0.125''$). A compact mass-like realization of the deep potential is therefore lensing-constrained and cannot be declared sub-critical a priori. A smooth distributed configuration remains open where explicit ray-tracing of its solved filamentary temporal profile keeps the predicted convergence and shear consistent with the Cycle 30 HST field, and the operative distributed triggering channel requires no compact mass concentration.

#### The Lensing Discriminator

 This remains a sharp test against a particulate halo interpretation. A *compact* particulate mass $M_{\rm app}\simeq4.9\times10^{10}\,M_\odot$ inside 1 kpc would produce strong lensing and is excluded by the HST field. A diffuse particulate halo is not excluded by lensing but reintroduces the missing-matter problem the scalar sector exists to avoid. The scalar point-source triggering branch requires no compact mass concentration. For a macroscopic temporal-field branch, the lensing prediction must come from explicit ray-tracing of the solved profile rather than from the effective-mass substitution alone. Deep weak-shear mapping of the field can tighten this further: any detection of a compact convergence peak at the wake position constrains mass-like realizations and the macroscopic deep-well branch, while its absence is the expectation of the operative point-source triggering channel.

### Gas–Star Kinematic Relation

Under the dynamical metric-shock interpretation the velocity structure is real bulk motion. Universal coupling predicts the same local acceleration for gas and collisionless tracers at the same spacetime point, while hydrodynamic drag acts directly only on the gas. Newly formed stars should therefore inherit the local gas centroid at formation:

 \begin{equation} \label{eq:stellar_velocity} \Delta v_\star(x_{\rm form}) \simeq
 \Delta v_{\rm gas}(x_{\rm form}),\qquad
 \Delta\!\left(\frac{v^2}{2}\right)=-c^2\Delta\ln A . \end{equation}

The decisive observable is the gas–star velocity relation along the wake: a universal metric force predicts a composition-independent acceleration law and a formation-epoch imprint in the stars, whereas ram pressure and turbulent entrainment permit systematic gas–star slip. Spatially resolved absorption and emission spectroscopy can test this relation directly.

### Screening and Parameter Consistency

The scalar field profile is governed by continuous Temporal Topology, where the local field gradient (Temporal Shear) is suppressed in deep density wells. Unlike traditional chameleon mechanisms that invoke discrete thin-shell boundaries, TEP screening operates through continuous field-gradient flattening, with the screening ratio scaling as

 \begin{equation} \label{eq:screening_factor} \frac{\tilde{G}(r)}{G} = 1 + 2\beta_A^2\,y_{\rm tb}\!\left(\frac{g_{\rm tot}(r)}{g_t}\right), \qquad S_A(\bar\rho) = \min\!\left[1,\,\left(\frac{\bar\rho}{\rho_T}\right)^{1/3}\right], \end{equation}

separating the two-branch kinetic gradient suppression $y_{\rm tb}(g_{\rm tot}/g_t)$ of the outer halo from the potential-sector compact saturation ratio $S(\bar\rho)=(\bar\rho/\rho_T)^{1/3}$ of Paper 6. The amplitude audit of Section 4 supersedes any linear-response bookkeeping: the operational ratio $\alpha_{\rm RBH,eff}\equiv |\Delta\ln A| / [GM/(R_{\rm trans}c^2)]$ compares required dynamical depth to the bare baryonic potential rather than re-defining the bare coupling $\beta_A = -1$. At compact-object densities (white dwarfs, neutron stars), $g_{\rm tot}\gg g_t$ and $\bar\rho \gg \rho_T$ jointly suppress Temporal Shear well below precision GR limits; in the diffuse outer halo of GX ($g_{\rm tot}\ll g_t$), the two-branch kinetic sector supplies the outward-unscreening collapse trigger and $169$–$186$ km/s filamentary infall organization.

#### Box 5.1: Gravitational Triggering vs. Particulate Halo Mass

 A Newtonian potential for $M = 2\times10^{7}\,M_\odot$ at $R = 1$ kpc yields $\Phi/c^2 \sim 10^{-9}$, far smaller than even the distortion-corrected dynamical depth. Closing that gap by an ad-hoc "phantom halo" effective mass $M_{\rm eff} \sim 4.9\times10^{10}\eta\,M_\odot$ would be a linear-response rescaling, not a derivation from the field equations. The amplitude audit of Section 4 removes the need for any such device: the bulk kinematic discontinuity is *not* asserted to be driven ballistically by the perturber's field at all. What the field must supply is (i) a seeding compression impulse into pre-existing cold gas, (ii) coherent shear organization of the velocity field along the well walls, and (iii) the unscreened outer-halo gravitational environment in which collapse proceeds. Where a macroscopic kpc-scale configuration is entertained for the kinematic organization, it is not assumed to be lensing-sub-critical; it must survive the explicit profile ray-tracing constraint defined above rather than be treated as a point-mass-equivalent halo.

 **Observationally:** the prediction is a wake whose kinematic coherence and star formation strengthen toward the outer halo — the outward-unscreening inversion — rather than a compact object carrying a galaxy-scale mass. This is the sharpest structural separation from both the particulate-halo and the standard shock readings.

#### Consistency Check

 The transport-consistent framework now produces, on a single kinetic sector throughout:

 - Velocity organization: polarity-flipped front-to-back structure from the double-sided attractive well (§4), with depth scaling as $(\Delta v)^2$ and the amplitude explicitly conditional on the Section 3 audit

 - Ballistic point-source channel: transparently excluded at 0.45–0.93% of requirement across all ambient conditions — the mechanism is gravitational triggering, not bulk acceleration

 - Lensing: no compact convergence peak is required in the operative triggering channel; any macroscopic deep-well branch is constrained by HST ray-tracing tests

 - Jeans collapse and filamentary speed closure: filament-interior Jeans mass falls from $4.1\times10^{7}\,M_\odot$ at 2 kpc to $6.8\times10^{5}\,M_\odot$ (linear onset) and $8.2\times10^{6}\,M_\odot$ ($\lambda_J=0.77$ kpc, self-consistent total field) at the tip against a sterile Newtonian $9.0\times10^{7}\,M_\odot$, while the 2-D BVP-refined core-plus-filament supply ($169.2$–$178.5$ km/s; $176$–$186$ km/s 1-D joint) closes $91$–$96\%$ of the $-185.1$ km/s tip offset with zero free parameters

 - Outward amplification: 12.8$\times$ along the GX trajectory, inverse of ram-pressure fading

 The interpretation remains falsifiable via the calibration-clean velocity amplitude, lensing shear mapping, stellar spectroscopy, and coronal-line/X-ray/radio limits.

## 6. Confrontation with Data: The Candidate Interpretation

 With both baselines audited, the candidate metric-shock interpretation is confronted with the observables. Six independent tests discriminate between thermal shock and metric shock; the X-ray and radio constraints are treated as discriminants rather than afterthoughts.

### 6.1 The Line Width Test

 In a single-phase thermal shock with the [O III]-emitting gas predominantly at $T \sim 10^{7}$ K, thermal Doppler motion broadens lines to $\sigma_{\rm th} \approx 80$–$85$ km/s. Higher-resolution Keck/LRIS spectroscopy of the tip knot yields $\sigma = 31\pm4$ km/s after instrumental correction (van Dokkum et al. 2026, Appendix C) — 3$\times$ below the hot-phase scale. Executing the real-data LSF-convolved line-profile pipeline directly on the Step 06 nod-difference JWST NIRSpec tip spectra (`scripts/extract_oiii_profile.py` and `scripts/analyze_line_profiles.py --data`; `results/line_profile_real_jwst_halpha.json` and `line_profile_real_jwst_oiii.json`) quantifies both lines without synthetic stand-ins. In the 71.7$\sigma$ H$\alpha$ profile ($\sigma_{\rm LSF} = 116$ km/s, 148 km/s velocity channels), a single LSF-convolved Gaussian yields $v_0 = -196.0 \pm 1.8$ km/s and deconvolved intrinsic dispersion $\sigma_{\rm int} = 40.0 \pm 6.1$ km/s ($\chi^2/{\rm dof} = 22.86/17 = 1.34$), consistent within $1.3\sigma$ with the Keck/LRIS width even before subtracting the $17.7$ km/s inter-spaxel shear across the $0.3''$ aperture; adding a fixed $\sigma_{\rm broad,int} = 90$ km/s thermal wing returns zero best-fit broad amplitude ($f_{\rm broad} = 0.00$, $\Delta{\rm BIC} = +3.04$ favouring single-component) and a profile-likelihood 95% CL upper limit of $f_{\rm broad} < 0.27$ with free narrow core ($f_{\rm broad} < 0.23$ when anchored to the Keck 31 km/s core). In [O III]$\lambda 5007$ (53.4$\sigma$, $\sigma_{\rm LSF} = 127$ km/s, 194 km/s channels), single-component is likewise favoured by $\Delta{\rm BIC} = +3.23$ ($v_0 = -198.0 \pm 3.0$ km/s), while the coarser $0.98\,\mu{\rm m}$ velocity sampling renders [O III] alone LSF-limited for separating a 90 km/s wing ($f_{\rm broad,95} = 1.00$). A sharper broad-wing decomposition below the 23–27% JWST H$\alpha$ ceiling requires the reduced higher-resolution Keck/LRIS spectrum.

 The narrow tip line width ($31\pm4$ km/s in Keck/LRIS; $40.0\pm6.1$ km/s deconvolved in the 71.7$\sigma$ JWST H$\alpha$ tip profile, with broad-wing flux fraction $f_{\rm broad} < 0.27$ at 95% CL and $\Delta{\rm BIC} = +3.04$ favouring a single cold component) is in tension with a single-phase thermal shock and consistent with coherent shear; sub-20% broad-wing sensitivity awaits the reduced higher-resolution LRIS spectrum.

### 6.2 The Wake Collimation Test

 Thermal shocks generate turbulence via Kelvin–Helmholtz instabilities at the wake boundary. Over the 70 Myr wake lifetime, characteristic growth timescales $\tau_{\rm KH} \sim 3$ Myr imply $\sim 22$ e-folding times of boundary disruption. Instead, HST WFC3/UVIS imaging reveals a wake radius $R_{\rm wake} \approx 0.7$ kpc maintained over $L = 62$ kpc — the 50:1 aspect ratio described by the discovery team as strikingly narrow. In the metric-shock interpretation a smooth body force seeds no transverse mixing layer, and the pre-existing-filament geometry required by the baryon audit is itself an elongated initial condition: the collimation constraint weakens further for any model in which the gas was a cold filament before the perturber arrived, because the initial aspect ratio is no longer the perturber's responsibility.

### 6.3 The Stellar Age Gradient Test

 In a thermal shock, star formation is delayed by the cooling time — now $t_{\rm cool} \sim 10^{3}$–$10^{4}$ Myr at literature parameters (Section 1), vastly exceeding the wake age, so the entire wake is the delay zone. van Dokkum et al. (2023) reported continuum colors consistent with monotonically increasing age away from the tip, but Cycle 30 HST F200LP–F350LP colors are in tension with simple monotonic aging (Montes et al. 2024), and the confirmation paper revised several early inferences. The age structure is therefore treated as weak evidence in either direction: what is robust is the presence of young stars at the tip itself, which any cooling-delay model struggles to place there.

### 6.4 The Ionization Diagnostic, Re-examined

 The MAPPINGS V fits require a preshock temperature $T_{\rm pre} \sim 10^{5.6}$ K, forty times standard CGM conditions and six times GX's virial temperature at the tip radius. The correct observations are structural: (i) at the literature's own density and metallicity, the MAPPINGS-class cooling column at $v_s = 465$–954 km/s is 6–104 kpc against a $\sim$1.2 kpc nose, so the complete shock models applied to the tip are physically truncated — the fitted preshock temperature is an artifact of forcing an equilibrium grid onto an incomplete shock (Jin & Raymond 2025; Alarie & Drissen 2019); (ii) collisionless shocks at these Mach numbers do not equilibrate electrons and ions on the relevant scales ($T_e \ll T_i$), violating the equilibration assumption hard-coded into the fits; and (iii) at $Z \approx 0.2\,Z_\odot$ the H II region locus itself shifts on the BPT diagram, degenerating shock versus photoionization assignments (Sánchez Almeida et al. 2026). The anomalous preshock temperature is not a measurement to be explained but a fitting artifact to be dissolved.

### 6.5 The Star-Formation Efficiency Problem

 Section 2.2 quantifies the standard model's efficiency requirement exactly: 393% at the 4 kpc limb and 2,796% at the 1.5 kpc tip. In the metric-shock interpretation the resolution is structural rather than parametric: the gas is pre-existing cold filament material (independently required by the standard model's own baryon failure), and the unscreened outer-halo Jeans enhancement compresses the collapse threshold into the $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot-fragmentation scale. No conversion efficiency of swept-up ambient gas is involved because essentially no ambient gas needs to be swept up.

### 6.6 X-ray and Radio Constraints

 An archival 60 ks Chandra observation covering the RBH-1 field already exists and yields no detection at the tip or along the wake (van Dokkum et al. 2023; Islam et al. 2026). This is a substantive constraint, not a missing observation: it bounds any accretion-powered engine (Section 2.5), bounds the inverse-Compton and bremsstrahlung output of a hot shocked phase, and is consistent with the cold metric-shock reading in which no $10^{7}$ K plasma is ever produced. Deep radio-continuum imaging is the sharpest near-term discriminant: a shocked or ballistically surfed plasma produces synchrotron relic emission along the wake, while a cold shear-organized flow does not. The archival non-detection elevates deep 1.4 GHz radio-continuum imaging to a primary falsification channel.

### 6.7 Summary of Empirical Tests

| Observable | Thermal Prediction | Metric Prediction | Observed Value | Implication |
| --- | --- | --- | --- | --- |
| Line width ($\sigma$) | ~80 km/s (hot) | ~30 km/s (cold) | 31 ± 4 km/s (Keck); $\sigma_{\rm int} = 44 \pm 5$ km/s ($40$ km/s shear-deconvolved) in corrected IFU H$\alpha$ | Favors cold coherent shear; broad-wing test on LRIS profile pending |
| Tip velocity step | Shock jump in thermal reading | Bulk offset + smooth shear in metric reading | 650 km/s published; 230–370 km/s archive spans; corrected re-reduction (§3.5): $-1.7$ to $+16.3$ km/s step, $v_0 \approx -197$ km/s bulk offset, 67–70 km/s shear | 650 km/s step absent in corrected data; coherent amplitude sits in 150–280 km/s sensitivity band |
| Wake Aspect Ratio | ~10:1 (broadened) | ~50:1 (collimated; filament initial condition) | 50:1 | Inconsistent with turbulent broadening |
| Star formation timing | Delayed beyond wake age | Immediate (pre-existing cold gas) | Immediate at tip | Tension with cooling-delay requirement |
| Preshock temperature | ~$10^{5.6}$ K fitted | No hot phase required | Fitting artifact of truncated shock grids | Dissolved rather than explained |
| Baryon budget | 400–2,800% efficiency required | Pre-existing cold filament; no sweep-up needed | $2\times10^{8}\,M_\odot$ of stars along wake | Standard model violates conservation; metric reading does not require it |
| X-ray emission | Hot-phase continuum expected | None (no hot phase) | Non-detection in archival 60 ks Chandra | Consistent with cold interpretation |
| Radio relic emission | Synchrotron wake relic expected | None (cold shear) | Untested — deep 1.4 GHz imaging needed | Primary near-term discriminant |

#### Composite Thermal-Shock Models: Status After the Audit

 The composite rescues — magnetic draping for collimation, turbulent mixing for cooling, non-equilibrium ionization for line ratios — were already dynamically antagonistic (draping suppresses the mixing the cooling requires). The conservation audit deepens their difficulty: every composite variant still needs the gas to be swept up, heated, and cooled on scales the braking, baryon, power, and cooling-length audits exclude, and the Kaul & Oh hydrodynamic analysis concedes the point by seeding cold gas by hand. The empirical control systems — Stephan's Quintet (Appleton et al. 2006) and the Taffy bridge (Condon et al. 1993), shocked intergalactic gas that is X-ray bright and radio-synchrotron loud, and the runaway candidates 3C 186 (Chiaberge et al. 2017), the Infinity Galaxy (van Dokkum et al. 2025), and the Cosmic Owl (Li et al. 2025), compact X-ray- or radio-detected engines — contrast with RBH-1 on exactly the channels where the metric-shock reading predicts silence. The metric-shock interpretation remains the single-mechanism account, now constrained to its honest domain: gravitational triggering in pre-existing cold gas, coherent shear organization of modest intrinsic velocities, and falsifiable silence in the X-ray and radio bands.

## 7. Falsification Criteria

The candidate interpretation is falsifiable on multiple independent channels, several of which are executable with existing or near-term data. This section states them in order of decisiveness, with the velocity-amplitude channel first because it gates every quantitative normalization in the paper.

### 7.1 The Calibration-Clean Velocity Amplitude (Primary, Executed)

The re-reduction of the public JWST/NIRSpec dataset with the full artifact-correction chain (Section 3.5) is the highest-leverage falsification measurement for both the standard model and the candidate interpretation. Its verdict metrics were fixed prior to execution as follows, and the test has now been executed:

 - If the corrected tip step survives near the published $\sim$650 km/s, then (a) the standard model's conservation failures of Section 2 stand unsoftened, and (b) the point-sourced metric-shock channel is falsified outright (Section 4), leaving only a decoupled macroscopic-configuration branch or abandonment of the interpretation for this object.

 - If the corrected step settles in the 150–280 km/s distortion-corrected band, the required potential depth falls 5–19$\times$, the triggering-channel interpretation — already required because the cold-caustic ceiling closes the focusing channel at every observed velocity scale (Section 4) — becomes quantitatively comfortable, and the literature's kinematic inference chain — including the mass, the shock velocities, and the momentum budget — must be re-derived from the corrected kinematics.

 - Either outcome is decisive, which is the property a falsification channel should have.

The outcome (Section 3.5): the corrected noise ratio collapses to $1.25\times$ (cubes) and $2.3\times$ (1D spectra) from the archive's 23–53$\times$, confirming the artifactual origin of the archive noise properties — with the archive's unpropagated subtraction of the short two-group imprint exposures identified as a sufficient mechanism. The emission is recovered at 53$\sigma$ ([O III]$\lambda 5007$) and 72$\sigma$ (H$\alpha$), with the [O III] doublet ratio at the exact theoretical value 2.98, all three lines centroided within 2 km/s, and the two independent nod pointings reproducing the centroid to $5$–$16$ km/s — internal validations no artifact-dominated reduction can produce. The published $\sim$650 km/s coherent step does not survive corrected reduction: the direct upstream–downstream test measures $-1.7$ km/s in H$\alpha$ and $+16.3$ km/s in [O III]$\lambda 5007$, while the coherent tip velocity field consists of a $\approx -197$ km/s bulk line-center offset relative to the host systemic frame superposed with a $67$–$70$ km/s transverse shear ($18$–$19$ km/s flux-weighted dispersion). Physically, these two observables distinguish the competing mechanisms directly: a sharp intra-tip upstream–downstream discontinuity is the shock-front observable of the standard hydrodynamic reading, whereas in the coherent-transport and gravitational-triggering reading (Section 4) pre-existing cold gas accelerates smoothly in the external enhanced potential without an internal shock jump, so the operative TEP observable is the bulk line-center offset relative to systemic ($v_0 \approx -197$ km/s) together with the smooth internal shear — which lands squarely inside the $150$–$280$ km/s sensitivity band. The first pre-specified branch is therefore excluded: the point-sourced metric-shock channel is not falsified by a surviving full-strength step, the required potential depth stands at its reduced sensitivity-band normalization, and the literature's kinematic inference chain — including the mass, the shock velocities, and the momentum budget — inherits the requirement of re-derivation from the corrected kinematics.

### 7.2 Spectroscopic Falsifiers

 - **Thermal line widths:** if the near-tip [O III] or H$\alpha$ component carries $\sigma \gtrsim 80$ km/s at high S/N, or a broad wing containing a non-negligible flux fraction, the cold-flow interpretation fails. The published $\sigma = 31\pm4$ km/s and the spectrally unresolved IFU emission currently point the other way; the reduced Keck/LRIS profile is the decisive input.

 - **Coronal lines and X-ray temperature:** strong [Fe X]/[Fe XIV] emission or a hot collisionally-ionized continuum consistent with $T \sim 10^{7}$ K dominating the emission measure excludes a predominantly cold shear flow.

 - **Gas–star universality:** the universal-force reading requires newly formed stars to inherit the local gas centroid at formation; systematic gas–star slip identifies hydrodynamic forcing instead.

### 7.3 X-ray and Radio Constraints

The archival 60 ks Chandra coverage of the RBH-1 field already returns a non-detection (Section 6.6), consistent with the cold interpretation and constraining any hot-phase emission measure. A detection of extended wake X-ray emission at $L_X \sim 10^{41}$–$10^{42}$ erg/s in deeper observations would falsify the predominantly cold model. The sharpest near-term addition is deep 1.4 GHz radio continuum imaging: ballistic surfing acceleration (Ha & Stasiewicz 2026) of relativistic electrons in a shocked wake produces an edge-brightened synchrotron relic along the trajectory, while a cold shear-organized flow is radio-quiet. Existing runaway-candidate engines (3C 186, Chiaberge et al. 2017; the Infinity Galaxy, van Dokkum et al. 2025; the Cosmic Owl, Li et al. 2025) and shocked intergalactic control systems (Stephan's Quintet, Appleton et al. 2006; the Taffy bridge, Condon et al. 1993) are radio/X-ray detected; silence in RBH-1 on both channels is a structural prediction of the cold interpretation rather than an accident of missing data.

### 7.4 Lensing

Weak-shear mapping of the field can tighten the lensing bound of Section 5: any compact convergence peak at the wake position constrains mass-like realizations and any macroscopic deep-well branch, while the operative point-source triggering channel predicts no such feature in current imaging — itself a consistency check against particulate-halo alternatives, which would lens strongly at the required effective masses.

### 7.5 Wake Morphology and Chronometry

 - **Collimation:** wake broadening toward $\lesssim 10:1$ at large distance indicates turbulent mixing and excludes the laminar metric reading.

 - **Chronometry:** stellar ages along the wake should track perturber passage time; populations significantly older than local passage favor a pre-existing tidal feature over any interaction-driven model.

 - **Outward amplification:** the outward-unscreening prediction of Section 4 is itself falsifiable — if deeper data show the interaction strength, kinematic coherence, or star-formation intensity *fading* outward along the wake as ram-pressure scaling requires, the structural signature of the Temporal-Shear reading is absent.

### 7.6 The $R_T$ Scaling Check (Secondary Status)

The crossover coincidence $R_T \approx 1.3\,R_S$ at the nominal GNSS-calibrated density $\rho_T \approx 20$ g/cm³ and inferred mass $2\times10^{7}\,M_\odot$ is retained as a secondary consistency note, for the reasons stated in Section 4: the scale lies $\sim 8.6$ orders of magnitude below resolution, and the ratio inherits the literature's model-dependent mass. The calibration input is the measured GNSS product-level ensemble: propagating each product's decoherence length $\lambda_T$ through $\rho_T = 3M_\oplus/(4\pi\lambda_T^3)$ and $R_T$:

| Calibration product | $\lambda_T$ (km) | $\rho_T$ (g/cm³) | $R_T$ (km) | $R_T/R_S$ | $M_\times$ ($M_\odot$) |
| --- | --- | --- | --- | --- | --- |
| CODE pooled (Paper 1) | 4,549 | 15.1 | $8.6\times10^7$ | 1.45 | $3.5\times10^7$ |
| IGS pooled (Paper 1) | 3,764 | 26.7 | $7.1\times10^7$ | 1.20 | $2.6\times10^7$ |
| ESA pooled (Paper 1) | 3,328 | 38.7 | $6.3\times10^7$ | 1.06 | $2.2\times10^7$ |
| Paper 33 (TEP-PPP) | 4,200 | 19.2 | $7.9\times10^7$ | 1.34 | $3.1\times10^7$ |
| Paper 14 multi-GNSS, raw | 1,862 | 221 | $3.5\times10^7$ | 0.59 | $9.1\times10^6$ |

Here $M_\times(\rho_T) = c^3\sqrt{3/(32\pi G^3\rho_T)}$ is the crossover mass at which $R_T = R_S$. The raw MGEX row is a unit-prefactor sensitivity calculation, not an independent measurement of $R_T$ with the same response function as the full-band products. MGEX's 8-hour Welch estimator (5-minute sampling, `nperseg = 96`) has fundamental frequency $\Delta f = 34.72\,\mu{\rm Hz}$ and omits the $10$–$30\,\mu{\rm Hz}$ bands. The valid comparison is therefore forward: evaluated on the identical $[34.72, 500]\,\mu{\rm Hz}$ grid, Paper 1's CODE, IGS, and ESA sub-band profiles predict $1{,}762$–$1{,}956$, $1{,}842$–$2{,}016$, and $1{,}845$–$1{,}905$ km respectively over the stated PSD-weight scan $\alpha \in [1.5,2.0]$, all within $1.38\sigma$ of the observed $1{,}862 \pm 112$ km (Paper 0, Step 08). At $\alpha=1.75$ the corresponding predictions are $1{,}864.3$, $1{,}932.4$, and $1{,}873.2$ km. No reverse rescaling is needed to establish this consistency. The previously quoted $3{,}536$ km reverse estimate is retired: its constant $1.90\times$ factor came from heterogeneous, unpaired mode means, while Paper 6's own injection response is scale-dependent ($1.30\times$, $1.49\times$, and $1.78\times$ at injected scales of $2{,}000$, $3{,}000$, and $4{,}200$ km). A unique full-band-equivalent MGEX scale would require inversion of a scale-dependent joint passband-plus-ISB forward response with its uncertainty. Accordingly, the raw ensemble's straddle is not itself a falsification: the four full-band calibration products give $R_T/R_S \in [1.06,1.45]$, and MGEX is consistent with those products in the non-circular forward comparison.

The mass dependence cuts in the theory's favor rather than against it. Because $R_T/R_S \propto M^{-2/3}$, adopting GX's lower $M_{\rm BH}\text{–}\sigma$ mass ($1.6\times10^{6}\,M_\odot$) in place of the literature's dynamical mass raises the ratio by a factor of $\sim 5$ to $R_T/R_S \sim 7$ — moving the object deeper into the horizonless soliton regime, far inside the mass boundary $M_\times$ at which the interpretation would fail. What the lower mass dissolves is the numerical coincidence with $1.3\,R_S$ specifically, not the consistency of the regime itself; the check is therefore secondary not because it is threatened, but because its calibration lies eight orders of magnitude below direct resolution.

#### Summary of Logic

 **Inputs:** public JWST/HST/Keck data; literature parameters adopted only as the standard model's own claims, not as constraints.

 **Audit:** the standard model fails six conservation-level tests; the archive IFU products lack artifact corrections and show artifact-scale kinematic structure.

 **Candidate:** cold metric-shear triggering in pre-existing gas — outwardly unscreened, lensing-quiet in the operative channel, X-ray/radio quiet.

 **Verdict executed:** the calibration-clean IFU re-reduction (§3.5, §7.1) collapses the archive noise inflation to $1.25\times$, eliminates the published $\sim$650 km/s step ($-1.7$ to $+16.3$ km/s), and places the coherent tip velocity offset at $v_0 \approx -197$ km/s with $67$–$70$ km/s internal shear.

 **Verdicts pending:** the reduced Keck/LRIS line profile (§7.2) and deep radio continuum (§7.3). Each is decisive in at least one direction.

## 8. Discussion

### Observational Context

The confirmation of RBH-1 provides a rare observational laboratory for testing the interaction of a compact perturber with the circumgalactic medium. What the two-sided audit of this paper adds to that laboratory is a change of epistemic baseline: the standard interpretation's published parameter values are model-dependent products of an analysis chain that violates its own conservation laws, and the primary kinematic observable is an artifact-scale feature in the public archive whose published $\sim$650 km/s step disappears under the calibration-clean re-reduction of Section 3.5 ($-1.7$ to $+16.3$ km/s upstream–downstream step, $v_0 \approx -197$ km/s bulk offset, $67$–$70$ km/s coherent shear). Neither statement is a claim that the standard picture is wrong in outline — a fast compact object plausibly did traverse the GX field — but both statements remove the premises on which the original interpretive tension was constructed.

### The Convergent Gas-Supply Argument

The strongest single thread in the analysis is the convergence of two independent audits on the same physical picture. The standard model's baryon accounting fails because the wake cannot have been manufactured from swept-up circumgalactic gas; the TEP point-source amplitude audit fails because the perturber's field cannot have ballistically accelerated swept-up gas either. Both therefore require what the hydrodynamic prerequisite studies independently concede: the wake gas was cold, filamentary, and present before the perturber arrived. The physical question is thereby reframed from "what heated and organized the wake" to "what triggered collapse and organized the modest observed kinematics in pre-existing cold gas" — a reframing in which the cooling bottleneck never arises, the narrow lines are native rather than paradoxical, and the remaining velocity organization is a second-order effect rather than a first-order mystery.

### Resolution via Temporal Shear

In the metric-shock interpretation, the Temporal Shear supplies the conservative acceleration $\mathbf a_\phi=-c^2\boldsymbol\nabla\ln A$ on that pre-existing gas, with three quantitative signatures: the outward-unscreening inversion (the interaction strengthens as GX's acceleration falls toward the virial edge, inverting ram-pressure scaling); the two-branch Jeans compression into the $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot-fragmentation scale with zero free parameters; and the double-sided-well polarity structure of the organized velocity field. The interpretation is specific in its mechanism: it claims no bulk acceleration of the full published step, no hot phase, no lensing-detectable mass concentration, and no X-ray or radio emission — a list of non-observables that is itself the sharpest discriminant from every competing picture.

### Alternative Morphologies

The edge-on-galaxy morphology proposed by Sánchez Almeida et al. (2023) remains a live alternative and is in some respects convergent with the pre-existing-material picture: if the feature is a thin galaxy or filament in projection, no perturber-driven gas supply is needed at all, and the kinematic structure is internal. The discriminating observables are the compact apex knot, the front-to-back polarity organization, and the chronometry of the stellar populations. The metric-shock reading differs from a passive filament in predicting organized shear kinematics and triggered collapse localized along the perturber's specific trajectory, including the outward-amplified response at the virial edge.

### Broader Context

The characteristic density $\rho_T \approx 20$ g/cm³ used in the consistency checks is calibrated on terrestrial GNSS clocks and organizes phenomena across many orders of magnitude in mass within the wider corpus. The RBH-1 analysis is deliberately constructed so that none of its load-bearing results depend on that calibration's ultimate resolution: the conservation audit stands on arithmetic, the data audit on the archive products themselves, and the outward-unscreening and Jeans-band predictions on the two-branch scalar sector evaluated in GX's measured gravitational environment. Within the broader TEP program, RBH-1 is a concrete astrophysical case of temporal structure organizing cold gas on galactic scales; independently of that program, the audits of Sections 2 and 3 stand on arithmetic and archive data alone.

## 9. Conclusion

#### Summary

This paper has audited both sides of the RBH-1 question. The standard shocked-wake interpretation fails six independent conservation-level tests evaluated on its own published inputs: exact momentum conservation stalls the perturber within 1–2 kpc at any realistic star-formation efficiency; the intercepted baryon budget falls short of the wake stellar mass by factors of 4–28; the tip line luminosity exceeds the mechanical power supply by an order of magnitude or more; the kinematic inference chain contains a reference-frame error shifting the solution to $v_\bullet \approx 1,334$ km/s; the host virial structure excludes the assumed hot corona at the tip radius; and the wind-driven alternative is fuel-starved by two orders of magnitude. The direct audit of the public JWST dataset — the first independent examination of the archive products — finds the artifact-correction steps skipped in processing, formal noise underestimated by 23–53$\times$, and the tip emission spectrally unresolved with across-spaxel centroid spans comparable to the documented across-slice distortion budget and a factor of three below the published discontinuity.

The candidate Temporal Topology interpretation is correspondingly reframed. The point-sourced ballistic channel is transparently excluded — the embedded two-branch field of a $2\times10^{7}\,M_\odot$ perturber reaches less than one percent of the depth required at the published 650 km/s normalization, and even after the quadratic depth reduction at the distortion-corrected amplitudes its supply remains only a minority of the ballistic requirement — and what remains is a specific, narrow, falsifiable mechanism: gravitational triggering of collapse in pre-existing cold filamentary gas, with coherent shear organization of the modest intrinsic velocity field, outward-strengthening response along the GX trajectory (the inverse of ram-pressure fading), Jeans compression into the $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot-fragmentation scale with zero free parameters, no compact lensing signature in the operative channel, and silence in the X-ray and radio bands. Because the required potential depth scales as the square of the intrinsic step while the focusing channel is closed by the cold-caustic ceiling at every observed velocity scale, the mechanism operates through collapse triggering rather than stream convergence — a channel whose requirements ease, rather than tighten, at the reduced velocity amplitudes the calibration audit favors.

The first decisive measurement has been executed. The calibration-clean re-reduction of the public IFU dataset collapses the empirical-to-formal noise ratio from 23–53$\times$ to unity order, recovers the tip emission at 53–72$\sigma$ with exact doublet-ratio and tri-line centroid validation, and the published $\sim$650 km/s coherent step does not survive: the upstream–downstream test measures $-2$ to $+16$ km/s, with the coherent tip kinematics a $\sim$70 km/s shear superposed on a line center $\approx 200$ km/s blueward of systemic. The falsification branch that would have closed the point-sourced interpretation is therefore excluded, and the velocity amplitude on which every quantitative normalization depends stands at its sensitivity-band scale — while the literature's kinematic inference chain inherits the requirement of re-derivation from corrected kinematics. The remaining decisive measurements are identified. The reduced Keck/LRIS line profile decides the broad-wing question. Deep radio continuum imaging decides the relic question. Each channel is decisive in at least one direction, for the standard model and the candidate interpretation alike — which is what falsifiability means.

## References

Alarie, A., & Drissen, L. 2019, *MNRAS*, 484, 5141 (incomplete-shock structure of radiative shocks)

Appleton, P. N., et al. 2006, *ApJ*, 639, L51 (DOI: 10.1086/502646; shocked intergalactic gas in Stephan's Quintet)

Beck, T. 2025, *JWST Technical Memo JWST-STScI-009029*, "Evidence for Problems in the JWST NIRSpec IFU Calibration Distortion Model" (NIRSpec IFU across-slice distortion of compact sources)

Campanelli, M., Lousto, C. O., Zlochower, Y., & Merritt, D. 2007, *Phys. Rev. Lett.* (arXiv:gr-qc/0702133)

Chiaberge, M., et al. 2017, *A&A*, 600, A57 (DOI: 10.1051/0004-6361/201629522; 3C 186 as a gravitational-wave recoiling black hole candidate)

Condon, J. J., Helou, G., Sanders, D. B., & Soifer, B. T. 1993, *AJ*, 105, 1730 (DOI: 10.1086/116549; the Taffy bridge synchrotron emission)

Dopita, M. A., & Sutherland, R. S. 2003, *Astrophysics of the Diffuse Universe* (Springer; DOI: 10.1007/978-3-662-05866-4)

Draine, B. T., & Salpeter, E. E. 1979, *ApJ*, 231, 77 (DOI: 10.1086/157165)

George, A. V., Das, H. K., & Gronke, M. 2025, *RNAAS*, 9, 256 (arXiv:2507.20962; survival of high-overdensity cold gas in a turbulent multiphase medium)

Gronke, M., & Oh, S. P. 2018, *MNRAS*, 480, L111 (arXiv:1806.02728)

Gronke, M., & Oh, S. P. 2020, *MNRAS*, 492, 1970 (DOI: 10.1093/mnras/stz3332; arXiv:1907.04771)

Ha, J.-H., & Stasiewicz, K. 2026, (arXiv:2602.12647; ballistic surfing acceleration of relativistic electrons in galaxy-cluster shocks)

Islam, T., Venumadhav, T., & Wadekar, D. 2026, *Phys. Rev. Lett.*, 137, 031404 (arXiv:2601.18986; gravitational-wave recoil progenitor reconstruction of the RBH-1 binary merger)

Ji, S., Oh, S. P., & McCourt, M. 2019, *MNRAS*, 487, 737 (DOI: 10.1093/mnras/stz1248; arXiv:1809.09101)

Jin, Y., & Raymond, J. C. 2025, *ApJ* (arXiv:2507.03225; Dialogue Concerning the Two Shock Codes — incomplete-shock cooling columns in MAPPINGS-class models)

Kaul, I., & Oh, S. P. 2026, *MNRAS* (arXiv:2604.13155; hydrodynamic prerequisites for wake star formation)

Kormendy, J., & Ho, L. C. 2013, *ARA&A*, 51, 511 (DOI: 10.1146/annurev-astro-082708-101811)

Kusenko, A. 1997, *Phys. Lett. B*, 404, 285 (arXiv:hep-th/9704073)

Li, M., Emonts, B. H. C., Cai, Z., et al. 2025, (arXiv:2506.10058; the Cosmic Owl twin collisional ring galaxies)

Montes, M., Sánchez Almeida, J., & Trujillo, I. 2024, *RNAAS*, 8, 150 (arXiv:2406.00102; deep Cycle 30 HST imaging in tension with the shocked-wake scenario)

Reines, A. E., & Volonteri, M. 2015, *ApJ*, 813, 82 (DOI: 10.1088/0004-637X/813/2/82)

Sánchez Almeida, J., Montes, M., & Trujillo, I. 2023, *A&A* (DOI: 10.1051/0004-6361/202346430; arXiv:2304.12344)

Smawfield, M. L. (2025a). *Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed*. Preprint (Jakarta). Zenodo. DOI: [10.5281/zenodo.16921911](https://doi.org/10.5281/zenodo.16921911) (Paper 0)

Smawfield, M. L. (2025b). *Global Time Echoes: Distance-Structured Correlations in GNSS Clocks*. Preprint (Jaipur). Zenodo. DOI: [10.5281/zenodo.17127229](https://doi.org/10.5281/zenodo.17127229) (Paper 1)

Smawfield, M. L. (2025c). *Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products*. Preprint (Cairo). Zenodo. DOI: [10.5281/zenodo.17517141](https://doi.org/10.5281/zenodo.17517141) (Paper 2)

Smawfield, M. L. (2025d). *Global Time Echoes: Raw RINEX Consistency Test*. Preprint (Kathmandu). Zenodo. DOI: [10.5281/zenodo.17860166](https://doi.org/10.5281/zenodo.17860166) (Paper 3)

Smawfield, M. L. (2025e). *Temporal-Spatial Coupling in Gravitational Lensing: A Reinterpretation of Dark Matter Observations*. Preprint (Tortola). Zenodo. DOI: [10.5281/zenodo.17982540](https://doi.org/10.5281/zenodo.17982540) (Paper 4)

Smawfield, M. L. (2025f). *Global Time Echoes: Empirical Synthesis*. Preprint (Singapore). Zenodo. DOI: [10.5281/zenodo.18004832](https://doi.org/10.5281/zenodo.18004832) (Paper 5)

Smawfield, M. L. (2025g). *Temporal Topology Saturation Scale: Cross-Scale Consistency of ρ_T*. Preprint (New Delhi). Zenodo. DOI: [10.5281/zenodo.18064365](https://doi.org/10.5281/zenodo.18064365) (Paper 6)

Smawfield, M. L. (2025h). *The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate*. Preprint v0.7 (Blantyre; first published December 2025, updated 27 December 2026). Zenodo. DOI: [10.5281/zenodo.18059250](https://doi.org/10.5281/zenodo.18059250) (Paper 7 — this work)

Smawfield, M. L. (2025i). *Global Time Echoes: Optical-Domain Consistency Test via Satellite Laser Ranging*. Preprint (Mombasa). Zenodo. DOI: [10.5281/zenodo.18064581](https://doi.org/10.5281/zenodo.18064581) (Paper 8)

Smawfield, M. L. (2025j). *What Do Precision Tests of General Relativity Actually Measure?*. Preprint (Istanbul). Zenodo. DOI: [10.5281/zenodo.18109760](https://doi.org/10.5281/zenodo.18109760) (Paper 9)

Smawfield, M. L. (2026a). *Temporal Equivalence Principle: Suppressed Density Scaling in Globular Cluster Pulsars*. Preprint (Caracas). Zenodo. DOI: [10.5281/zenodo.18165798](https://doi.org/10.5281/zenodo.18165798) (Paper 10)

Smawfield, M. L. (2026b). *The Cepheid Bias: Resolving the Hubble Tension*. Preprint (Kingston upon Hull). Zenodo. DOI: [10.5281/zenodo.18209702](https://doi.org/10.5281/zenodo.18209702) (Paper 11)

Smawfield, M. L. (2026c). *Temporal Equivalence Principle: A Unified Resolution to the JWST High-Redshift Anomalies*. Preprint (Kos). Zenodo. DOI: [10.5281/zenodo.19000827](https://doi.org/10.5281/zenodo.19000827) (Paper 12)

Smawfield, M. L. (2026d). *Temporal Equivalence Principle: Temporal Shear Recovery in Gaia DR3 Wide Binaries*. Preprint (Kilifi). Zenodo. DOI: [10.5281/zenodo.19102061](https://doi.org/10.5281/zenodo.19102061) (Paper 13)

Su, K.-Y., & Faucher-Giguère, C.-A. 2026, (arXiv:2611.21738; wind-driven double-shock model for RBH-1)

Sutherland, R. S., & Dopita, M. A. 1993, *ApJS*, 88, 253 (DOI: 10.1086/191823)

Sutherland, R. S., & Dopita, M. A. 2017, *ApJS*, 229, 34 (DOI: 10.3847/1538-4365/aa6541)

Sánchez Almeida, J., Montes, M., & Trujillo, I. 2026, *RNAAS*, 10, 44 (arXiv:2602.10682; emission-line diagnostics of the RBH-1 wake at low metallicity)

van Dokkum, P., Brammer, G., Baggen, J. F. W., et al. 2025, *ApJ Lett.* (arXiv:2506.15618; the Infinity Galaxy)

van Dokkum, P., et al. 2023, *ApJ Lett.*, 946, L50 (arXiv:2302.04888)

van Dokkum, P., et al. 2026, *ApJ Lett.*, JWST Confirmation of a Runaway Supermassive Black Hole via its Supersonic Bow Shock (arXiv:2512.04166v2)

## Contact Information

 Author: Matthew Lukin Smawfield

 Affiliation: Independent Researcher

 Email: [matthew@mlsmawfield.com](mailto:matthew@mlsmawfield.com)

 ORCID: [0009-0003-8219-3159](https://orcid.org/0009-0003-8219-3159)

 GitHub: [github.com/matthewsmawfield](https://github.com/matthewsmawfield)

 License: This work is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

 Version: v0.7 (Blantyre) · Last updated: 27 December 2026

## Appendix A: Related Applications

Prospective tests of the universal scaling and compact-object phenomenology in systems beyond RBH-1 — including EHT polarimetry of horizonless-core signatures, high-redshift JWST kinematic anomalies, strong-lensing time-delay cosmography, and magnetar timing boundaries — are developed in the companion papers of this series (Papers 12, 14, 19, and 28) and are not reproduced here, in order to keep the present analysis focused on the RBH-1 system itself.

## Data Availability & Reproducibility

 This work follows open-science practices. Every numerical claim is generated deterministically from
 explicitly cited published measurements, stated theory inputs, or the direct analysis of the public
 MAST archive dataset (10.17909/8d8q-r813) included in this work. Diagrammatic figures are labelled as
 schematics and are not used as measurements; quantitative values cited in the text trace to JSON outputs
 in `results/` generated by the registered pipeline steps below. Reproduction of the published
 Keck/LRIS line fit remains contingent on release of its reduced spectrum.

### Repository & Code

 **GitHub Repository:** [github.com/matthewsmawfield/TEP-RBH](https://github.com/matthewsmawfield/TEP-RBH)

 The repository contains deterministic, version-controlled consistency calculations for the RBH-1 candidate
 interpretation, together with figure-generation and optional public-archive retrieval utilities.

#### Repository Structure

```

TEP-RBH/
├── results/                         # Analysis outputs and figures
├── scripts/
│   ├── steps/                     # Registered manuscript calculations
│   │   ├── step_01_transport_consistency.py
│   │   ├── step_02_soliton_existence.py
│   │   ├── step_02b_filament_geometry.py
│   │   ├── step_03_literature_conservation_audit.py
│   │   ├── step_03_transport_budget_audit.py
│   │   ├── step_04_mast_ifu_audit.py
│   │   ├── step_05_embedded_bvp.py
│   │   ├── step_06_mast_rereduce.py
│   │   └── step_07_efe_jeans.py
│   ├── analysis_checks/           # Physics validation scripts
│   │   ├── cooling_calculation.py
│   │   ├── jeans_analysis.py
│   │   ├── soliton_scale_check.py
│   │   └── stress_energy_check.py
│   ├── figures/                   # Figure generation
│   │   ├── 01_observation_schematic.py
│   │   ├── 02_sensitivity.py
│   │   ├── 03_efe_unscreening.py
│   │   ├── 04_conservation_audit.py
│   │   └── [legacy diagnostic scripts]
│   ├── site/
│   │   └── figures/               # Site-specific figure outputs
│   └── utils/                     # Shared utilities
│       ├── compress_pdf.py
│       ├── logger.py
│       └── process_pdf.py
├── site/
│   └── components/                # HTML manuscript source
└── requirements.txt                 # Python dependencies

```

### Data Provenance

| Data Source | Provider | Access Method | Download Size | Reference |
| --- | --- | --- | --- | --- |
| RBH-1 resolved kinematics | van Dokkum et al. (2026) | Published measurements | Not redistributed | arXiv:2512.04166v2 |
| JWST NIRSpec IFU (GO-3149) | MAST | Public archive, downloaded and audited in this work | 62 MB (s3d/x1d); 2.7 GB (rate files) | [MAST](https://archive.stsci.edu/) 10.17909/8d8q-r813 |

 **Repository data status:** proprietary FITS products are not redistributed; the MAST
 retrieval scripts in `data/rbh1_jwst/` reproduce the exact download. The reduced Keck/LRIS
 spectrum remains unavailable from its authors.

### Reproduction Instructions

#### Quick Start (Analysis Reproduction)

```

# 1. Clone repository
git clone https://github.com/matthewsmawfield/TEP-RBH.git
cd TEP-RBH

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run registered pipeline steps
python scripts/steps/step_01_transport_consistency.py
python scripts/steps/step_02_soliton_existence.py
python scripts/steps/step_02b_filament_geometry.py
python scripts/steps/step_03_literature_conservation_audit.py
python scripts/steps/step_03_transport_budget_audit.py
python scripts/steps/step_04_mast_ifu_audit.py      # requires MAST download (see below)
python scripts/steps/step_05_embedded_bvp.py
python scripts/steps/step_06_mast_rereduce.py       # requires rate files + jwst 3.0.0
python scripts/steps/step_07_efe_jeans.py

# 4. Generate all figures
python scripts/figures/01_observation_schematic.py
python scripts/figures/02_sensitivity.py
python scripts/figures/03_efe_unscreening.py
python scripts/figures/04_conservation_audit.py
# ... (run remaining figure scripts)

# 5. Build manuscript
cd site
npm install
npm run build

```

#### System Requirements

| Component | Minimum | Recommended | Tested On |
| --- | --- | --- | --- |
| CPU | 4 cores | 8 cores | Apple M4 Pro (14-core) |
| RAM | 8 GB | 16 GB | 24 GB (M4 Pro) |
| Storage | 2 GB | 5 GB | NVMe SSD |
| Runtime | ~10–20 minutes | — | ~10 minutes (M4 Pro) |

#### Detailed Analysis Scripts

 The repository contains physics validation scripts and 4 figure-generation scripts. The diagrams are explanatory schematics; they are not synthetic observations and do not enter the numerical evidence ledger.

##### Registered Pipeline Steps

 - **step_01_transport_consistency.py** — Endpoint theorem, profile-frame work integral, the corrected two-dimensional double-sided attractive-well kinematics (polarity flip, trailing-caustic ceiling, Keck seeing-smearing bound, NIRSpec distortion budget), and the two-branch acoustic metric (no Mach-cone amplification). Output: `results/step_01_transport_consistency.json`

 - **step_02_soliton_existence.py** — Forced spherical boundary-value solution on the two-branch kinetic sector; the GX radial outward-unscreening profile (1 kpc to the 70.9 kpc tip); source ontology; the point-mass-equivalent HST lensing scale audit. Output: `results/step_02_soliton_existence.json`

 - **step_02b_filament_geometry.py** — Superposed core-plus-filament two-branch response across uniform, triangular, exponential, and discrete-knot wake profiles, plus the host-core-to-outer-halo clock-rate contrast versus dynamical work-integral decomposition. Output: `results/step_02b_filament_geometry.json`

 - **step_03_literature_conservation_audit.py** — The exact conservation-law audit of the 2026 literature: momentum braking and IMF ceiling, baryon/radiative-power violations, reference-frame correction, GX virial audit, Bondi/wind fuel starvation, recalibrated cooling and incomplete-shock lengths. Output: `results/step_03_literature_conservation_audit.json`

 - **step_04_mast_ifu_audit.py** — Direct audit of the public MAST JWST-GO-3149 archive cubes: processing-state flags, empirical-vs-formal noise inflation, WCS-aligned nod-difference reconstruction, tip line profiles and across-spaxel centroid spans. Output: `results/step_04_mast_ifu_audit.json`

 - **step_05_embedded_bvp.py** — The embedded nonlinear two-branch boundary-value solver with regression harness; the outward-unscreening ambient scan along the GX trajectory. Output: `results/step_05_embedded_bvp.json`

 - **step_06_mast_rereduce.py** — Re-reduction of the Level-1b rate files with the full artifact-correction chain enabled (adaptive trace model, flicker-noise removal, bad-pixel self-calibration, pixel replacement, nod background subtraction) using jwst 3.0.0 — the same pipeline generation as the archive products. Output: `results/step_06_mast_rereduce.json` (executed; noise ratio 1.25×/2.3×, tip SNR 53–72σ, doublet ratio 2.98, upstream–downstream step −2 to +16 km/s — §3.5)

 - **step_07_efe_jeans.py** — External-field-effect-truncated two-branch coupling along GX's baryonic trajectory; dual-density (diffuse CGM / filament-interior) Jeans mass profile and the sterility-to-collapse transition. Output: `results/step_07_efe_jeans.json`

##### Figure Generation Scripts

 - **01_observation_schematic.py** — Figure 1: schematic of the RBH-1 system, wake geometry, and NIRSpec IFU footprint

 - **02_sensitivity.py** — Figure 2: cooling sensitivity at literature CGM parameters, both metallicity curves, fiducial ratio traced to step_03

 - **03_efe_unscreening.py** — Figure 4: EFE-truncated outward unscreening along the GX trajectory and the filament-interior Jeans-mass transition (step_07)

 - **04_conservation_audit.py** — Figure 3: momentum-braking recoil requirements and baryon-intersection efficiency violation (step_03)

 All figure scripts write PNG outputs to `site/figures/`; the machine-readable JSON artifacts they draw from are produced by the registered calculation steps in `scripts/steps/` (results in `results/*.json`).
 Run individual scripts via: `python scripts/figures/01_observation_schematic.py` (or `02_...`, `03_...`, `04_...`).

#### Key Analysis Outputs

 - `site/figures/figure_01_observation.png` — Figure 1: observation schematic

 - `site/figures/figure_02_sensitivity.png` — Figure 2: cooling sensitivity

 - `site/figures/figure_04_efe_unscreening.png` — Figure 4: EFE outward unscreening

 - `site/figures/figure_03_conservation_audit.png` — Figure 3: conservation-law audit

### Software Versions

 - **Python** 3.10+

 - **NumPy** 1.24+

 - **SciPy** 1.10+

 - **Matplotlib** 3.7+

 - **Astropy** 5.0+

 - **Astroquery** 0.4+

 - **jwst** 3.0.0 (re-reduction only)

---

*This document was automatically generated from the TEP-RBH research site. For the interactive version with figures and enhanced formatting, visit: https://mlsmawfield.com/tep/rbh/*

*Related Work:*
- [**TEP Theory**](https://doi.org/10.5281/zenodo.16921911) (Foundational framework)
- [**TEP-UCD Paper 6**](https://doi.org/10.5281/zenodo.18064365) (Temporal Topology Saturation Scale)

*Source code and data available at: https://github.com/matthewsmawfield/TEP-RBH*
