# The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18059250.svg)](https://doi.org/10.5281/zenodo.18059250)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
![TEP-RBH: The Soliton Wake](site/public/twitter-image.jpg)

**Author:** Matthew Lukin Smawfield  
**Version:** v0.6 (Blantyre)  
**First published:** 28 December 2025 · **Last updated:** 15 December 2026
**Status:** Preprint  
**DOI:** [10.5281/zenodo.18059250](https://doi.org/10.5281/zenodo.18059250)  
**Website:** [https://mlsmawfield.com/tep/rbh/](https://mlsmawfield.com/tep/rbh/)  
**Paper Series:** TEP Series · Group G (VII. Domain-Boundary & Observational Anomaly Case Studies) · Paper 7 (`G7`)

## Abstract

<!-- Generated from site/components/1_abstract.html; update the manuscript source, then run tools/sync_current_corpus_readmes.py. -->

The runaway supermassive black hole candidate RBH-1 ($z = 0.964$) is interpreted in the literature as a $2\times10^{7}\,M_\odot$ perturber moving at $v_\bullet = 954$ km/s that shock-heats circumgalactic gas into a 62 kpc star-forming wake. This paper presents a two-sided quantitative audit.

First, the standard shocked-wake interpretation is tested against conservation laws using only its own published inputs: exact CGM-frame momentum conservation truncates the wake within $L_{\rm brake} \approx 1$–$2$ kpc for any realistic star-formation efficiency (a linear rescaling floor of $v_0 \gtrsim 3.3\times10^{4}$ km/s, above the gravitational-wave recoil ceiling); the intercepted baryon budget falls short of the wake stellar mass by a factor of four (400% required efficiency at the 4 kpc limb, 2,800% at the 1.5 kpc tip); the tip [O III] luminosity exceeds the mechanical power entering the tip aperture by $6.7\times$ ($135$–$673\times$ bolometric); the main-sequence turnoff at the 73 Myr wake age caps bottom-light IMF rescaling at $4.1\times$, twenty to seventy times below the required mass-to-light reduction; Bondi accretion at the inferred speed starves the engine to $0.28\,M_\odot$ over the wake lifetime; and cooling times at the literature's own circumgalactic density and metallicity exceed the dynamical time by $t_{\rm cool}/t_{\rm dyn} \sim 4\times10^{3}$, with incomplete-shock cooling lengths of 5.5–97 kpc against a 1.2 kpc nose.

Second, the public JWST/NIRSpec IFU dataset (MAST 10.17909/8d8q-r813) is audited directly. The archive processing skipped across-slice distortion correction, flicker-noise removal, bad-pixel self-calibration, and background subtraction. Empirical noise exceeds the formal error model by a factor of 23–53. The co-spatial [O III]+H$\alpha$ tip knot is spectrally unresolved in single 194 km/s channels, with across-spaxel centroid spans of 230–370 km/s — comparable to the documented across-slice distortion budget and a factor of two to three smaller than the published $\sim$650 km/s discontinuity.

Reprocessing the Level-1b rate files with these corrections (Section 3.5) reduces the empirical-to-formal noise ratio from 23–53$\times$ to $1.25\times$ in the cubes and $2.3\times$ in the extracted spectra, confirming the artifactual origin of the archive noise properties. The tip emission is recovered at 53–72$\sigma$ (archive: 4.4$\sigma$) with the [O III] doublet ratio at the exact theoretical value and all three lines centroided within 2 km/s. The published $\sim$650 km/s coherent step disappears after reprocessing. The upstream–downstream test measures $-2$ to $+16$ km/s, with the coherent tip kinematics consisting of a $\sim$70 km/s shear superposed on a line center $\approx 200$ km/s blueward of systemic — the adopted sensitivity-band scale, consistent with the Keck seeing-integrated width.

RBH-1 is then examined as a candidate Temporal Topology configuration: a coherent region of altered proper-time rate whose Temporal Shear supplies a conservative body force on pre-existing cold gas. The dynamically consistent treatment requires a potential depth scaling as $(\Delta v)^{2}$ — $2.35\times10^{-6}$ at rest entry and $4.55\times10^{-6}$ in the collinear pattern-speed benchmark for the published 650 km/s step, falling by a factor of 5–19 at the adopted distortion-corrected sensitivity velocities — and the observed negative dip is the infall signature of a two-dimensional double-sided attractive well. The cold-caustic ceiling caps pure trailing-stream focusing at $\lesssim 60$ km/s — closing the focusing channel at every observed velocity scale — so the organized velocity field reads as collapse-triggering structure within the well, a channel the ceiling does not bound. The point-sourced response of a $2\times10^{7}\,M_\odot$ perturber is quantitatively excluded from ballistically driving the full published step (0.5–0.9% of the required depth across all ambient conditions), so the operative channel is not bulk acceleration but gravitational triggering: in the unscreened outer halo of the host galaxy GX — where the baryonic acceleration falls from $2.9\,g_t$ at the core to $5.7\times10^{-4}\,g_t$ at the 71 kpc virial edge — the external-field-truncated gravitational coupling rises monotonically from $1.7\times$ the Newtonian value at 2 kpc to $25.9\times$ at the 70.9 kpc tip — a factor of 15 of outward amplification, the exact inverse of ram-pressure fading — compressing the filament-interior Jeans mass from the Newtonian $9.0\times10^{7}\,M_\odot$ down to $6.8\times10^{5}\,M_\odot$ at linear perturbation onset and $8.2\times10^{6}\,M_\odot$ ($\lambda_J = 0.77$ kpc) when finite clump self-gravity is included self-consistently alongside GX's external field at the 70.9 kpc tip, landing squarely inside the $\sim 10^{6}$–$10^{7}\,M_\odot$ sub-kpc knot-fragmentation scale inferred from the wake's total stellar mass while the jointly screened distributed core-plus-filament two-branch profile supplies $169$–$186$ km/s of coherent infall speed ($91$–$100\%$ of the re-reduced $-185$ km/s tip offset): pre-existing cold gas is gravitationally sterile in Newtonian gravity, and the enhanced coupling is what fragments it into sub-kpc star-forming knots, with zero free parameters. The operative triggering channel requires no compact lensing mass concentration; the HST lensing non-detection instead constrains any macroscopic deep-well extension. Explicit falsification criteria are stated, including the calibration-clean velocity amplitude from the re-reduced IFU data, deep radio-continuum limits on ballistic relics, and the wake cooling profile.

Keywords: black holes: individual (RBH-1) – dark matter – gravitation – scalar fields – temporal equivalence principle

Current manuscript source: [1_abstract.html](site/components/1_abstract.html).

## Key Findings

The current findings, numerical results and comparison assumptions are reported in [9. Conclusion](site/components/8_conclusion.html). The abstract above is synchronized from the current manuscript.

## The TEP Research Program

| Paper | Repository | Title | DOI |
|-------|-----------|-------|-----|
| **Paper 0** | [TEP](https://github.com/matthewsmawfield/TEP) | Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed | [10.5281/zenodo.16921911](https://doi.org/10.5281/zenodo.16921911) |
| **Paper 1** | [TEP-GNSS](https://github.com/matthewsmawfield/TEP-GNSS) | Global Time Echoes: Distance-Structured Correlations in GNSS Clocks | [10.5281/zenodo.17127229](https://doi.org/10.5281/zenodo.17127229) |
| **Paper 2** | [TEP-GNSS-II](https://github.com/matthewsmawfield/TEP-GNSS-II) | Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products | [10.5281/zenodo.17517141](https://doi.org/10.5281/zenodo.17517141) |
| **Paper 3** | [TEP-GNSS-RINEX](https://github.com/matthewsmawfield/TEP-GNSS-RINEX) | Global Time Echoes: Raw RINEX Consistency Test | [10.5281/zenodo.17860166](https://doi.org/10.5281/zenodo.17860166) |
| **Paper 4** | [TEP-GL](https://github.com/matthewsmawfield/TEP-GL) | Temporal-Spatial Coupling in Gravitational Lensing: A Reinterpretation of Dark Matter Observations | [10.5281/zenodo.17982540](https://doi.org/10.5281/zenodo.17982540) |
| **Paper 5** | [TEP-GTE](https://github.com/matthewsmawfield/TEP-GTE) | Global Time Echoes: Empirical Synthesis | [10.5281/zenodo.18004832](https://doi.org/10.5281/zenodo.18004832) |
| **Paper 6** | [TEP-UCD](https://github.com/matthewsmawfield/TEP-UCD) | Universal Critical Density: Cross-Scale Consistency of ρ_T | [10.5281/zenodo.18064365](https://doi.org/10.5281/zenodo.18064365) |
| **Paper 7** | **TEP-RBH** (This repo) | The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate | [10.5281/zenodo.18059250](https://doi.org/10.5281/zenodo.18059250) |
| **Paper 8** | [TEP-SLR](https://github.com/matthewsmawfield/TEP-SLR) | Global Time Echoes: Optical-Domain Consistency Test via Satellite Laser Ranging | [10.5281/zenodo.18064581](https://doi.org/10.5281/zenodo.18064581) |
| **Paper 9** | [TEP-EXP](https://github.com/matthewsmawfield/TEP-EXP) | What Do Precision Tests of General Relativity Actually Measure? | [10.5281/zenodo.18109760](https://doi.org/10.5281/zenodo.18109760) |
| **Paper 10** | [TEP-COS](https://github.com/matthewsmawfield/TEP-COS) | Temporal Equivalence Principle: Suppressed Density Scaling in Globular Cluster Pulsars | [10.5281/zenodo.18165798](https://doi.org/10.5281/zenodo.18165798) |
| **Paper 11** | [TEP-H0](https://github.com/matthewsmawfield/TEP-H0) | The Cepheid Bias: Resolving the Hubble Tension | [10.5281/zenodo.18209702](https://doi.org/10.5281/zenodo.18209702) |
| **Paper 12** | [TEP-JWST](https://github.com/matthewsmawfield/TEP-JWST) | The Temporal Equivalence Principle: A Unified Resolution to the JWST High-Redshift Anomalies | [10.5281/zenodo.19000827](https://doi.org/10.5281/zenodo.19000827) |
| **Paper 13** | [TEP-WB](https://github.com/matthewsmawfield/TEP-WB) | Temporal Equivalence Principle: Temporal Shear Recovery in Gaia DR3 Wide Binaries | [10.5281/zenodo.19102061](https://doi.org/10.5281/zenodo.19102061) |
| **Paper 15** | [TEP-EFA](https://github.com/matthewsmawfield/TEP-EFA) | Temporal Equivalence Principle: Temporal Shear in the Earth Flyby Anomaly | [10.5281/zenodo.19454862](https://doi.org/10.5281/zenodo.19454862) |
| **Paper 16** | [TEP-J0437](https://github.com/matthewsmawfield/TEP-J0437) | Synchronization Holonomy in Pulsar Scintillation | [10.5281/zenodo.19454619](https://doi.org/10.5281/zenodo.19454619) |
| **Paper 17** | [TEP-LLR](https://github.com/matthewsmawfield/TEP-LLR) | Lunar Laser Ranging and the Nordtvedt Effect | [10.5281/zenodo.19446028](https://doi.org/10.5281/zenodo.19446028) |

## Theoretical Framework

This work builds on the Temporal Equivalence Principle (TEP), which proposes:
-   **Gravity is Geometry; Time is a Dynamical Field.**
-   The decomposition of proper time accumulation into "mass" and "time dilation" is **gauge-dependent**.
-   **Sector Decoupling**: The Conformal Sector (clock rates) is unconstrained by GW170817, while the Disformal Sector (speed of transmission) is tightly bound.
-   **Soliton Solutions**: The non-linear kinetic structure supports coherent field configurations ("Time Stars"), allowing for the macroscopic phenomenology observed in RBH-1.

**TEP Theory Reference:**
> Smawfield, M. L. (2025). *Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed (v0.18 (Jakarta))*. Zenodo. DOI: [10.5281/zenodo.16921911](https://doi.org/10.5281/zenodo.16921911)

## File Structure

```
TEP-RBH/
├── scripts/
│   ├── steps/                      # Registered manuscript calculations (step_01–step_11)
│   ├── figures/                    # Figure generation scripts
│   ├── analysis_checks/            # Supplementary validation scripts
│   ├── utils/                      # Shared utilities
│   └── analyze_line_profiles.py    # Line profile decomposition
├── site/                           # Academic manuscript site
│   ├── components/                 # HTML section files (manuscript source)
│   ├── public/                     # Static assets
│   └── figures/                    # Generated plots
├── G7-TEP-RBH-v0.6-Blantyre.md     # Generated manuscript (built from site/components)
├── results/                        # Registered JSON artifacts
├── data/                           # Local data extracts (see site for provenance)
└── VERSION.json                    # Version metadata
```

## Requirements

- Python 3.8+
- NumPy, SciPy, Matplotlib
- Astropy (for cosmological calculations)

See `requirements.txt` for complete dependencies.

## Reproducibility

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Generate All Figures
```bash
cd scripts/figures
python 01_wake_anatomy.py
python 07_polarization.py
python 09_line_width_test.py
python 10_wake_geometry.py
python 11_stellar_age.py
python 12_line_ratios.py
python 13_energy_budget.py
```

All figures are saved to `site/figures/`.

### Run Key Analyses
```bash
python scripts/analysis_checks/cooling_calculation.py  # Validates cooling bottleneck
python scripts/analysis_checks/jeans_analysis.py       # Jeans length calculation
python scripts/analyze_line_profiles.py                # Line-profile decomposition
python scripts/run_rbh1_line_analysis.py              # Complete RBH-1 pipeline
```

### Data Sources
- **JWST NIRSpec Data**: RBH-1 observations from van Dokkum et al. (2023, 2025)
  - Download via `scripts/download_rbh1_data.py` (auto-creates `data/rbh1_jwst/`)

## Citation

```bibtex
@article{smawfield2025rbh1,
  title={The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate},
  author={Smawfield, Matthew Lukin},
  journal={Zenodo},
  year={2025},
  doi={10.5281/zenodo.18059250},
  note={Preprint v0.6 (Blantyre)}
}
```

---

## Open Science Statement

These are working preprints shared in the spirit of open science—all manuscripts, analysis code, and data products are openly available under Creative Commons and MIT licenses to encourage and facilitate replication. Feedback and collaboration are warmly invited and welcome.

---
  
**Contact:** matthew@mlsmawfield.com  
**ORCID:** [0009-0003-8219-3159](https://orcid.org/0009-0003-8219-3159)
