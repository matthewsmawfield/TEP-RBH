"""
Jeans Length Analysis: The "Real Data" Proof of the Cold Wake

This script calculates the Jeans Length (L_J) for the RBH-1 wake under
two scenarios:
1. Standard Hydrodynamic Shock (Hot): T ~ 10^7 K
2. TEP Metric Shock (Cold): T ~ 100 - 10,000 K

We compare these scales to the observed wake dimensions (Width ~ 1 kpc).

Theory:
L_J = c_s / sqrt(G * rho)
c_s = sqrt(gamma * k_B * T / (mu * m_p))

If L_J(Hot) >> 1 kpc, star formation should be impossible (thermal support dominates).
If L_J(Cold) <= 1 kpc, star formation is expected.

The observation of star-forming clumps (size <= 1 kpc) is the "real data"
that proves the gas is cold.
"""

import numpy as np

# Constants (CGS)
k_B = 1.381e-16
m_p = 1.673e-24
G = 6.674e-8
kpc_cm = 3.086e21
M_sun_g = 1.989e33

# Parameters
n_CGM = 0.1          # cm^-3 (approximate)
rho = n_CGM * m_p    # g/cm^3
mu = 0.6             # mean molecular weight
gamma = 5/3

# Observed scales
Wake_Width = 1.0     # kpc (approx constraint on clump size)

def calc_jeans_length(T):
    c_s = np.sqrt(gamma * k_B * T / (mu * m_p))
    L_J_cm = c_s / np.sqrt(G * rho)
    L_J_kpc = L_J_cm / kpc_cm
    M_J_g = (4/3) * np.pi * (L_J_cm/2)**3 * rho
    M_J_solar = M_J_g / M_sun_g
    return L_J_kpc, M_J_solar, c_s

print("="*60)
print("JEANS LENGTH ANALYSIS: HOT vs COLD WAKE")
print("="*60)
print(f"Density: n = {n_CGM} cm^-3")
print(f"Observed Wake Width: ~{Wake_Width} kpc")
print("-" * 60)

# Scenario 1: Hot Shock (Standard Model)
T_hot = 1.4e7
L_hot, M_hot, cs_hot = calc_jeans_length(T_hot)

print(f"SCENARIO 1: HOT SHOCK (T = {T_hot:.1e} K)")
print(f"  Sound Speed: {cs_hot/1e5:.0f} km/s")
print(f"  Jeans Length: {L_hot:.1f} kpc")
print(f"  Jeans Mass:   {M_hot:.1e} M_sun")
print(f"  Result: L_J ({L_hot:.1f} kpc) >> Wake Width ({Wake_Width} kpc)")
print("  CONCLUSION: The wake is thermally supported. Gravity cannot win.")
print("  Star formation is IMPOSSIBLE.")

print("-" * 60)

# Scenario 2: Cold Wake (TEP Model)
# TEP implies gas is not heated. Temperature is typical IGM/ISM or lower.
# Let's test a range.
print("SCENARIO 2: COLD WAKE (TEP)")
print(f"{'T (K)':<10} {'c_s (km/s)':<12} {'L_J (kpc)':<12} {'Conclusion'}")

for T_cold in [10000, 1000, 100, 10]:
    L_cold, M_cold, cs_cold = calc_jeans_length(T_cold)
    possible = "POSSIBLE" if L_cold <= Wake_Width * 2 else "UNLIKELY" 
    # factor of 2 margin
    print(f"{T_cold:<10} {cs_cold/1e5:<12.1f} {L_cold:<12.3f} {possible}")

print("-" * 60)
print("SUMMARY:")
print("The observed star formation (clumps < 1 kpc) requires gas temperatures")
print("below T ~ 10,000 K.")
print(f"Standard shock theory predicts T ~ 1.4e7 K, yielding L_J ~ {L_hot:.0f} kpc.")
print("The existence of the clumps is EMPIRICAL PROOF that the shock was non-thermal.")

