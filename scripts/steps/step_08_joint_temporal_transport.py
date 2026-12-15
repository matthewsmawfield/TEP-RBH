#!/usr/bin/env python3
"""
Step 08: Joint temporal-kinematic decomposition of the RBH-1 frequency shifts.

Canonical TEP is a static-geometry theory: there is no expanding space, so
every frequency shift is either (a) kinetic Doppler of the emitting gas or
(b) a clock-rate (temporal) ratio between emission and reception endpoints,
with a further (c) propagation contribution if the field is time-dependent
along the photon path.  v0.5/v0.6 correctly retired the pure endpoint
assignment but then treated the observed span as purely kinetic.  This step
implements the correct joint forward model:

    nu_obs/nu_0 = (A(x_emit)/A_obs) * (1 - v_los/c)  + propagation term

    A(x) = exp(beta_A u(x)),  beta_A = -1   (deeper well -> slower clock)

KEY STRUCTURAL QUESTION (the "free lunch" test): can part of the observed
velocity span be temporal rather than kinetic, relaxing the acceleration
budget?  The answer is constrained by an exact locking relation.  For gas
transiting ballistically through the moving profile (steady state in the
profile frame), energy conservation gives

    v'^2/2 - c^2 u = const   =>   v_kin ~ c sqrt(2u),

while the clock shift scales as c u.  Their ratio is

    clock/kinetic = sqrt(u/2) ~ 1.1e-3 at u = 2.35e-6,

so for ANY ballistically transiting emitter the temporal term is negligible
at dynamically viable depths.  The channels that could break the locking
are computed explicitly:

  1. ballistic locking (exact, energy conservation in static profile frame);
  2. non-ballistic emitters: gas decelerated by shocks/entrainment while
     still at depth -- clock term survives while kinetic term is erased;
  3. propagation through the moving (time-dependent) well: integrated
     Sachs-Wolfe analogue  d(nu)/nu ~ (v_pattern/c) * du along the path;
  4. limb-to-limb common-mode cancellation across the tip.

Outputs: results/step_08_joint_temporal_transport.json
"""
import json
import math
from pathlib import Path

C = 299_792.458          # km/s
V_PATTERN = 954.0        # km/s (published bow-shock pattern speed)
INCL_DEG = 29.0          # inclination out of sky plane toward observer
V_BLUE, V_RED = -600.0, 50.0   # km/s, published tip endpoints
DEPTH_REQ_REST = 2.35e-6       # rest-entry dynamical depth (step_01)

# ---------------------------------------------------------------------------
# 1. The locking theorem, evaluated exactly
# ---------------------------------------------------------------------------
# ballistic: v_kin = c sqrt(2u) for rest entry; clock term = c u (in velocity
# units).  ratio = sqrt(u/2).
def locking(u):
    v_kin = C * math.sqrt(2.0 * u)
    v_clock = C * u
    return {"u": u, "v_kin_km_s": v_kin, "v_clock_km_s": v_clock,
            "clock_over_kinetic": v_clock / v_kin}

lock_table = [locking(u) for u in (2.35e-6, 1e-5, 1e-4, 1e-3)]
# depth at which clock term alone supplies the observed 300 km/s downstream
# plateau (pure temporal reading -- the retired endpoint regime):
u_for_300 = 300.0 / C
# acceleration inconsistency of that depth: ballistic speed at that depth
v_ballistic_at_u300 = C * math.sqrt(2.0 * u_for_300)

# ---------------------------------------------------------------------------
# 2. Non-ballistic emitter channel (the only surviving temporal channel)
# ---------------------------------------------------------------------------
# Gas that shocked/entrained and slowed while still at depth u emits with
# clock shift c u but small kinetic velocity.  For this to supply even
# 100 km/s of the observed shift the depth must be u = 100/c = 3.3e-4 --
# two orders of magnitude above the dynamical requirement (2.35e-6) and in
# the falsified endpoint regime.  Quantify: what depth would be needed for
# the clock term to supply fraction f of the observed span?
span = V_RED - V_BLUE   # 650 km/s
clock_share = {}
for frac in (0.1, 0.5, 1.0):
    u_need = frac * span / C
    clock_share[f"frac_{frac}"] = {
        "u_required": u_need,
        "ballistic_speed_at_that_depth_km_s": C * math.sqrt(2.0 * u_need),
        "ratio_to_dynamical_depth": u_need / DEPTH_REQ_REST,
    }

# ---------------------------------------------------------------------------
# 3. Propagation (moving-field / ISW-analogue) channel
# ---------------------------------------------------------------------------
# The well translates at v_pattern; a photon crossing the depth gradient in
# the lab frame samples a time-dependent field.  For a well u(x - v t),
# du/dt = -v . grad u, and the frequency perturbation is of order
#   dz_prop ~ (v_pattern/c) * u_depth  (per crossing of the gradient)
# independent of path length for a thin crossing.
isw = {}
for u in (2.35e-6, 1e-5):
    isw[f"u_{u:.1e}"] = {
        "dz_prop": (V_PATTERN / C) * u,
        "km_s": (V_PATTERN / C) * u * C,
    }

