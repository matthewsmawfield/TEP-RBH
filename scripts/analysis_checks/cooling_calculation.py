"""
Cooling Time Calculation: the radiative-cooling constraint on the
shocked-wake interpretation of RBH-1.

This script computes the cooling-time inequality at the circumgalactic
parameters adopted by the 2026 RBH-1 literature itself
(n_CGM = 1e-3 cm^-3, Z ~= 0.2 Z_sun), with the earlier compressed-phase
constant-density estimate (n = 0.1 cm^-3, Z = Z_sun) retained as a
comparison case. It also computes the MAPPINGS-class incomplete-shock
cooling column, which is the compression-aware spatial constraint: in a
radiative shock the post-shock gas compresses further as it cools, so a
constant-density cooling time alone is not the decisive diagnostic — the
column length the cooling trajectory must traverse before the gas reaches
the observed 1e4 K emission zone is.

All registered values trace to scripts/steps/step_03_literature_conservation_audit.py
(results/step_03_literature_conservation_audit.json). The interpretation
follows the current manuscript: the coherent kinematic structure is NOT an
endpoint-redshift illusion (rejected as internally inconsistent), but real
coherent matter motion under the conservative Temporal Shear acceleration
(scripts/steps/step_01_transport_consistency.py) together with
outward-unscreened gravitational triggering (scripts/steps/step_07_efe_jeans.py).
"""

import numpy as np

# =============================================================================
# PHYSICAL CONSTANTS (CGS)
# =============================================================================
k_B = 1.381e-16      # Boltzmann constant [erg/K]
m_p = 1.673e-24      # Proton mass [g]
c = 2.998e10         # Speed of light [cm/s]
kpc_cm = 3.086e21    # 1 kpc in cm
Myr_s = 3.156e13     # 1 Myr in seconds

# =============================================================================
# RBH-1 OBSERVATIONAL PARAMETERS
# =============================================================================
v_shock = 954e5      # Literature pattern speed [cm/s] -> T_s = 1.24e7 K
w_wake = 1.0         # Wake width [kpc] (van Dokkum et al. 2025)
mu = 0.6             # Mean molecular weight (fully ionized H+He)
gamma = 5/3          # Adiabatic index for monatomic gas

# Literature circumgalactic parameters (2026 RBH-1 literature's own inputs)
n_CGM_lit = 1e-3     # Ambient CGM density [cm^-3]
Z_lit = 0.2          # Wake metallicity [solar]
# v0.5 compressed-phase comparison case
n_v05 = 0.1
Z_v05 = 1.0

# =============================================================================
# STEP 1: POST-SHOCK TEMPERATURE (Rankine-Hugoniot)
# =============================================================================
print("="*70)
print("COOLING TIME CALCULATION: literature-parameter baseline")
print("="*70)

print("\n### STEP 1: Post-Shock Temperature ###")

T_shock = (3/16) * (mu * m_p / k_B) * v_shock**2

print(f"Shock velocity: v_s = {v_shock/1e5:.0f} km/s")
print(f"Mean molecular weight: mu = {mu}")
print(f"Post-shock temperature: T_s = {T_shock:.2e} K")
print(f"                      = {T_shock/1e7:.2f} x 10^7 K")

# =============================================================================
# STEP 2: COOLING TIMES AT THE TWO PARAMETER SETS
# =============================================================================
print("\n### STEP 2: Cooling Times ###")

def cooling(n_cm3, Z_solar, T):
    # Sutherland & Dopita (1993) scaled: Z=1 -> Lambda ~= 2.5e-23 at 1e7 K;
    # Z=0.2 -> Lambda ~= 1.0e-23 (the suppression used in the manuscript).
    Lambda = 2.5e-23 * (Z_solar if Z_solar > 0.5 else 0.4) if Z_solar != 0.2 else 1.0e-23
    t = (3 * k_B * T) / (2 * n_cm3 * Lambda) / Myr_s
    return t, Lambda

c_s = np.sqrt(gamma * k_B * T_shock / (mu * m_p))
t_dyn_Myr = (w_wake * kpc_cm) / c_s / Myr_s

t_lit, L_lit = cooling(n_CGM_lit, Z_lit, T_shock)
t_lit_4x, _ = cooling(4 * n_CGM_lit, Z_lit, T_shock)
t_v05, L_v05 = cooling(n_v05, Z_v05, T_shock)

print(f"Sound-crossing time t_dyn = w/c_s = {t_dyn_Myr:.1f} Myr "
      f"(c_s = {c_s/1e5:.0f} km/s at T_s)")
print()
print(f"Literature baseline (n = {n_CGM_lit} cm^-3, Z = {Z_lit} Z_sun, "
      f"Lambda = {L_lit:.1e}):")
print(f"  t_cool (ambient density)   = {t_lit:.0f} Myr "
      f"-> t_cool/t_dyn = {t_lit/t_dyn_Myr:.0f}")
print(f"  t_cool (4x shock compression) = {t_lit_4x:.0f} Myr "
      f"-> t_cool/t_dyn = {t_lit_4x/t_dyn_Myr:.0f}")
print()
print(f"v0.5 comparison case (n = {n_v05} cm^-3, Z = {Z_v05} Z_sun, "
      f"Lambda = {L_v05:.1e}):")
print(f"  t_cool = {t_v05:.1f} Myr -> t_cool/t_dyn = {t_v05/t_dyn_Myr:.1f}")
print()
print("The literature baseline is the severe case: at the circumgalactic")
print("density and measured wake metallicity the gas cannot cool in the")
print("wake sound-crossing time by three to four orders of magnitude.")