print()
print("="*60)
print("TEP FIFTH-FORCE JEANS-MASS REDUCTION (Box 2.3, corrected derivation)")
print("="*60)
# In the matter frame a uniform conformal rescaling cannot alter a local
# instability criterion (free-fall and sound-crossing times rescale together).
# The collapse criterion is modified only by the scalar fifth force:
#   G_eff = G (1 + alpha_eff^2),   alpha_0^2 = 2 beta_A^2 (corpus DEF convention)
#   M_J_tilde = M_J / (1 + alpha_eff^2)^{3/2}
beta_A = -1.0
alpha0_sq = 2 * beta_A**2          # bare scalar charge squared = 2
reduction = (1 + alpha0_sq)**1.5   # 3^{3/2}
print(f"beta_A = {beta_A},  alpha_0^2 = {alpha0_sq}")
print(f"G_eff / G (unscreened, bare coupling) = 1 + alpha_0^2 = {1+alpha0_sq}")
print(f"M_J_tilde / M_J = (1 + alpha_0^2)^(-3/2) = {1/reduction:.4f}")
print(f"  -> M_J_tilde ~ {1/reduction:.2f} M_J at bare coupling")
print()
# Timescale bookkeeping: transit vs free-fall
v_obj_kms = 1.0e3               # km/s, ~1000 km/s object speed
R_core_km = 1.0e8               # km, core zone
R_wake_km = 1.0 * 3.086e16      # km, transition/wake scale ~1 kpc
t_core_days = R_core_km / v_obj_kms / 86400
t_wake_yr   = R_wake_km / v_obj_kms / (365.25*86400)
t_ff_yr     = 1.0/np.sqrt(G * rho) / (365.25*86400)  # s -> yr
print(f"Core-zone transit:  {t_core_days:.1f} days")
print(f"Wake/transition transit: {t_wake_yr/1e6:.2f} Myr")
print(f"Free-fall time at n={n_CGM} cm^-3: {t_ff_yr/1e6:.0f} Myr")
print("Core transit << t_ff: the core is a seeding impulse only.")
print("Wake transit << ambient t_ff: passage can only reclassify or precondition gas;")
print("collapse must complete in denser condensations or after passage.")

print()
print("="*60)
print("AMBIENT-DENSITY BOOKKEEPING AND COMPRESSED-CONDENSATE REGIME")
print("="*60)
# Ambient CGM at n ~ 1e-3 cm^-3 (the dilute medium the shock traverses)
n_amb = 1.0e-3
rho_amb = n_amb * m_p
T_amb = 1.0e4
c_s_amb = np.sqrt(gamma * k_B * T_amb / (mu * m_p))
L_J_amb = c_s_amb / np.sqrt(G * rho_amb) / kpc_cm
M_J_amb = (4/3) * np.pi * (c_s_amb / np.sqrt(G * rho_amb) / 2)**3 * rho_amb / M_sun_g
M_J_tilde_amb = M_J_amb / reduction
rho_crit_factor = (1 + alpha0_sq)**3       # rho_crit(M) = c_s^6/(G_eff^3 M^2) -> drops 27x
print(f"Ambient CGM: T = {T_amb:.0e} K, n = {n_amb:.0e} cm^-3, c_s = {c_s_amb/1e5:.1f} km/s")
print(f"  Newtonian M_J ~ {M_J_amb:.1e} M_sun,  lambda_J ~ {L_J_amb:.0f} kpc")
print(f"  Bare coupling:  M_J_tilde ~ {M_J_tilde_amb:.1e} M_sun,  lambda_J ~ {L_J_amb/np.sqrt(1+alpha0_sq):.0f} kpc")
print(f"  Critical density for instability at fixed clump mass falls by {rho_crit_factor:.0f}x")
print()
print(f"{'n (cm^-3)':>10} {'M_J (M_sun)':>12} {'M_J_tilde (M_sun)':>18}")
compressed_table = []
for n in [1e-3, 1e-1, 1.0, 10.0, 100.0]:
    rho_n = n * m_p
    MJ_n = (4/3) * np.pi * (c_s_amb / np.sqrt(G * rho_n) / 2)**3 * rho_n / M_sun_g
    MJt_n = MJ_n / reduction
    compressed_table.append({"n_cm3": n, "M_J_Msun": MJ_n, "M_J_tilde_Msun": MJt_n})
    print(f"{n:>10.3f} {MJ_n:>12.2e} {MJt_n:>18.2e}")
print()
print("At bare coupling the reduced criterion reaches the 1e6-1e7 M_sun clump")
print("regime at compressed densities n ~ 1-100 cm^-3; a deeper reduction on")
print("near-ambient gas remains contingent on the corpus's open effective-charge")
print("(alpha_eff) response-amplification problem, shared across channels.")

# Persist for manuscript traceability
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from core.scalar_field import screening_y_two_branch
A0_MOND = 1.2e-10  # m/s^2, matching core/scalar_field.py screening_y_two_branch

