#!/usr/bin/env python3
"""Audit the RBH-1 conformal transport and dynamical-depth assignments.

The published RBH-1 observables used here are the position--velocity span
(-600 to +50 km/s across approximately 1 kpc) and the independently measured
near-tip [O III] dispersion (31 +/- 4 km/s).  No synthetic observations are
generated.  The calculation compares two distinct assignments:

1. Endpoint clock shift: |Delta ln A| = ln(1 + Delta v/c).
2. Coherent matter dynamics in the rest frame of a quasi-steady profile:
   Delta(u^2/2) = c^2 |Delta ln A|, following directly from
   a_phi = -c^2 grad ln A in the weak-field matter metric.  Here u is the
   gas speed relative to the profile.  A rest-entry normalization and a
   collinear benchmark using the published 954 km/s pattern speed are both
   reported, so an unmeasured flow-frame offset is not silently set to zero.

Only the second assignment is dynamically self-consistent for gas swept
through a propagating spatial profile.  Results are written to
results/step_01_transport_consistency.json.
"""

from __future__ import annotations

import json
import math
from pathlib import Path


C = 299_792_458.0  # m s^-1
G = 6.67430e-11  # m^3 kg^-1 s^-2
M_SUN = 1.98847e30  # kg
KPC = 3.085677581491367e19  # m
YEAR = 365.25 * 86400.0  # s

# Published measurements / adopted values stated in the manuscript.
V_BLUE_KM_S = -600.0
V_RED_KM_S = 50.0
DELTA_V = (V_RED_KM_S - V_BLUE_KM_S) * 1.0e3
V_PATTERN = 954.0e3
SIGMA_V = 31.0e3
SIGMA_V_ERR = 4.0e3
L_TRANS = 1.0 * KPC
R_TRANS = 1.0 * KPC
M_BARY = 2.0e7 * M_SUN


def branch(depth: float) -> dict[str, float]:
    """Return matter-response and canonical scalar-ledger quantities."""
    gradient = depth / L_TRANS
    acceleration = C**2 * gradient
    apparent_mass = acceleration * R_TRANS**2 / G
    scalar_shell_mass = (depth / 4.0) * apparent_mass
    surface_density = scalar_shell_mass / (4.0 * math.pi * R_TRANS**2)
    return {
        "abs_delta_ln_A": depth,
        "gradient_abs_m_inv": gradient,
        "matter_acceleration_m_s2": acceleration,
        "newtonian_equivalent_mass_msun": apparent_mass / M_SUN,
        "canonical_scalar_shell_mass_msun": scalar_shell_mass / M_SUN,
        "canonical_surface_density_msun_pc2": (
            surface_density / M_SUN * (KPC / 1000.0) ** 2
        ),
        "kinematic_to_scalar_mass_ratio": apparent_mass / scalar_shell_mass,
    }


