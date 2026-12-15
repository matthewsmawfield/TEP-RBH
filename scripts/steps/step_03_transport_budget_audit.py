#!/usr/bin/env python3
"""Transport energy/momentum budget audit for the moving-well reading of RBH-1.

Audit question (corpus review of v0.5, transport gate): the coherent wake
gas carries kinetic energy and momentum far in excess of the black hole's
translational supply.  Total conservation demands a closed channel.  Four
channels are audited quantitatively:

  A. Black-hole translational deceleration (drag).
  B. Scalar-field inventory (the well as a reservoir).
  C. Ambient-landscape conduit (momentum/energy flux through the nonlinear
     cross-coupling at the boundary of the moving configuration).
  D. Host-galaxy potential (the mundane channel open to both models).

Physics of the bookkeeping
--------------------------
Lab frame, CGM at rest, black hole translating at v = 954 km/s.  In the
quasi-static regime certified for the two-branch sector (longitudinal
static propagation v_par^2 = Z_par/Z_perp in [2,3] c^2, cosmological
timelike c_s^2 in [1/3,1/2]; Paper 0 step_61), the medium responds at
order c while the source moves at v/c ~ 3.2e-3, so the temporal well
translates without structural evolution: u(x,t) = U(x - v t).

Gas trapped in the translating well ends comoving with the source.  In
the moving frame the same gas entered with kinetic energy (1/2) v^2 per
unit mass and must radiate the fraction exceeding the well-depth binding
energy to remain trapped:

    eps_rad / m = (1/2)(v^2 - v_esc^2),   v_esc^2 = 2 c^2 |Delta ln A|

i.e. radiation is a mandatory companion of capture, not an optional
ingredient, and the radiated energy adds to the lab-frame budget that
the source of the well's motion must supply:

    lab-frame cost per unit trapped mass = (1/2) v_coh^2 + eps_rad/m .

The momentum budget is frame-independent in the non-relativistic limit:
trapped gas carries momentum m v_coh that was initially zero.  Neither
radiation nor geometry changes this ledger.

Channel C capacity is bounded by the ambient scalar energy flux: the
landscape's shear-component energy density is at most of order the
dark-energy scale rho_Lambda c^2, and energy cannot cross a surface
faster than the medium propagation speed (~c), giving the upper
capacity P_cap ~ rho_Lambda c^3 A with A the well cross-section.  The
extractable fraction (the nonlinear cross-coupling efficiency) is the
quantity the embedded boundary-value solve must eventually supply;
this audit outputs the efficiency the observation REQUIRES, which is
the falsifiable content.

Channel B inventory uses the corpus scalar shell-energy estimate
E_phi ~ 2.9e4 Msun c^2 evaluated at the REQUIRED depth 2.35e-6, and
rescales as depth^2 to the kinetic-only point-mass depth 7.9e-8
(step_02).  The field momentum inventory of a translating lump is
P_phi ~ E_phi v / c^2 (standard translating-configuration result).

All inputs are observational anchors or corpus-derived constants;
no synthetic observations are produced.  Output:
results/step_03_transport_budget_audit.json
"""
import json
from pathlib import Path

import numpy as np

# ---------------------------------------------------------------------------
# constants
# ---------------------------------------------------------------------------
C = 2.998e8              # m/s
MSUN = 1.989e30          # kg
PC = 3.086e16            # m
KPC = 1e3 * PC
MYR = 1e6 * 3.156e7      # s
MSUN_C2_J = MSUN * C**2  # J per Msun c^2
W_TO_ERGS = 1e7          # erg/s per W

# cosmological energy density scale (Omega_Lambda rho_crit c^2, H0=70)
H0 = 70.0 * 1e3 / 3.086e22           # s^-1
G = 6.674e-11
RHO_CRIT = 3 * H0**2 / (8 * np.pi * G)     # kg/m^3
OMEGA_L = 0.7
EPS_LAMBDA = OMEGA_L * RHO_CRIT * C**2     # J/m^3, ambient dark-energy scale

