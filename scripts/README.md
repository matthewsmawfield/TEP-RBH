# TEP-RBH Analysis Scripts

Analysis code for the TEP-RBH manuscript: "The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate"

## Directory Structure

```
scripts/
├── steps/             # Registered manuscript calculations (step_01–step_11)
├── figures/           # Figure generation scripts (numbered sequentially)
├── analysis_checks/   # Supplementary validation scripts
└── utils/             # Shared utilities (style, logging, PDF helpers)
```

## Registered Calculation Steps

Located in `scripts/steps/`; each writes a JSON artifact to `results/`:

| Step | Output | Description |
|------|--------|-------------|
| `step_01_transport_consistency.py` | `results/step_01_transport_consistency.json` | Separates conformal endpoint transport from matter dynamics and derives the transport-consistent RBH-1 field depth from the published 650 km/s resolved span. |
| `step_02_soliton_existence.py` | `results/step_02_soliton_existence.json` | Registered soliton-existence check on the corrected Cassini-compatible coupling branch. |
| `step_02b_filament_geometry.py` | `results/step_02b_filament_geometry.json` | Filament geometry for the wake candidate. |
| `step_03_literature_conservation_audit.py` | `results/step_03_literature_conservation_audit.json` | Conservation audit of the literature energy/momentum budget. |
| `step_03_transport_budget_audit.py` | `results/step_03_transport_budget_audit.json` | Transport-budget audit. |
| `step_04_mast_ifu_audit.py` | `results/step_04_mast_ifu_audit.json` | MAST IFU data audit. |
| `step_05_embedded_bvp.py` | `results/step_05_embedded_bvp.json` | Embedded boundary-value solve for the screening profile. |
| `step_06_mast_rereduce.py` | `results/step_06_mast_rereduce.json` | MAST re-reduction checks. |
| `step_07_efe_jeans.py` | `results/step_07_efe_jeans.json` | EFE-truncated outward unscreening and the filament-interior Jeans transition. |
| `step_08_joint_temporal_transport.py` | `results/step_08_joint_temporal_transport.json` | Joint temporal-transport closure. |
| `step_09_scattering_frame_kinematics.py` | `results/step_09_scattering_frame_kinematics.json` | Scattering-frame kinematics audit. |
| `step_10_nonlinear_superposition_audit.py` | `results/step_10_nonlinear_superposition_audit.json` | Nonlinear-superposition audit. |
| `step_11_distributed_filament_superposition.py` | `results/step_11_distributed_filament_superposition.json` | Distributed-filament superposition check. |

## Figure Generation Scripts

Located in `scripts/figures/`; each writes PNG output to `site/figures/` via
`utils/style.py:save_fig` and reads the registered `results/*.json` artifacts:

| Script | Figure | Description |
|--------|--------|-------------|
| `01_observation_schematic.py` | Figure 1 | RBH-1 observation schematic (panoramic + zoom + kinematics) |
| `01_wake_anatomy.py` | Figure 3 | Wake anatomy comparison (thermal vs metric shock) |
| `02_sensitivity.py` | Figure 2 | Cooling sensitivity analysis |
| `03_efe_unscreening.py` | Figure 4 | EFE-truncated outward unscreening (step_07) |
| `04_conservation_audit.py` | Figure 3 | Conservation audit visualisation (step_03) |
| `07_polarization.py` | Appendix | EHT polarimetry prediction |
| `09_line_width_test.py` | Figure 4 | Line width test (thermal vs metric shock) |
| `10_wake_geometry.py` | Figure 6 | Wake geometry analysis |
| `11_stellar_age.py` | Figure 7 | Stellar age gradient analysis |
| `12_line_ratios.py` | Figure 8 | Emission line ratio analysis |
| `13_energy_budget.py` | Figure 9 | Energy budget and SFE analysis |
| `14_scaling.py` | Figure 10 | Universal scaling law |
| `../analyze_line_profiles.py` | Figure 5 | Line profile decomposition (synthetic) |

## Supplementary Validation Scripts

Located in `scripts/analysis_checks/`:

- `cooling_calculation.py` — radiative-cooling sensitivity calculation
- `jeans_analysis.py` — Jeans-scale analysis
- `soliton_scale_check.py` — soliton-scale cross-check against held-out clock products
- `stress_energy_check.py` — stress-energy check

Note: `cooling_calculation.py` is a sensitivity calculator; its printed
conclusions track the current manuscript interpretation (see issues.md #30/#33
resolution addenda).

## Requirements

```bash
pip install -r requirements.txt
```

Key dependencies:
- numpy
- matplotlib
- scipy
- astropy
- astroquery (only for `scripts/download_rbh1_data.py`, the MAST/JWST downloader)

## Citation

If you use this code, please cite:

```bibtex
@article{smawfield2025rbh1,
  author = {Smawfield, Matthew Lukin},
  title = {The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate},
  year = {2025},
  doi = {10.5281/zenodo.18059250}
}
```

## License

CC-BY-4.0