# ---------------------------------------------------------------------------
# 4. Limb-to-limb common-mode structure across the tip
# ---------------------------------------------------------------------------
# The two endpoints (-600, +50) sit on opposite sides of the bow.  If both
# are at similar depth, the clock term is common-mode and cancels from the
# SPAN; it shifts only the midpoint.  Conversely, a depth difference across
# the tip contributes to the span.  Required midpoint in pure kinetics vs
# observed:
mid_obs = 0.5 * (V_RED + V_BLUE)          # -275 km/s
# for the clock term to shift the midpoint by dm, need common depth
# u = dm/c; sign: observed midpoint is blueshifted, requiring u < 0
# (faster clocks) -- impossible inside a well.
midpoint_test = {
    "midpoint_observed_km_s": mid_obs,
    "clock_explanation_requires_negative_depth_u": mid_obs / C,
    "physical": False,
    "note": "well depths are positive (slower clocks, redward shift); the "
            "blueshifted midpoint cannot be a clock effect, constraining "
            "the decomposition rather than freeing it",
}

# ---------------------------------------------------------------------------
# 5. What the joint model does change: the self-consistent velocity target
# ---------------------------------------------------------------------------
# Observed shift at a point = v_los + c u(x) (redshift-positive).  For
# ballistically transiting gas, v_los itself is set by u through energy
# conservation in the profile frame -- but TRANSFORMED to the lab frame,
# with projection.  Along the downstream axis in the thin-wake limit:
#   profile-frame exit speed = v_pattern (energy conservation, 1D pass-through
#   with small deflection), lab speed ~ 0 for undeflected transit and up to
#   ~2 v_pattern sin^2(theta'/2) for forward deflection.
# The joint decomposition therefore predicts a CHARACTERISTIC SIGN PATTERN:
#   - downstream wake: lab-frame kinetic velocity small (near-stationary
#     for axial transit) -> observed redshift dominated by clock term
#     c u(x), which is tiny at viable depths -> PREDICTION: downstream
#     velocities should be SMALLER than the kinetic-only reading, with the
#     deficit measurable.  Equivalently: if downstream gas is observed at
#     +100..300 km/s and clocks contribute negligibly, the gas really is
#     moving -- and that motion then requires the energy budget after all.
# This is the model's sharp output: the decomposition CONSTRAINS rather
# than relieves, except in the shocked-emitter channel.
verdict = {
    "locking_theorem": "for ballistic transit, clock/kinetic = sqrt(u/2); "
                       "at any dynamically viable depth (u <~ 1e-5) the "
                       "clock term is < 0.4% of the kinetic term",
    "free_lunch_exists_for_ballistic_gas": False,
    "surviving_temporal_channels": {
        "shocked_or_in_situ_emitters": "requires u ~ 3.3e-4 per 100 km/s, "
            "i.e. endpoint-regime depths already excluded by the "
            "acceleration argument; not viable for the wake gas",
        "propagation_isw": "~1e-2 km/s at viable depths; negligible",
        "midpoint_asymmetry": "sign-forbidden (would require negative depth)",
    },
    "positive_output": "the joint decomposition is a CONSTRAINT, not a "
        "loophole: downstream redshifts of +100..300 km/s must then be "
        "mostly kinetic, which (a) confirms real bulk motion in the wake, "
        "(b) keeps the energy-transport audit mandatory, and (c) makes the "
        "depth requirement scale with the CORRECTED velocity step -- so "
        "the pre-registered re-reduction remains the decisive measurement",
    "sign_pattern_prediction": {
        "clock_term_direction": "always redward (positive depth)",
        "implication": "any blueshifted component is unambiguously kinetic "
            "approach motion; the -600 km/s component cannot be temporal, "
            "so at least ~600 km/s of real line-of-sight kinetic shear "
            "exists at the tip regardless of decomposition",
    },
}

out = {
    "step": "step_08_joint_temporal_transport",
    "locking_table": lock_table,
    "pure_temporal_reading_of_300km_s_plateau": {
        "u_required": u_for_300,
        "ballistic_speed_inconsistency_km_s": v_ballistic_at_u300,
        "verdict": "retired endpoint regime; inconsistent with transport",
    },
    "clock_share_requirements": clock_share,
    "propagation_channel": isw,
    "midpoint_test": midpoint_test,
    "verdict": verdict,
}

target = Path(__file__).resolve().parents[2] / "results" / "step_08_joint_temporal_transport.json"
target.write_text(json.dumps(out, indent=2) + "\n")
print("wrote", target)
print("locking at u=2.35e-6:", lock_table[0])
print("u needed for clock to supply 50% of span:",
      clock_share["frac_0.5"]["u_required"],
      "=> ballistic speed", round(clock_share["frac_0.5"]["ballistic_speed_at_that_depth_km_s"]), "km/s")
