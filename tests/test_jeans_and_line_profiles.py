"""Regression tests for TEP-RBH #111 (additive Jeans closure & embedded EFE reconciliation)
and #112 (real JWST x1d/s3d line-profile extraction & LSF-convolved CLI decomposition).
"""

import json
import subprocess
import sys
from pathlib import Path
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"


def test_jeans_additive_force_law_and_controls():
    d = json.loads((RESULTS_DIR / "jeans_analysis.json").read_text())
    assert d["role"] == "isolated_control_and_normalization_audit"
    assert d["canonical_closure_reference"] == "results/step_07_efe_jeans.json"
    vc = d["validation_controls"]
    assert vc["unit_response_additive_matches_bare_limit"] is True
    assert np.isclose(vc["unit_response_y_eq_1_additive"], 3.0)
    assert np.isclose(vc["unit_response_noncanonical_quadrature"], np.sqrt(5.0))
    assert np.isclose(vc["deep_tail_asymptotic_y_sqrt_4gN_over_a0"], 1.0, rtol=1e-3)
    assert "4 g_N" in vc["deep_tail_asymptotic_formula"]
    # Ensure no stale quadrature mass-match strings remain
    txt = json.dumps(d)
    assert "0.89e6 - 6.25e6" not in txt
    assert "sqrt(a_0 / 2 g_N)" not in txt
    assert "matching the observed RBH-1 wake clumps" not in txt
    # Self-consistent Jeans roots must be tightly solved for both normalizations
    for row in d["compressed_density_table"]:
        sh = row["self_consistent_additive_shorthand_NJ1"]
        disp = row["self_consistent_additive_dispersion_NJ_sqrt_pi"]
        assert sh["relative_root_residual"] < 1e-9
        assert disp["relative_root_residual"] < 1e-9
        assert np.isclose(sh["lambda_J_kpc"], 2.0 * sh["R_clump_kpc"])
        assert np.isclose(disp["lambda_J_kpc"], 2.0 * disp["R_clump_kpc"])
        assert row["G_eff_over_G_additive_fixed_0p5kpc"] > row["G_eff_over_G_noncanonical_quadrature_comparator"]


def test_x1d_unit_conversion_and_vector_extraction():
    sys.path.insert(0, str(BASE_DIR / "scripts"))
    from extract_oiii_profile import extract_line_from_x1d

    x1d = BASE_DIR / "data" / "rbh1_jwst" / "rereduce" / "rereduce_wakepos1_g140m-f100lp_x1d.fits"
    assert x1d.exists()
    v, f, fe, meta = extract_line_from_x1d(x1d, line_key="oiii_5007")
    assert v is not None and len(v) >= 10
    assert meta["tunit_native"] == "um"
    assert meta["converted_um_to_A"] is True
    assert meta["n_points_valid"] == len(v)
    assert np.all(np.isfinite(f)) and np.all(fe > 0)


def test_real_jwst_lsf_line_profile_outputs():
    ha = json.loads((RESULTS_DIR / "line_profile_real_jwst_halpha.json").read_text())
    o3 = json.loads((RESULTS_DIR / "line_profile_real_jwst_oiii.json").read_text())

    assert ha["sigma_lsf_kms"] == 116.0
    assert -205.0 < ha["single_component"]["v0_kms"] < -190.0
    assert 30.0 < ha["single_component"]["sigma_int_kms"] < 55.0
    assert ha["model_selection"]["preferred_model"] == "single_component"
    assert ha["model_selection"]["delta_bic_2comp_minus_1comp"] > 2.0
    assert ha["broad_wing_profile_limits"]["s1_free_0_to_85_kms"]["f_broad_upper_95cl"] < 0.35
    assert ha["broad_wing_profile_limits"]["s1_fixed_keck_31_kms"]["f_broad_upper_95cl"] < 0.30

    assert o3["sigma_lsf_kms"] == 127.0
    assert -205.0 < o3["single_component"]["v0_kms"] < -190.0
    assert o3["model_selection"]["preferred_model"] == "single_component"


def test_analyze_line_profiles_cli_accepts_data_flag(tmp_path):
    out_json = tmp_path / "cli_test.json"
    cmd = [
        sys.executable,
        str(BASE_DIR / "scripts" / "analyze_line_profiles.py"),
        "--data", str(BASE_DIR / "data" / "rbh1_halpha_cube_noddiff.dat"),
        "--sigma-lsf", "116.0",
        "--output-json", str(out_json),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    assert out_json.exists()
    d = json.loads(out_json.read_text())
    assert d["single_component"]["v0_kms"] < -180.0
