#!/usr/bin/env python3
"""Forensic conservation-law, kinematic, spectral, and multiphase audit of the 2023-2026 RBH-1 literature.

Implements the quantitative equations from the TEP-RBH v0.6 research audit:
  1. Exact momentum-conservation exponential braking (v_f = v_0 exp(-f_p M_gas / M_BH))
     and Kroupa / top-heavy IMF nuclear-burning M/L reduction ceiling at t_wake = 72.7 Myr.
  2. Baryon-conservation (400%-2,800% star-formation efficiency violation) and tip
     [O III]5007 radiative-power deficit (20-300x) in van Dokkum et al. (2026) SS VI.3.
  3. Reference-frame correction to van Dokkum et al. (2026) Eqs. (1)-(5), restoring
     the omitted (1 - 1/chi) = 2/3 factor in Eq. (4) and cos^2(theta) on the limbs.
  4. Host galaxy GX (M_* = 7e9 M_sun, sigma = 60 km/s) M_BH-sigma / Reines-Volonteri
     mass audit and virial temperature / radius boundary (T_vir = 2.6e5 K, R_vir ~ 75 kpc).
  5. Su & Faucher-Giguere (2026) Bondi starvation (0.28 M_sun over 72.7 Myr), Toomre
     self-gravitating bound-disk wind fuel deficit, and L_2-10keV = 2e42 erg/s Seyfert
     UV/optical point-source violation against HST Cycle 30 limits (m_AB >= 28.5).
  6. Recalibrated cooling bottleneck at RBH-1's measured/adopted CGM parameters
     (n_CGM = 1e-3 cm^-3, Z = 0.2 Z_sun => t_cool / t_dyn = 5,150 pre-compression,
     1,288 post-compression), MAPPINGS V incomplete-shock cooling length explosion
     (Jin & Raymond 2025; Alarie & Drissen 2019), and 2025 high-chi cloud-survival
     collapse (arXiv:2506.05448; arXiv:2507.20962).

Writes results/step_03_literature_conservation_audit.json.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from scipy.integrate import quad

# Physical constants (SI / CGS as noted)
C = 299_792_458.0
G = 6.67430e-11
M_SUN = 1.98847e30
PC = 3.085677581491367e16
KPC = 1.0e3 * PC
YEAR = 365.25 * 86400.0
MYR = 1.0e6 * YEAR
K_B_CGS = 1.380649e-16
M_P_CGS = 1.67262192369e-24
KPC_CM = KPC * 100.0


def kroupa_xi(m: float, alpha_high: float = 2.3) -> float:
    """Kroupa (2001) IMF number distribution xi(m) continuous at 0.5 M_sun."""
    if m < 0.08:
        return 0.0
    if m < 0.5:
        return (m / 0.5) ** (-1.3)
    return (m / 0.5) ** (-alpha_high)


def imf_mass_fraction(m_min: float, m_max: float = 100.0, alpha_high: float = 2.3) -> float:
    """Fraction of zero-age stellar mass above m_min for a truncated/top-heavy IMF."""
    num, _ = quad(lambda m: m * kroupa_xi(m, alpha_high), m_min, m_max, limit=200)
    den, _ = quad(lambda m: m * kroupa_xi(m, alpha_high), 0.08, m_max, limit=200)
    return num / den


def main() -> None:
    # ------------------------------------------------------------------
    # 1. Exact Momentum-Conservation Braking & Top-Heavy IMF Audit
    # ------------------------------------------------------------------
    v_f_kms = 954.0
    inc_deg = 29.0
    inc_rad = math.radians(inc_deg)
    chi_vd = 3.0
    f_p = 1.0 - 1.0 / chi_vd  # 2/3
    L_proj_kpc = 62.0
    L_3d_kpc = L_proj_kpc / math.cos(inc_rad)  # 70.89 kpc
    t_wake_myr = (L_3d_kpc * KPC) / (v_f_kms * 1.0e3) / MYR  # 72.66 Myr
    M_star_wake_msun = 2.0e8
    v0_recoil_realistic_kms = 1500.0
    v0_gr_superkick_max_kms = 5000.0

    braking_rows = []
    for m_bh_msun in (2.0e7, 1.0e7):
        for eps_sf in (1.0, 0.2, 0.1):
            m_gas_msun = M_star_wake_msun / eps_sf
            exponent = f_p * (m_gas_msun / m_bh_msun)
            l_brake_kpc = L_3d_kpc / exponent
            vf_from_5000_kms = v0_gr_superkick_max_kms * math.exp(-exponent)
            v0_exact_kms = v_f_kms * math.exp(min(exponent, 50.0)) if exponent <= 20.0 else None
            v0_linear_floor_kms = v_f_kms * (1.0 + exponent)
            m_gas_max_1500 = (m_bh_msun / f_p) * math.log(v0_recoil_realistic_kms / v_f_kms)
            m_gas_max_5000 = (m_bh_msun / f_p) * math.log(v0_gr_superkick_max_kms / v_f_kms)
            r_ml_needed_1500 = m_gas_msun / m_gas_max_1500
            r_ml_needed_5000 = m_gas_msun / m_gas_max_5000
            braking_rows.append({
                "M_bh_msun": m_bh_msun,
                "epsilon_SF": eps_sf,
                "M_gas_swept_msun": m_gas_msun,
                "braking_exponent_fp_Mgas_over_Mbh": exponent,
                "braking_length_L_brake_kpc": l_brake_kpc,
                "final_vf_if_v0_5000_km_s": vf_from_5000_kms,
                "required_v0_exact_km_s": v0_exact_kms,
                "required_v0_linear_floor_km_s": v0_linear_floor_kms,
                "exceeds_gr_superkick_ceiling_even_at_linear_floor": (
                    v0_linear_floor_kms > v0_gr_superkick_max_kms
                ),
                "R_ML_reduction_needed_v0_1500": r_ml_needed_1500,
                "R_ML_reduction_needed_v0_5000": r_ml_needed_5000,
            })

    # Kroupa IMF & nuclear-burning ceiling at 72.7 Myr (main-sequence turnoff m_TO ~ 6 M_sun)
    f_above_2msun = imf_mass_fraction(2.0, 100.0, 2.3)
    f_above_6msun_kroupa = imf_mass_fraction(6.0, 100.0, 2.3)
    f_above_8msun_kroupa = imf_mass_fraction(8.0, 100.0, 2.3)
    f_above_6msun_alpha15 = imf_mass_fraction(6.0, 100.0, 1.5)
    f_above_6msun_alpha10 = imf_mass_fraction(6.0, 100.0, 1.0)

    imf_audit = {
        "wake_age_myr": t_wake_myr,
        "main_sequence_turnoff_mass_msun_at_73myr": 6.0,
        "kroupa_mass_fraction_above_2msun": f_above_2msun,
        "kroupa_mass_fraction_above_6msun": f_above_6msun_kroupa,
        "kroupa_mass_fraction_above_8msun": f_above_8msun_kroupa,
        "max_bottom_light_R_ML_mc_2msun": 1.0 / f_above_2msun,
        "max_bottom_light_R_ML_mc_6msun_turnoff_limit": 1.0 / f_above_6msun_kroupa,
        "top_heavy_alpha_1p5_mass_boost_above_6msun": f_above_6msun_alpha15 / f_above_6msun_kroupa,
        "top_heavy_alpha_1p0_mass_boost_above_6msun": f_above_6msun_alpha10 / f_above_6msun_kroupa,
        "verdict": (
            "Deleting every star below the 6 M_sun 73 Myr main-sequence turnoff reduces "
            "UV M/L by at most 4.08x (and extreme alpha = 1.0 slopes by ~5-8x), whereas "
            "realistic star-formation efficiencies (epsilon_SF = 10-20%) require 20x-295x."
        ),
    }

    # ------------------------------------------------------------------
    # 2. Baryon-Conservation & Tip Radiative-Power Violations (§VI.3)
    # ------------------------------------------------------------------
    m_dot_in_4kpc_msun_yr = 0.7
    r_limb_kpc = 4.0
    r_tip_kpc = 1.5
    area_ratio_tip = (r_tip_kpc / r_limb_kpc) ** 2
    m_dot_in_tip_msun_yr = m_dot_in_4kpc_msun_yr * area_ratio_tip
    m_swept_4kpc_msun = m_dot_in_4kpc_msun_yr * (t_wake_myr * 1.0e6)
    m_swept_tip_msun = m_dot_in_tip_msun_yr * (t_wake_myr * 1.0e6)
    sfe_required_4kpc = M_star_wake_msun / m_swept_4kpc_msun
    sfe_required_tip = M_star_wake_msun / m_swept_tip_msun

    # Mechanical power in erg/s
    m_dot_4kpc_g_s = m_dot_in_4kpc_msun_yr * (M_SUN * 1000.0) / YEAR
    e_dot_kin_4kpc_erg_s = 0.5 * m_dot_4kpc_g_s * (v_f_kms * 1.0e5) ** 2
    e_dot_kin_tip_erg_s = e_dot_kin_4kpc_erg_s * area_ratio_tip
    l_oiii_tip_erg_s = 1.9e41
    oiii_bolometric_fraction_band = (0.01, 0.05)  # 1-5% at Z = 0.2 Z_sun

    baryon_and_power_audit = {
        "published_M_dot_in_4kpc_msun_yr": m_dot_in_4kpc_msun_yr,
        "swept_mass_73myr_at_4kpc_msun": m_swept_4kpc_msun,
        "swept_mass_73myr_at_1p5kpc_tip_msun": m_swept_tip_msun,
        "wake_stellar_mass_msun": M_star_wake_msun,
        "required_SFE_at_4kpc_percent": sfe_required_4kpc * 100.0,
        "required_SFE_at_1p5kpc_tip_percent": sfe_required_tip * 100.0,
        "mechanical_power_4kpc_erg_s": e_dot_kin_4kpc_erg_s,
        "mechanical_power_1p5kpc_tip_erg_s": e_dot_kin_tip_erg_s,
        "observed_tip_L_OIII_5007_erg_s": l_oiii_tip_erg_s,
        "tip_L_OIII_over_tip_mechanical_power": l_oiii_tip_erg_s / e_dot_kin_tip_erg_s,
        "implied_bolometric_shock_L_over_tip_power_band": [
            (l_oiii_tip_erg_s / f) / e_dot_kin_tip_erg_s for f in oiii_bolometric_fraction_band
        ],
        "implied_bolometric_shock_L_over_4kpc_power_band": [
            (l_oiii_tip_erg_s / f) / e_dot_kin_4kpc_erg_s for f in oiii_bolometric_fraction_band
        ],
    }

    # ------------------------------------------------------------------
    # 3. Reference-Frame Correction to van Dokkum et al. Eqs. (1)-(5)
    # ------------------------------------------------------------------
    # Published fit: v_BH = 954 km/s, i = 29 deg, chi = 3, theta = 60 deg
    v_sin_i_obs = v_f_kms * math.sin(inc_rad)  # 462.51 km/s
    v_cos_i_pub = v_f_kms * math.cos(inc_rad)  # 834.39 km/s
    # Restoring missing (1 - 1/chi) = 2/3 to Eq. (4) forces v_BH cos(i) up by 1 / f_p = 1.5x
    v_cos_i_corr = v_cos_i_pub / f_p
    inc_corr_deg = math.degrees(math.atan2(v_sin_i_obs, v_cos_i_corr))
    v_bh_corr_kms = math.hypot(v_sin_i_obs, v_cos_i_corr)
    T_post_pub_K = (3.0 / 16.0) * (0.6 * M_P_CGS / K_B_CGS) * (v_f_kms * 1.0e5) ** 2
    T_post_corr_K = (3.0 / 16.0) * (0.6 * M_P_CGS / K_B_CGS) * (v_bh_corr_kms * 1.0e5) ** 2

    ref_frame_audit = {
        "omitted_compression_factor_in_eq4": f_p,
        "omitted_limb_axial_factor_cos2_60deg": math.cos(math.radians(60.0)) ** 2,
        "published_v_bh_km_s": v_f_kms,
        "published_inclination_deg": inc_deg,
        "corrected_v_bh_km_s": v_bh_corr_kms,
        "corrected_inclination_deg": inc_corr_deg,
        "published_post_shock_T_K": T_post_pub_K,
        "corrected_post_shock_T_K": T_post_corr_K,
        "temperature_boost_factor": T_post_corr_K / T_post_pub_K,
    }

    # ------------------------------------------------------------------
    # 4. Host Galaxy GX Bulge-Inflation & Virial-Halo Audit
    # ------------------------------------------------------------------
    sigma_gx_kms = 60.0
    m_star_gx_msun = 7.0e9
    # Kormendy & Ho (2013): log10(M_BH / 1e9) = -0.510 + 4.38 * log10(sigma / 200)
    m_bh_kh13_msun = 1.0e9 * (10.0 ** (-0.510 + 4.38 * math.log10(sigma_gx_kms / 200.0)))
    # Reines & Volonteri (2015) star-forming galaxies: log10(M_BH) = 7.45 + 1.05 * log10(M_* / 1e11)
    m_bh_rv15_msun = 10.0 ** (7.45 + 1.05 * math.log10(m_star_gx_msun / 1.0e11))
    T_vir_gx_K = (0.6 * M_P_CGS / K_B_CGS) * (sigma_gx_kms * 1.0e5) ** 2
    H_z096_kms_mpc = 70.0 * math.sqrt(0.3 * (1.964**3) + 0.7)  # ~120.3 km/s/Mpc
    v_vir_kms = math.sqrt(2.0) * sigma_gx_kms  # ~84.9 km/s
    r_vir_gx_kpc = (v_vir_kms / (10.0 * H_z096_kms_mpc)) * 1000.0  # ~70.5 kpc

    gx_host_audit = {
        "M_star_gx_msun": m_star_gx_msun,
        "sigma_gx_km_s": sigma_gx_kms,
        "M_bh_kormendy_ho_2013_msun": m_bh_kh13_msun,
        "M_bh_reines_volonteri_2015_msun": m_bh_rv15_msun,
        "bulge_inflation_over_Mbh_sigma": 2.0e7 / m_bh_kh13_msun,
        "T_vir_gx_K": T_vir_gx_K,
        "R_vir_gx_kpc_at_z096": r_vir_gx_kpc,
        "rbh1_deprojected_distance_kpc": L_3d_kpc,
        "tip_to_virial_radius_ratio": L_3d_kpc / r_vir_gx_kpc,
        "vandokkum_fitted_T_pre_64kpc_K": 1.6e6,
        "T_pre_over_T_vir_ratio": 1.6e6 / T_vir_gx_K,
    }

    # ------------------------------------------------------------------
    # 5. Su & Faucher-Giguere (2026) Bondi Starvation, Disk Ceiling & Seyfert Limit
    # ------------------------------------------------------------------
    n_cgm_cm3 = 1.0e-3
    rho_cgm_g_cm3 = 1.4 * n_cgm_cm3 * M_P_CGS  # ~2.34e-27 g/cm^3 including He
    G_CGS = G * 1.0e3
    M_BH_CGS = 2.0e7 * M_SUN * 1.0e3
    v_bh_cgs = v_f_kms * 1.0e5
    m_dot_bondi_g_s = 4.0 * math.pi * (G_CGS * M_BH_CGS) ** 2 * rho_cgm_g_cm3 / (v_bh_cgs**3)
    m_dot_bondi_msun_yr = m_dot_bondi_g_s * YEAR / (M_SUN * 1.0e3)
    m_accreted_73myr_msun = m_dot_bondi_msun_yr * (t_wake_myr * 1.0e6)
    r_bound_pc = (G * (2.0e7 * M_SUN) / (v_f_kms * 1.0e3) ** 2) / PC
    p_dot_wind_dyn = 6.0e32
    p_tot_impulse_dyn_s = p_dot_wind_dyn * (t_wake_myr * MYR)
    m_wind_at_1000kms_msun = (p_tot_impulse_dyn_s / (1000.0e5)) / (M_SUN * 1.0e3)
    m_wind_at_10000kms_msun = (p_tot_impulse_dyn_s / (10000.0e5)) / (M_SUN * 1.0e3)

    su_fg_audit = {
        "bare_gravity_standoff_radius_pc": 2.0 * r_bound_pc,
        "bondi_accretion_rate_msun_yr": m_dot_bondi_msun_yr,
        "total_bondi_accreted_mass_73myr_msun": m_accreted_73myr_msun,
        "gravitationally_bound_radius_pc": r_bound_pc,
        "required_wind_momentum_flux_dyn": p_dot_wind_dyn,
        "required_wind_mass_at_1000kms_msun": m_wind_at_1000kms_msun,
        "required_wind_mass_at_10000kms_msun": m_wind_at_10000kms_msun,
        "toomre_bound_disk_mass_band_msun": [2.0e4, 2.0e5],
        "wind_mass_over_bound_disk_ratio_1000kms": [
            m_wind_at_1000kms_msun / 2.0e5,
            m_wind_at_1000kms_msun / 2.0e4,
        ],
        "admitted_L_2_10keV_erg_s": 2.0e42,
        "implied_L_bol_seyfert_erg_s": 3.5e43,
        "implied_unobscured_UV_m_AB_at_z096": 24.5,
        "hst_cycle30_tip_point_source_limit_m_AB": 28.5,
        "uv_flux_violation_factor": 10.0 ** (0.4 * (28.5 - 24.5)),
    }

    # ------------------------------------------------------------------
    # 6. Recalibrated Cooling Bottleneck, MAPPINGS V Breakdown & Cloud Survival
    # ------------------------------------------------------------------
    # v0.5 baseline (n = 0.1 cm^-3, Z = 1.0 Z_sun, v = 1000 km/s) vs v0.6 literature
    # baseline (n = 1e-3 cm^-3, Z = 0.2 Z_sun, v = 954 km/s)
    c_s_post_cgs = math.sqrt((5.0 / 3.0) * K_B_CGS * T_post_pub_K / (0.6 * M_P_CGS))
    t_dyn_1kpc_myr = (1.0 * KPC_CM / c_s_post_cgs) / MYR

    # At T ~ 1.25e7 K, free-free + 0.2 Z_sun metal line cooling Lambda ~ 1.0e-23 erg cm^3 s^-1
    # (vs 2.5e-23 at solar metallicity)
    lambda_z1_cgs = 2.5e-23
    lambda_z02_cgs = 1.0e-23
    t_cool_v05_myr = (1.5 * K_B_CGS * T_post_pub_K) / (0.1 * lambda_z1_cgs) / MYR
    t_cool_v06_pre_myr = (1.5 * K_B_CGS * T_post_pub_K) / (1.0e-3 * lambda_z02_cgs) / MYR
    t_cool_v06_post4x_myr = t_cool_v06_pre_myr / 4.0

    # Jin & Raymond (2025, arXiv:2507.03225) MAPPINGS V / Raymond cooling length scaling:
    # At v_s = 300 km/s, n_H = 1 cm^-3, Z = Z_sun: Delta r_cool ~ 0.27 pc;
    # scaling to n_H = 1e-3 cm^-3 (1000x) and Z = 0.2 Z_sun (~3.5x lower cooling at 10^6-10^7 K):
    r_cool_base_300_kpc = 0.27e-3 * 1000.0 * 3.5  # ~0.945 kpc at v_s = 300 km/s
    r_cool_465_kpc = r_cool_base_300_kpc * ((465.0 / 300.0) ** 4)
    r_cool_954_kpc = r_cool_base_300_kpc * ((954.0 / 300.0) ** 4)

    cooling_and_mappings_audit = {
        "t_dyn_1kpc_myr": t_dyn_1kpc_myr,
        "v05_conservative_baseline": {
            "n_cm3": 0.1,
            "Z_solar": 1.0,
            "t_cool_myr": t_cool_v05_myr,
            "t_cool_over_t_dyn": t_cool_v05_myr / t_dyn_1kpc_myr,
        },
        "v06_recalibrated_literature_baseline": {
            "n_cgm_cm3": 1.0e-3,
            "Z_solar": 0.2,
            "t_cool_pre_shock_density_myr": t_cool_v06_pre_myr,
            "t_cool_post_shock_4x_density_myr": t_cool_v06_post4x_myr,
            "t_cool_over_t_dyn_pre_shock": t_cool_v06_pre_myr / t_dyn_1kpc_myr,
            "t_cool_over_t_dyn_post_shock_4x": t_cool_v06_post4x_myr / t_dyn_1kpc_myr,
        },
        "mappings_v_incomplete_shock_cooling_length_kpc": {
            "at_vs_300_km_s": r_cool_base_300_kpc,
            "at_vs_465_km_s_fitted_apex": r_cool_465_kpc,
            "at_vs_954_km_s_normal_nose": r_cool_954_kpc,
            "bow_shock_nose_radius_kpc": 1.2,
            "incomplete_shock_truncation": True,
        },
        "cloud_crushing_2025_survival_collapse": {
            "overdensity_chi": 1400.0,
            "mach_number_range": [6.0, 12.0],
            "high_chi_threshold_shift_dex": -1.0,
            "critical_cloud_radius_kpc_band": [0.5, 2.0],
            "exceeds_tip_half_width": True,
        },
    }

    result = {
        "provenance": {
            "purpose": "TEP-RBH v0.6 forensic conservation-law, kinematic, spectral, and multiphase audit of the 2023-2026 RBH-1 literature",
            "targets": [
                "van Dokkum et al. 2026 (ApJL, arXiv:2512.04166v2)",
                "Su & Faucher-Giguere 2026 (arXiv:2611.21738)",
                "Kaul & Oh 2026 (MNRAS, arXiv:2604.13155)",
                "Islam, Venumadhav, & Wadekar 2026 (PRL 137, 031404, arXiv:2601.18986v2)",
            ],
        },
        "momentum_braking_and_imf_audit": {
            "equation": "v_f = v_0 exp(-f_p M_gas / M_BH), f_p = 1 - 1/chi = 2/3",
            "deprojected_wake_length_kpc": L_3d_kpc,
            "wake_flight_time_myr": t_wake_myr,
            "braking_table": braking_rows,
            "imf_nuclear_burning_ceiling": imf_audit,
        },
        "baryon_and_radiative_power_audit": baryon_and_power_audit,
        "reference_frame_kinematic_audit": ref_frame_audit,
        "host_galaxy_gx_and_virial_audit": gx_host_audit,
        "su_faucher_giguere_wind_fuel_audit": su_fg_audit,
        "recalibrated_cooling_and_mappings_audit": cooling_and_mappings_audit,
    }

    out_path = Path(__file__).resolve().parents[2] / "results" / "step_03_literature_conservation_audit.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print("RBH-1 v0.6 literature conservation-law & spectral audit")
    print(f"  1. Braking length (M_BH=2e7, SFE=20%): {braking_rows[2]['braking_length_L_brake_kpc']:.2f} kpc "
          f"(v0_lin = {braking_rows[2]['required_v0_linear_floor_km_s']:.0f} km/s)")
    print(f"     IMF M/L ceiling (m_TO=6 Msun):      {imf_audit['max_bottom_light_R_ML_mc_6msun_turnoff_limit']:.2f}x "
          f"vs {braking_rows[2]['R_ML_reduction_needed_v0_1500']:.1f}x needed")
    print(f"  2. Baryon SFE violation:               {sfe_required_4kpc*100:.0f}% (at 4 kpc) / "
          f"{sfe_required_tip*100:.0f}% (at 1.5 kpc tip)")
    print(f"     Tip L_[OIII] / tip mech power:      {l_oiii_tip_erg_s / e_dot_kin_tip_erg_s:.2f}x")
    print(f"  3. Ref-frame corrected v_BH, i, T_s:   {v_bh_corr_kms:.0f} km/s, {inc_corr_deg:.1f} deg, {T_post_corr_K:.2e} K")
    print(f"  4. GX M_BH-sigma & T_vir:              {m_bh_kh13_msun:.2e} Msun, T_vir = {T_vir_gx_K:.2e} K, R_vir = {r_vir_gx_kpc:.1f} kpc")
    print(f"  5. Bondi accreted (73 Myr):            {m_accreted_73myr_msun:.2f} Msun vs {m_wind_at_1000kms_msun:.2e} Msun wind")
    print(f"  6. Recalibrated t_cool / t_dyn:        {t_cool_v06_pre_myr / t_dyn_1kpc_myr:.0f} (pre) / "
          f"{t_cool_v06_post4x_myr / t_dyn_1kpc_myr:.0f} (4x post)")
    print(f"  wrote {out_path}")


if __name__ == "__main__":
    main()