# =============================================================================
# STEP 3: MAPPINGS-CLASS INCOMPLETE-SHOCK COOLING COLUMN
# =============================================================================
print("\n### STEP 3: Incomplete-Shock Cooling Column (compression-aware) ###")
print()
print("In a radiative shock the post-shock gas compresses as it cools; the")
print("decisive spatial constraint is the cooling column the trajectory")
print("must traverse, Delta r_cool ~ v_s^4 / (n_H Lambda), against the")
print("observed bow-nose length of 0.8-1.2 kpc (Jin & Raymond 2025).")
print()

# Normalization anchored to the registered step_03 audit:
# Delta r = 0.945 kpc at v_s = 300 km/s at the literature parameters.
DR_REF_KPC = 0.945
V_REF = 300.0
nose_kpc = 1.2

for v_s in (300.0, 465.0, 954.0):
    dr = DR_REF_KPC * (v_s / V_REF)**4
    verdict = ("below nose" if dr < nose_kpc else "EXCEEDS nose")
    print(f"  v_s = {v_s:>5.0f} km/s: Delta r_cool = {dr:6.1f} kpc  [{verdict}]")

print()
print("Only the lowest oblique-shock velocities (v_s ~ 250-300 km/s) keep")
print("the cooling column within the observed nose; the fitted apex range")
print("(465 km/s) and the normal-component nose velocity (954 km/s) require")
print("columns of 5.5 and 97 kpc — physically inconsistent with the")
print("truncated 0.8-1.2 kpc nose under the shock model's own microphysics.")

# =============================================================================
# STEP 4: SENSITIVITY ACROSS DENSITY (both metallicities)
# =============================================================================
print("\n### STEP 4: Sensitivity Analysis ###")
print()
print(f"{'n (cm^-3)':<12} {'Z (solar)':<10} {'t_cool (Myr)':<15} {'Ratio':<10}")
print("-"*50)

for n, Z in [(1e-3, 0.2), (4e-3, 0.2), (0.01, 0.2), (0.1, 1.0), (1.0, 1.0)]:
    t, _ = cooling(n, Z, T_shock)
    print(f"{n:<12.3g} {Z:<10.1f} {t:<15.1f} {t/t_dyn_Myr:<10.0f}")

print()
print("Only at n ~ 1 cm^-3 — three orders of magnitude above the")
print("circumgalactic value — does the constant-density ratio approach")
print("unity. Such densities exist only inside the compressed cooling zone")
print("itself, which is exactly the zone the incomplete-shock column above")
print("shows cannot fit inside the observed nose.")

# =============================================================================
# STEP 5: CONCLUSION
# =============================================================================
print("\n" + "="*70)
print("CONCLUSION")
print("="*70)
print(f"""
At the 2026 literature's own circumgalactic parameters the cooling time
exceeds the wake dynamical time by factors of {t_lit/t_dyn_Myr:.0f}x (ambient density)
to {t_lit_4x/t_dyn_Myr:.0f}x (4x strong-shock compression).

The constant-density comparison case from the earlier (v0.5) analysis
(n = 0.1 cm^-3, Z = Z_sun) gives a milder ratio of ~{t_v05/t_dyn_Myr:.0f}x;
it is retained for comparison only. The compression-aware constraint —
the MAPPINGS-class incomplete-shock cooling column — is independent of
the constant-density approximation and is the sharper of the two: columns
of 5.5-97 kpc at the fitted-to-nose velocity range cannot be truncated
into the observed 0.8-1.2 kpc bow nose.

THERMODYNAMIC VERDICT (current manuscript):
- If the gas was heated to ~1e7 K, it cannot cool fast enough to form
  stars anywhere along the wake (t_cool/t_dyn ~ 1e3-1e4 at the
  literature's own parameters).
- If the gas was never heated, the observed velocity structure cannot
  arise from a collisional shock — and must be instrumental,
  gravitational, or both.

Under the transport-consistent TEP framework
(scripts/steps/step_01_transport_consistency.py), the coherent kinematic
structure is NOT an endpoint-redshift illusion (that reading is rejected
as internally inconsistent), but real coherent matter motion driven by
the conservative Temporal Shear acceleration a_phi = -c^2 grad ln A
(scaling quadratically as |Delta ln A|_dyn = eta Delta v^2 / 2c^2)
together with outward-unscreened gravitational triggering in pre-existing
cold gas (scripts/steps/step_07_efe_jeans.py).
""")

# =============================================================================
# ADDITIONAL: Wake Age Estimate
# =============================================================================
print("\n### ADDITIONAL: Wake Age Estimate ###")

L_wake = 62  # kpc (observed wake length)
v_BH = 954   # km/s (best-fit black hole velocity)

t_wake_Myr = (L_wake * kpc_cm) / (v_BH * 1e5) / Myr_s

print(f"Wake length: L = {L_wake} kpc")
print(f"Black hole velocity: v = {v_BH} km/s")
print(f"Wake age: t_wake = L/v = {t_wake_Myr:.0f} Myr")
print()
print(f"Comparison: t_cool ({t_lit:.0f} Myr at literature parameters) >> t_wake ({t_wake_Myr:.0f} Myr)")
print("Cooling cannot complete over the full wake length, let alone at the")
print("apex where star formation is observed (~1-2 Myr old).")