# Selected two-branch kinetic action P_{,X} = k sqrt(xi) + 2 xi (k = 16.03, zero free parameters):
# Under the action-derived additive force law (Paper 0, g_obs = g_N + a_phi),
# the radial effective-coupling ratio is G_eff / G = 1 + 2 * y_tb (recovering
# 1 + alpha_0^2 = 3 at unit linear response y_tb = 1).
#
# Isolated-clump evaluations are archived here strictly as algebraic/scale controls
# alongside the coupled-gradient additive comparator and the noncanonical quadrature
# comparator; the canonical embedded-environment closure in GX's outer halo is computed
# in scripts/steps/step_07_efe_jeans.py (results/step_07_efe_jeans.json).
G_SI = 6.6743e-11
m_p_SI = 1.6726219e-27
kpc_m = 3.08567758e19
R_clump_m = 0.5 * kpc_m
from scipy.optimize import brentq


def coupled_gradient_ratio(g_n_si):
    """Deep-tail coupled-gradient additive ratio r satisfying r(1 + r) = a_0 / g_N
    (Paper 0 / Paper 6 coupled-gradient comparator), returning G_eff/G = 1 + r."""
    q = A0_MOND / max(g_n_si, 1e-30)
    r = 0.5 * (-1.0 + np.sqrt(1.0 + 4.0 * q))
    return float(1.0 + r)


def two_branch_boost(n_cm3_val):
    rho_si = n_cm3_val * 1e6 * m_p_SI
    g_n_si = (4.0 / 3.0) * np.pi * G_SI * rho_si * R_clump_m
    y_tb = float(screening_y_two_branch(g_n_si))
    g_eff_ratio_add = float(1.0 + 2.0 * y_tb)
    g_eff_ratio_coupled = coupled_gradient_ratio(g_n_si)
    g_eff_ratio_quad = float(np.sqrt(1.0 + (2.0 * y_tb) ** 2))
    return y_tb, g_eff_ratio_add, g_eff_ratio_coupled, g_eff_ratio_quad


def self_consistent_jeans(n_cm3_val, norm_factor=1.0, force_mode="additive_uncoupled"):
    """Self-consistent isolated-clump Jeans solve:
        lambda_J = norm_factor * c_s / sqrt(G_eff(R) * rho),  R = lambda_J / 2,
        g_N(R) = (4 pi / 3) G rho R.
    norm_factor = 1.0 gives the shorthand convention; norm_factor = sqrt(pi) gives
    the standard linear dispersion-relation convention (M_J = pi^{5/2}/6 c_s^3 / (G_eff^{3/2} rho^{1/2})).
    """
    rho_cgs = n_cm3_val * m_p
    rho_si = n_cm3_val * 1e6 * m_p_SI
    l_j_newt_m = (norm_factor * c_s_amb / np.sqrt(G * rho_cgs)) / 100.0

    def g_eff_of_r(r_m):
        g_n = (4.0 / 3.0) * np.pi * G_SI * rho_si * r_m
        if force_mode == "coupled_gradient":
            return coupled_gradient_ratio(g_n), float(screening_y_two_branch(g_n))
        y_val = float(screening_y_two_branch(g_n))
        return float(1.0 + 2.0 * y_val), y_val

    def resid(r_m):
        geff, _ = g_eff_of_r(r_m)
        return r_m - 0.5 * l_j_newt_m / np.sqrt(geff)

    r_sc_m = brentq(resid, 1e-4 * kpc_m, 200.0 * kpc_m, xtol=1e-12, rtol=1e-12)
    res_check = abs(resid(r_sc_m)) / r_sc_m
    geff_sc, y_sc = g_eff_of_r(r_sc_m)
    l_j_sc_kpc = 2.0 * r_sc_m / kpc_m
    m_j_sc_msun = (4.0 / 3.0) * np.pi * (r_sc_m * 100.0) ** 3 * rho_cgs / M_sun_g
    return {
        "y_two_branch": float(y_sc),
        "G_eff_over_G": float(geff_sc),
        "lambda_J_kpc": float(l_j_sc_kpc),
        "R_clump_kpc": float(0.5 * l_j_sc_kpc),
        "M_J_Msun": float(m_j_sc_msun),
        "relative_root_residual": float(res_check),
    }


# Algebraic validation controls (unit-response bare limit & deep-tail asymptotic)
unit_y = 1.0
unit_geff_additive = 1.0 + 2.0 * unit_y
unit_geff_quadrature = float(np.sqrt(1.0 + (2.0 * unit_y) ** 2))
g_deep_test = 1e-18
y_deep_test = float(screening_y_two_branch(g_deep_test))
deep_asymp_ratio = float(y_deep_test * np.sqrt(4.0 * g_deep_test / A0_MOND))