# ---------------------------------------------------------------------------
# observational anchors (van Dokkum et al. 2025; manuscript Table)
# ---------------------------------------------------------------------------
V_BH = 954e3             # m/s, pattern speed (954 +110/-126)
V_SPAN = 650e3           # m/s, coherent velocity span
M_BH = 2e7               # Msun
L_WAKE = 62              # kpc
T_WAKE = L_WAKE * KPC / V_BH / MYR   # Myr
# gas mass in coherent motion: manuscript/vdD entrained mass anchor is the
# stellar mass itself (M* ~ 3e8, the 100%-SFE coincidence); scan around it
M_GAS_SCAN = [3e8, 1e9, 3e9]         # Msun
# coherent mean velocity: span/2 conservative to span upper end
V_COH_SCAN = [325e3, 500e3]

# depth values (step_02): kinetic-only point-mass vs required
DEPTH_REQUIRED = 2.35e-6         # eta = 1 rest-entry
DEPTH_POINTMASS = 7.9e-8         # bare baryonic two-branch halo
E_PHI_REQUIRED = 2.9e4           # Msun c^2, corpus shell estimate at required depth
# field energy scales as depth^2 (energy quadratic in gradient)
E_PHI_POINTMASS = E_PHI_REQUIRED * (DEPTH_POINTMASS / DEPTH_REQUIRED)**2


def budgets(m_gas, v_coh):
    """Required lab-frame budgets for coherent gas mass m_gas [Msun]
    moving at mean v_coh [m/s]."""
    ke = 0.5 * m_gas * (v_coh / C)**2                # Msun c^2
    p = m_gas * v_coh / 1e3                          # Msun km/s
    # trapping radiative cost per unit mass in the moving frame:
    # eps/m = 0.5 (v_stream^2 - v_esc^2); scan the two depth values
    out = {"ke_msun_c2": ke, "p_msun_km_s": p}
    for tag, depth in [("required", DEPTH_REQUIRED), ("pointmass", DEPTH_POINTMASS)]:
        v_esc2 = 2 * depth * C**2
        eps_rad = 0.5 * max(V_BH**2 - v_esc2, 0.0)   # J/kg SI-ish (m^2/s^2)
        e_rad = m_gas * MSUN * eps_rad / MSUN_C2_J   # Msun c^2
        out[f"e_rad_{tag}"] = e_rad
        out[f"v_esc_{tag}_km_s"] = np.sqrt(v_esc2) / 1e3
        out[f"total_cost_{tag}"] = ke + e_rad
    return out


def channel_A(m_gas, v_coh):
    """Black-hole translational supply."""
    ke_bh = 0.5 * M_BH * (V_BH / C)**2     # Msun c^2
    p_bh = M_BH * V_BH / 1e3               # Msun km/s
    b = budgets(m_gas, v_coh)
    return {
        "ke_bh_msun_c2": ke_bh,
        "p_bh_msun_km_s": p_bh,
        "energy_cover_fraction": ke_bh / b["total_cost_required"],
        "momentum_cover_fraction": p_bh / b["p_msun_km_s"],
        "note": ("even TOTAL braking of the black hole covers at most these "
                 "fractions; the black hole is observed still moving at 954 km/s, "
                 "so the realized fraction is far smaller"),
    }


def channel_B(v_coh):
    """Scalar-field inventory of the translating well."""
    for tag, e_phi in [("at_required_depth", E_PHI_REQUIRED),
                       ("at_pointmass_depth", E_PHI_POINTMASS)]:
        pass
    res = {}
    for tag, e_phi in [("at_required_depth", E_PHI_REQUIRED),
                       ("at_pointmass_depth", E_PHI_POINTMASS)]:
        p_phi = e_phi * V_BH / 1e3  # Msun km/s  (E v/c^2 with E in Msun c^2)
        res[tag] = {
            "e_phi_msun_c2": e_phi,
            "p_phi_msun_km_s": p_phi,
        }
    return res


def channel_C_power(m_gas, v_coh):
    """Ambient-conduit capacity vs required mean power."""
    b = budgets(m_gas, v_coh)
    t_sec = T_WAKE * MYR
    p_req = b["total_cost_required"] * MSUN_C2_J / t_sec   # W
    for r_kpc in [1.0]:
        area = np.pi * (r_kpc * KPC)**2
        p_cap = EPS_LAMBDA * C * area                    # W (flux epsilon*c over area)
    return {
        "power_required_W": p_req,
        "power_required_erg_s": p_req * W_TO_ERGS,
        "conduit_capacity_W": p_cap,
        "conduit_capacity_erg_s": p_cap * W_TO_ERGS,
        "headroom": p_cap / p_req,
        "required_coupling_efficiency": p_req / p_cap,
        "note": ("capacity assumes order-unity extraction of the ambient "
                 "energy flux through the full 1-kpc cross-section at speed c; "
                 "the actual nonlinear cross-coupling efficiency is what the "
                 "embedded solve must determine. The required efficiency is the "
                 "falsifiable output."),
    }