def main() -> None:
    endpoint_depth = math.log1p(DELTA_V / C)
    dynamical_depth = 0.5 * (DELTA_V / C) ** 2
    # Collinear translating-profile benchmark: ambient gas initially at rest
    # in the host frame has u_in = V_pattern; after gaining Delta_v in the
    # pattern direction it has u_out = V_pattern - Delta_v.
    u_in_pattern = V_PATTERN
    u_out_pattern = V_PATTERN - DELTA_V
    pattern_depth = 0.5 * (u_in_pattern**2 - u_out_pattern**2) / C**2

    endpoint = branch(endpoint_depth)
    endpoint["matter_speed_from_rest_km_s"] = (
        C * math.sqrt(2.0 * endpoint_depth) / 1.0e3
    )

    dynamical = branch(dynamical_depth)
    dynamical["matter_speed_from_rest_km_s"] = (
        C * math.sqrt(2.0 * dynamical_depth) / 1.0e3
    )
    dynamical["constant_acceleration_crossing_time_myr"] = (
        2.0 * L_TRANS / DELTA_V / (1.0e6 * YEAR)
    )

    pattern = branch(pattern_depth)
    pattern["host_frame_pattern_speed_km_s"] = V_PATTERN / 1.0e3
    pattern["profile_frame_entry_speed_km_s"] = u_in_pattern / 1.0e3
    pattern["profile_frame_exit_speed_km_s"] = u_out_pattern / 1.0e3
    pattern["flow_frame_factor_eta"] = pattern_depth / dynamical_depth

    phi_bary_over_c2 = G * M_BARY / (R_TRANS * C**2)
    endpoint["linear_response_over_baryonic_potential"] = (
        endpoint_depth / phi_bary_over_c2
    )
    dynamical["linear_response_over_baryonic_potential"] = (
        dynamical_depth / phi_bary_over_c2
    )
    pattern["linear_response_over_baryonic_potential"] = (
        pattern_depth / phi_bary_over_c2
    )

    # ------------------------------------------------------------------
    # v0.6 Upgrade 1: 2D Double-Sided Attractive Slow-Time Well (ln A < 0)
    # ------------------------------------------------------------------
    # In 1D collinear motion, slowing u_in = 954 -> u_out = 304 km/s requires
    # Delta ln A = +4.55e-6 > 0 (a repulsive fast-time hill), and exiting back
    # to ln A = 0 restores u_exit = 954 km/s (v_x,exit = 0).
    # In 2D across an attractive slow-time well Phi_phi(r) = -Phi_0 exp(-r^2/(2 a^2))
    # with ln A < 0 inside, incoming gas on the leading face (xi_x > 0) accelerates
    # in the soliton frame (u > v_bullet) so v_x = u_x + v_bullet < 0 (pulled backward
    # toward the approaching core). On the trailing face (xi_x < 0), lateral focusing
    # bends off-axis streamlines at b = a by deflection angle Theta_imp, flipping the
    # CGM-frame longitudinal velocity positive on exit: v_x,out = v_bullet (1 - cos Theta).
    lam_well = 2.0 * pattern_depth * C**2 / V_PATTERN**2
    v_x_lead_1a_kms = (V_PATTERN / 1.0e3) * (1.0 - math.sqrt(1.0 + lam_well * math.exp(-0.5)))
    v_x_core_kms = (V_PATTERN / 1.0e3) * (1.0 - math.sqrt(1.0 + lam_well))
    theta_imp_rad = math.sqrt(math.pi / 2.0) * lam_well * math.exp(-0.5)
    theta_imp_deg = math.degrees(theta_imp_rad)
    v_x_trail_out_kms = (V_PATTERN / 1.0e3) * (1.0 - math.cos(theta_imp_rad))
    v_perp_trail_out_kms = (V_PATTERN / 1.0e3) * math.sin(theta_imp_rad)
    delta_v_x_swing_kms = v_x_trail_out_kms - v_x_core_kms

    # ------------------------------------------------------------------
    # v0.6 Upgrade 2: Trailing-Caustic Thermalization Ceiling, Keck/LRIS
    # Seeing-Smearing Bound, and STScI JWST-STScI-009029 Slice-Distortion Budget
    # ------------------------------------------------------------------
    K_B = 1.380649e-23
    M_P = 1.67262192369e-27
    MU_ION = 0.6
    T_caustic_full_K = (3.0 / 16.0) * (MU_ION * M_P / K_B) * (v_perp_trail_out_kms * 1.0e3) ** 2
    T_caustic_strong_K = (3.0 / 16.0) * (MU_ION * M_P / K_B) * ((4.0 / 3.0) * v_perp_trail_out_kms * 1.0e3) ** 2
    T_CAUSTIC_COLD_MAX_K = 1.0e5  # radiative cooling peak ceiling
    v_perp_cold_max_kms = math.sqrt((16.0 / 3.0) * K_B * T_CAUSTIC_COLD_MAX_K / (MU_ION * M_P)) / 1.0e3
    theta_cold_max_rad = math.asin(v_perp_cold_max_kms / (V_PATTERN / 1.0e3))
    theta_cold_max_deg = math.degrees(theta_cold_max_rad)
    # Fixed-geometry Gaussian-well scaling at the cold-caustic ceiling.
    # theta_imp = sqrt(pi/2) lambda exp(-1/2); in the small-deflection branch
    # the leading-face speed decrement dominates the longitudinal swing.
    impulse_coeff = math.sqrt(math.pi / 2.0) * math.exp(-0.5)
    lambda_cold = theta_cold_max_rad / impulse_coeff
    v_x_core_cold_kms = (V_PATTERN / 1.0e3) * (1.0 - math.sqrt(1.0 + lambda_cold))
    v_x_trail_cold_kms = (V_PATTERN / 1.0e3) * (1.0 - math.cos(theta_cold_max_rad))
    delta_v_x_cold_cap_kms = v_x_trail_cold_kms - v_x_core_cold_kms

    # STScI JWST-STScI-009029 (Beck, Nov 2025) & Build 12.3 (May 2026):
    # NIRSpec IFU G140M/F100LP (~6.0-6.4 A/pix, R ~ 1000, sigma_LSF ~ 116 km/s)
    # spurious 1.2 - 2.0 pixel across-slice shifts on compact 0.1" sources.
    Z_RBH1 = 0.964
    DISP_G140M_A_PIX = 6.38
    LAM_OIII_OBS_A = 5006.84 * (1.0 + Z_RBH1)
    LAM_HA_OBS_A = 6562.80 * (1.0 + Z_RBH1)
    dv_per_pix_oiii_kms = (C / 1.0e3) * (DISP_G140M_A_PIX / LAM_OIII_OBS_A)
    dv_per_pix_ha_kms = (C / 1.0e3) * (DISP_G140M_A_PIX / LAM_HA_OBS_A)
    shift_pix_band = (1.2, 2.0)
    spurious_shift_oiii_kms = [p * dv_per_pix_oiii_kms for p in shift_pix_band]
    spurious_shift_ha_kms = [p * dv_per_pix_ha_kms for p in shift_pix_band]

    # Keck/LRIS seeing-integrated tip constraint (van Dokkum et al. 2026 App. C/D):
    # Maunakea seeing 0.7"-1.0" (5.5-8.0 kpc) integrates the entire 0.1" (0.8 kpc)
    # JWST tip yet returns a single Gaussian sigma = 31 +/- 4 km/s (FWHM = 73 km/s).
    # For a uniform top-hat velocity jump Delta_v across the integrated knot,
    # sigma_smear = Delta_v / sqrt(12), so sigma <= 31 km/s bounds the flux-weighted
    # coherent jump across the bright [O III] knot to Delta_v_knot <= sqrt(12) * 31 = 107.4 km/s
    # (or 2 * FWHM = 146 km/s). The separate adopted step band below is the
    # rounded conservative distortion-corrected envelope derived from the MAST
    # across-spaxel spans in step_04_mast_ifu_audit.json.
    delta_v_keck_tophat_bound_kms = math.sqrt(12.0) * (SIGMA_V / 1.0e3)
    delta_v_intrinsic_band_kms = (150.0, 280.0)
    depth_intrinsic_band = [0.5 * (dv * 1.0e3 / C) ** 2 for dv in delta_v_intrinsic_band_kms]

    # ------------------------------------------------------------------
    # v0.6 Upgrade 3: Exact Acoustic Metric Sound Speeds for Two-Branch P(X)
    # ------------------------------------------------------------------
    K_TB = 16.03
    XI_STAR = (K_TB / 2.0) ** 2
    beta_pattern = V_PATTERN / C
    acoustic_regimes = {
        "timelike_deep_halo_xi_0": {
            "cs_over_c": math.sqrt(0.5),
            "cs_km_s": math.sqrt(0.5) * C / 1.0e3,
            "scalar_mach": beta_pattern / math.sqrt(0.5),
            "retardation_M2": (beta_pattern / math.sqrt(0.5)) ** 2,
        },
        "timelike_transition_xi_star": {
            "cs_over_c": math.sqrt(2.0 / 5.0),
            "cs_km_s": math.sqrt(2.0 / 5.0) * C / 1.0e3,
            "scalar_mach": beta_pattern / math.sqrt(2.0 / 5.0),
            "retardation_M2": (beta_pattern / math.sqrt(2.0 / 5.0)) ** 2,
        },
        "timelike_screened_xi_inf": {
            "cs_over_c": math.sqrt(1.0 / 3.0),
            "cs_km_s": math.sqrt(1.0 / 3.0) * C / 1.0e3,
            "scalar_mach": beta_pattern / math.sqrt(1.0 / 3.0),
            "retardation_M2": (beta_pattern / math.sqrt(1.0 / 3.0)) ** 2,
        },
        "spacelike_transverse_all_xi": {
            "cs_over_c": 1.0,
            "cs_km_s": C / 1.0e3,
            "scalar_mach": beta_pattern,
            "retardation_M2": beta_pattern**2,
        },
        "spacelike_parallel_deep_halo_xi_0": {
            "cs_over_c": math.sqrt(2.0),
            "cs_km_s": math.sqrt(2.0) * C / 1.0e3,
            "scalar_mach": beta_pattern / math.sqrt(2.0),
            "retardation_M2": (beta_pattern / math.sqrt(2.0)) ** 2,
        },
        "spacelike_parallel_screened_xi_inf": {
            "cs_over_c": math.sqrt(3.0),
            "cs_km_s": math.sqrt(3.0) * C / 1.0e3,
            "scalar_mach": beta_pattern / math.sqrt(3.0),
            "retardation_M2": (beta_pattern / math.sqrt(3.0)) ** 2,
        },
    }

    result = {
        "provenance": {
            "source": "van Dokkum et al. 2026, ApJL, arXiv:2512.04166v2",
            "position_velocity_endpoints_km_s": [V_BLUE_KM_S, V_RED_KM_S],
            "position_velocity_span_km_s": DELTA_V / 1.0e3,
            "projected_span_kpc": L_TRANS / KPC,
            "near_tip_oiii_dispersion_km_s": SIGMA_V / 1.0e3,
            "near_tip_oiii_dispersion_error_km_s": SIGMA_V_ERR / 1.0e3,
            "co_spatiality_note": (
                "The resolved velocity span and the averaged near-tip [O III] "
                "dispersion are separate observables; the dispersion is not "
                "treated as an unresolved width of the full 650 km/s span."
            ),
        },
        "matter_metric_limit": {
            "equation": "a_phi = -c^2 grad(ln A)",
            "work_integral": "Delta(u^2/2) = -c^2 Delta(ln A) in the profile frame",
            "baryonic_potential_abs_over_c2": phi_bary_over_c2,
        },
        "endpoint_clock_assignment": endpoint,
        "coherent_dynamical_assignment": dynamical,
        "collinear_pattern_frame_benchmark": pattern,
        "comparison": {
            "endpoint_to_dynamical_depth_ratio": endpoint_depth / dynamical_depth,
            "endpoint_to_pattern_benchmark_depth_ratio": endpoint_depth / pattern_depth,
            "endpoint_speed_to_observed_span_ratio": (
                endpoint["matter_speed_from_rest_km_s"] / (DELTA_V / 1.0e3)
            ),
            "canonical_scalar_energy_reduction_factor": (
                endpoint["canonical_scalar_shell_mass_msun"]
                / dynamical["canonical_scalar_shell_mass_msun"]
            ),
            "canonical_scalar_energy_reduction_factor_pattern_benchmark": (
                endpoint["canonical_scalar_shell_mass_msun"]
                / pattern["canonical_scalar_shell_mass_msun"]
            ),
            "local_dispersion_to_span_ratio": SIGMA_V / DELTA_V,
            "conditional_rms_depth_nonuniformity_limit": 2.0 * SIGMA_V / DELTA_V,
            "conditional_rms_depth_nonuniformity_limit_1sigma_range": [
                2.0 * (SIGMA_V - SIGMA_V_ERR) / DELTA_V,
                2.0 * (SIGMA_V + SIGMA_V_ERR) / DELTA_V,
            ],
            "interpretation": (
                "The endpoint assignment is incompatible with universal matter "
                "coupling because the same profile accelerates traversing gas to "
                "approximately 2e4 km/s.  Assigning the measured span to coherent "
                "matter motion instead fixes |Delta ln A| by the work integral "
                "in the profile frame. The rest-entry normalization is 2.35e-6; "
                "a collinear benchmark using the published 954 km/s pattern "
                "speed is 4.55e-6. Both are hundreds of times shallower than "
                "the endpoint assignment. "
                "The line dispersion constrains profile non-uniformity only if "
                "measured on the same flow component."
            ),
        },
        "double_sided_2d_well_kinematics": {
            "collinear_1d_sign_audit": (
                "In 1D collinear motion, decelerating u_in = 954 km/s to u_out = 304 km/s "
                "requires Delta ln A = +4.55e-6 > 0 (a repulsive fast-time hill), and "
                "exiting any localized 1D profile back to ln A = 0 restores v_x,exit = 0. "
                "In 2D across a physical attractive slow-time well (ln A < 0 inside, 0 outside), "
                "lateral focusing breaks front-to-back symmetry and produces a permanent trailing wake."
            ),
            "dimensionless_well_parameter_lambda": lam_well,
            "leading_face_vx_at_1a_km_s": v_x_lead_1a_kms,
            "core_minimum_vx_km_s": v_x_core_kms,
            "lateral_deflection_angle_at_1a_rad": theta_imp_rad,
            "lateral_deflection_angle_at_1a_deg": theta_imp_deg,
            "trailing_exit_vx_km_s": v_x_trail_out_kms,
            "trailing_exit_v_perp_km_s": v_perp_trail_out_kms,
            "total_front_to_back_swing_km_s": delta_v_x_swing_kms,
            "polarity_contrast_vs_wind_double_shock": (
                "A moving attractive proper-time well (ln A < 0) pulls leading-face gas "
                "backward (-x) and focuses trailing-face gas forward (+x), producing a "
                "negative-to-positive velocity polarity flip across the apex -- exact opposite "
                "in sign to Su & Faucher-Giguere's (2026) outward-pushing wind double-shock."
            ),
        },
        "trailing_caustic_and_seeing_bounds": {
            "trailing_caustic_temperature_full_deflection_K": T_caustic_full_K,
            "trailing_caustic_temperature_strong_shock_K": T_caustic_strong_K,
            "cold_caustic_ceiling_T_K": T_CAUSTIC_COLD_MAX_K,
            "cold_caustic_max_v_perp_km_s": v_perp_cold_max_kms,
            "cold_caustic_max_deflection_deg": theta_cold_max_deg,
            "cold_caustic_dimensionless_well_parameter_lambda": lambda_cold,
            "cold_caustic_core_vx_km_s": v_x_core_cold_kms,
            "cold_caustic_trailing_exit_vx_km_s": v_x_trail_cold_kms,
            "cold_caustic_longitudinal_swing_cap_km_s": delta_v_x_cold_cap_kms,
            "keck_lris_seeing_arcsec": [0.7, 1.0],
            "keck_lris_seeing_projected_kpc": [5.5, 8.0],
            "keck_lris_integrated_tip_sigma_km_s": SIGMA_V / 1.0e3,
            "keck_lris_tophat_jump_bound_km_s": delta_v_keck_tophat_bound_kms,
            "nirspec_g140m_lsf_sigma_km_s": 116.0,
            "nirspec_stsci_009029_slice_shift_pixels": list(shift_pix_band),
            "nirspec_spurious_shift_oiii_km_s": spurious_shift_oiii_kms,
            "nirspec_spurious_shift_ha_km_s": spurious_shift_ha_kms,
            "distortion_corrected_intrinsic_step_band_km_s": list(delta_v_intrinsic_band_kms),
            "distortion_corrected_band_source": (
                "rounded conservative envelope from results/step_04_mast_ifu_audit.json "
                "distortion_corrected_span_budget; not a calibration-clean measurement"
            ),
            "distortion_corrected_required_depth_band": depth_intrinsic_band,
            "quadratic_depth_reduction_factor_band": [
                dynamical_depth / d for d in depth_intrinsic_band
            ],
        },
        "two_branch_acoustic_metric": {
            "k_two_branch": K_TB,
            "xi_star": XI_STAR,
            "pattern_beta_v_over_c": beta_pattern,
            "regimes": acoustic_regimes,
            "conclusion": (
                "Scalar perturbations on P_,X = k sqrt(xi) + 2 xi propagate at 0.577c to 1.732c "
                "(scalar Mach number M_phi = 1.8e-3 to 5.5e-3), keeping front-to-back field "
                "retardation at M_phi^2 ~ 1e-5; the profile moves quasi-statically."
            ),
        },
    }

    output = Path(__file__).resolve().parents[2] / "results" / "step_01_transport_consistency.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print("RBH-1 transport consistency audit")
    print(f"  observed resolved span: {DELTA_V / 1e3:.1f} km/s over {L_TRANS / KPC:.1f} kpc")
    print(f"  endpoint depth:         {endpoint_depth:.6e}")
    print(f"  endpoint free-fall:     {endpoint['matter_speed_from_rest_km_s']:.1f} km/s")
    print(f"  dynamical depth:        {dynamical_depth:.6e}")
    print(f"  dynamical acceleration: {dynamical['matter_acceleration_m_s2']:.6e} m/s^2")
    print(f"  dynamical response:     {dynamical['linear_response_over_baryonic_potential']:.3e}")
    print(f"  954 km/s pattern depth: {pattern_depth:.6e} (collinear benchmark)")
    print(f"  near-tip sigma/span:    {SIGMA_V / DELTA_V:.4f}")
    print(f"  wrote {output}")


if __name__ == "__main__":
    main()