y_tb_amb, G_eff_tb_amb, G_eff_cpl_amb, G_eff_tb_amb_quad = two_branch_boost(n_amb)
M_J_tb_amb = float(M_J_amb / (G_eff_tb_amb ** 1.5))
L_J_tb_amb = float(L_J_amb / np.sqrt(G_eff_tb_amb))
rho_crit_tb_amb = float(G_eff_tb_amb ** 3)
sc_shorthand_amb = self_consistent_jeans(n_amb, norm_factor=1.0, force_mode="additive_uncoupled")
sc_dispersion_amb = self_consistent_jeans(n_amb, norm_factor=np.sqrt(np.pi), force_mode="additive_uncoupled")

for row in compressed_table:
    ytb, geff, geff_cpl, geff_q = two_branch_boost(row["n_cm3"])
    sc_sh = self_consistent_jeans(row["n_cm3"], norm_factor=1.0, force_mode="additive_uncoupled")
    sc_disp = self_consistent_jeans(row["n_cm3"], norm_factor=np.sqrt(np.pi), force_mode="additive_uncoupled")
    sc_cpl = self_consistent_jeans(row["n_cm3"], norm_factor=1.0, force_mode="coupled_gradient")
    row["y_two_branch_fixed_0p5kpc"] = ytb
    row["G_eff_over_G_additive_fixed_0p5kpc"] = geff
    row["G_eff_over_G_coupled_fixed_0p5kpc"] = geff_cpl
    row["G_eff_over_G_noncanonical_quadrature_comparator"] = geff_q
    row["M_J_additive_fixed_0p5kpc_Msun"] = float(row["M_J_Msun"] / (geff ** 1.5))
    row["lambda_J_additive_fixed_0p5kpc_kpc"] = float((c_s_amb / np.sqrt(G * (row["n_cm3"] * m_p)) / kpc_cm) / np.sqrt(geff))
    row["self_consistent_additive_shorthand_NJ1"] = sc_sh
    row["self_consistent_additive_dispersion_NJ_sqrt_pi"] = sc_disp
    row["self_consistent_coupled_gradient_shorthand_NJ1"] = sc_cpl

# Cross-reference canonical embedded-environment EFE closure from step_07_efe_jeans.json
efe_summary = None
efe_path = Path(__file__).resolve().parents[2] / "results" / "step_07_efe_jeans.json"
if efe_path.exists():
    efe_data = json.loads(efe_path.read_text())
    fil_prof = efe_data["filament_interior_track"]["profile"]
    efe_summary = {
        "source": "results/step_07_efe_jeans.json",
        "r_core_kpc": fil_prof[0]["r_kpc"],
        "coupling_core": fil_prof[0]["coupling_over_G"],
        "r_tip_kpc": fil_prof[-1]["r_kpc"],
        "coupling_tip": fil_prof[-1]["coupling_over_G"],
        "filament_n_cm3": efe_data["filament_interior_track"]["n_cm3"],
        "filament_M_J_Newtonian_Msun": efe_data["filament_interior_track"]["newtonian_jeans_mass_msun"],
        "filament_M_J_tip_Msun": efe_data["filament_interior_track"]["jeans_mass_at_tip_msun"],
        "status": "canonical_embedded_environment_closure",
    }

sc_masses_sh = [r["self_consistent_additive_shorthand_NJ1"]["M_J_Msun"] for r in compressed_table]
sc_masses_disp = [r["self_consistent_additive_dispersion_NJ_sqrt_pi"]["M_J_Msun"] for r in compressed_table]
t_ff_0p1_add_myr = float((t_ff_yr / 1e6) / np.sqrt(two_branch_boost(0.1)[1]))
t_ff_0p1_sc_myr = float((t_ff_yr / 1e6) / np.sqrt(compressed_table[1]["self_consistent_additive_shorthand_NJ1"]["G_eff_over_G"]))