def channel_D(v_coh):
    """Host-potential sign audit: gas accelerated along the escape direction
    climbs OUT of the host potential, so the host cannot supply the coherent
    motion -- it subtracts.  Quantify the host deceleration over the wake."""
    out = {}
    for vc_host in [200e3, 300e3]:
        # isothermal-ish host: Delta Phi = vc^2 ln(r2/r1) across 30-92 kpc
        dphi = vc_host**2 * np.log(92 / 30)         # (m/s)^2
        v_dec = np.sqrt(2 * dphi)                    # velocity decrement scale
        out[f"vc_{vc_host/1e3:.0f}"] = {
            "host_climb_decrement_km_s": v_dec / 1e3,
            "sign": "opposes coherent outward motion",
        }
    out["note"] = ("if the wake is directed away from the host, host gravity "
                   "DECELERATES outward-moving gas by this scale; the host "
                   "cannot be the source of the coherent budget in either model")
    return out


def main():
    out = {
        "audit": "transport energy/momentum budget for the moving-well reading",
        "anchors": {
            "v_bh_km_s": V_BH / 1e3, "v_span_km_s": V_SPAN / 1e3,
            "m_bh_msun": M_BH, "l_wake_kpc": L_WAKE,
            "t_wake_myr": T_WAKE,
            "depth_required": DEPTH_REQUIRED,
            "depth_pointmass": DEPTH_POINTMASS,
        },
        "conduit_physics": {
            "eps_lambda_J_m3": EPS_LAMBDA,
        },
    }
    scan = {}
    for m_gas in M_GAS_SCAN:
        for v_coh in V_COH_SCAN:
            key = f"M{m_gas:.0e}_v{v_coh/1e3:.0f}"
            b = budgets(m_gas, v_coh)
            entry = dict(b)
            entry["channel_A"] = channel_A(m_gas, v_coh)
            entry["channel_C"] = channel_C_power(m_gas, v_coh)
            # channel B comparison at this mass
            cb = channel_B(v_coh)
            entry["channel_B_momentum_cover"] = {
                tag: cb[tag]["p_phi_msun_km_s"] / b["p_msun_km_s"]
                for tag in cb
            }
            entry["channel_B_energy_cover"] = {
                tag: cb[tag]["e_phi_msun_c2"] / b["total_cost_required"]
                for tag in cb
            }
            scan[key] = entry
    out["scan"] = scan
    out["channel_D"] = channel_D(500e3)
    out["verdict_logic"] = {
        "channel_A": "decisively insufficient (cover fractions << 1 even at total braking)",
        "channel_B": "decisively insufficient as a reservoir",
        "channel_C": "not excluded by capacity; falsifiable content is the required coupling efficiency",
        "channel_D": "wrong sign for outward-directed wake",
        "decisive_next_step": ("nonlinear cross-coupling efficiency from the embedded "
                               "boundary-value solve; if the realized efficiency falls below "
                               "the required value, the coherent-motion reading fails independent "
                               "of the amplitude audit"),
    }

    dest = Path(__file__).resolve().parents[2] / "results" / "step_03_transport_budget_audit.json"
    dest.write_text(json.dumps(out, indent=2))
    print("wrote", dest)
    # compact console summary
    for key, e in scan.items():
        print(f"{key}: cost={e['total_cost_required']:.0f} Msun c2 "
              f"A-cover={e['channel_A']['energy_cover_fraction']:.3f} "
              f"Bp-cover={e['channel_B_momentum_cover']['at_pointmass_depth']:.2e} "
              f"C-eff-req={e['channel_C']['required_coupling_efficiency']:.2e} "
              f"P_req={e['channel_C']['power_required_erg_s']:.2e} erg/s")


if __name__ == "__main__":
    main()