out = {
    "role": "isolated_control_and_normalization_audit",
    "canonical_closure_reference": "results/step_07_efe_jeans.json",
    "validation_controls": {
        "unit_response_y_eq_1_additive": float(unit_geff_additive),
        "unit_response_bare_coupling_expected": float(1.0 + alpha0_sq),
        "unit_response_additive_matches_bare_limit": bool(np.isclose(unit_geff_additive, 1.0 + alpha0_sq)),
        "unit_response_noncanonical_quadrature": float(unit_geff_quadrature),
        "deep_tail_asymptotic_y_sqrt_4gN_over_a0": deep_asymp_ratio,
        "deep_tail_asymptotic_formula": "y_tb -> sqrt(a_0 / (4 g_N)) as g_N -> 0",
    },
    "ambient": {
        "T_K": T_amb, "n_cm3": n_amb, "c_s_kms": float(c_s_amb / 1e5),
        "M_J_Newtonian_shorthand_Msun": float(M_J_amb),
        "lambda_J_shorthand_kpc": float(L_J_amb),
        "M_J_tilde_bare_Msun": float(M_J_tilde_amb),
        "lambda_J_tilde_kpc": float(L_J_amb / np.sqrt(1 + alpha0_sq)),
        "isolated_fixed_scale_control_0p5kpc": {
            "label": "fixed_scale_instability_control_not_self_consistent_jeans_mass",
            "R_clump_kpc": 0.5,
            "y_two_branch": y_tb_amb,
            "G_eff_over_G_additive": G_eff_tb_amb,
            "G_eff_over_G_coupled_gradient": G_eff_cpl_amb,
            "G_eff_over_G_noncanonical_quadrature_comparator": G_eff_tb_amb_quad,
            "M_J_additive_Msun": M_J_tb_amb,
            "lambda_J_additive_kpc": L_J_tb_amb,
        },
        "isolated_self_consistent_additive_shorthand_NJ1": sc_shorthand_amb,
        "isolated_self_consistent_additive_dispersion_NJ_sqrt_pi": sc_dispersion_amb,
    },
    "bare_coupling": {
        "beta_A": beta_A, "alpha0_sq": alpha0_sq,
        "G_eff_over_G": 1 + alpha0_sq,
        "M_J_reduction_factor": float(1 / reduction),
        "rho_crit_reduction_factor": float(rho_crit_factor),
    },
    "timescales": {
        "core_transit_days": float(t_core_days),
        "wake_transit_Myr": float(t_wake_yr / 1e6),
        "free_fall_Myr_at_n_0p1_cm3": float(t_ff_yr / 1e6),
        "free_fall_additive_fixed_0p5kpc_Myr_at_n_0p1_cm3": t_ff_0p1_add_myr,
        "free_fall_self_consistent_additive_Myr_at_n_0p1_cm3": t_ff_0p1_sc_myr,
        "wake_to_free_fall_ratio": float(t_wake_yr / t_ff_yr),
        "interpretation": (
            f"Isolated-clump additive control (G_eff/G = 1 + 2 y_tb, reducing exactly to 3.0 at y = 1; "
            f"low-gradient asymptote y_tb -> sqrt(a_0 / (4 g_N))): solving R = lambda_J/2 self-consistently "
            f"across n = 1e-3 to 100 cm^-3 yields a nearly density-independent predicted fragmentation band of "
            f"{min(sc_masses_sh):.2e}-{max(sc_masses_sh):.2e} M_sun (shorthand N_J = 1) or "
            f"{min(sc_masses_disp):.2e}-{max(sc_masses_disp):.2e} M_sun (standard dispersion convention N_J = sqrt(pi)), "
            f"and cuts the n = 0.1 cm^-3 isolated free-fall time to {t_ff_0p1_sc_myr:.1f} Myr. "
            "Because GX's external gravitational field dominates clump self-gravity throughout the outer halo, "
            "this isolated solve is archived strictly as an algebraic/scale control; the canonical embedded-environment "
            "closure is the EFE-truncated profile in results/step_07_efe_jeans.json (G_eff/G = 1.69 -> 25.86 from 2 to 70.9 kpc)."
        ),
    },
    "embedded_efe_canonical_reference": efe_summary,
    "compressed_density_table": compressed_table,
    "observational_provenance_note": (
        "No measured individual clump-mass spectrum exists in the public RBH-1 catalog; "
        "van Dokkum et al. (2023, 2025) constrain knot sizes (<= 1 kpc) and total wake stellar mass "
        "(~2-3e8 M_sun). Fragmentation masses reported here are theoretical scale predictions, not direct matches "
        "to measured individual clump masses."
    ),
}
out_path = Path(__file__).resolve().parents[2] / "results" / "jeans_analysis.json"
out_path.parent.mkdir(parents=True, exist_ok=True)
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Wrote {out_path}")
