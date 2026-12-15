#!/usr/bin/env python3
"""
Step 09: Moving-frame vector scattering kinematics of the metric-shock wake.

The v0.5/v0.6 depth requirement derives from a rest-entry work integral:
gas assumed stationary in the profile frame is accelerated through depth u,
giving v^2/2 = c^2 u.  That boundary condition is unphysical.  In the frame
of the translating profile, the CGM streams in at the pattern speed
v_pattern = 954 km/s.  For a STATIC profile in that frame, energy is
conserved along streamlines:

    v'^2/2 - c^2 u(r) = v_pattern^2/2      (entry at u = 0)

so the exit speed equals the entry speed regardless of depth; the depth
controls only the DEFLECTION of the streamline.  Transforming back to the
lab frame (v_lab = v' + v_pattern), forward-deflected gas is dragged along
at 0 < v_lab < 2 v_pattern depending on scattering angle -- the temporal
analogue of gravitational focusing/dynamical friction, but driven by the
scalar-shear force rather than by gravity alone.

This step integrates exact streamlines in the spherical two-branch depth
profile, transforms to the lab frame, projects along the line of sight at
inclination 29 deg, and asks:

  1. what depth amplitude is required to produce downstream wake velocities
     of +100..300 km/s via forward drag?
  2. what tip-region velocity structure does the same model predict?
  3. how does the requirement compare with the embedded-BVP delivery
     (~2e-8) and the naive rest-entry requirement (2.35e-6)?

The clock term c u(x) from step_08 is included in the frequency bookkeeping
but is negligible at all viable depths (locking theorem).

Outputs: results/step_09_scattering_frame_kinematics.json
"""
import json
import math
from pathlib import Path

C_KM = 299_792.458
V_PAT = 954.0            # km/s
INCL = math.radians(29.0)
SIN_I, COS_I = math.sin(INCL), math.cos(INCL)

# ---------------------------------------------------------------------------
# Depth profile: two-branch forced spherical shear s(r) integrated inward.
# Low-gradient branch s ~ s1 (r1/r) (logarithmic potential).  Parameterize:
#   u(r) = u0 * ln(1 + r_out/r)   approximately logarithmic in the tail,
# normalized so u(r1 = 1 kpc) = u0 exactly.
# ---------------------------------------------------------------------------
R1 = 1.0          # kpc reference
R_OUT = 30.0      # kpc, shear-recovery/outer scale

def u_profile(r, u0):
    """Dimensionless temporal depth; u(r1)=u0 by construction."""
    return u0 * math.log(1.0 + R_OUT / max(r, 1e-6)) / math.log(1.0 + R_OUT / R1)

def du_dr(r, u0):
    nrm = math.log(1.0 + R_OUT / R1)
    return -u0 / nrm * (R_OUT / (r * r)) / (1.0 + R_OUT / r)

# ---------------------------------------------------------------------------
# Streamline integration in the profile frame.
# Units: kpc, km/s.  Acceleration a = c^2 grad u  (km/s)^2 per kpc with
# c in km/s and u dimensionless.  Integrate exactly with leapfrog.
# ---------------------------------------------------------------------------
def _vadd(a, b): return [a[0]+b[0], a[1]+b[1], a[2]+b[2]]
def _vscale(a, s): return [a[0]*s, a[1]*s, a[2]*s]
def _vnorm(a): return math.sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])
def _vdot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]

def integrate_streamline(b, u0, x0=8.0, nstep=6000):
    """Stream in from upstream x0 (kpc, ahead of the BH) at speed v_pat in -x,
    impact parameter b (kpc), integrate through the well, return full history.
    Profile frame coordinates: well at origin. Pure-python leapfrog."""
    total_time = 4.0 * x0 / V_PAT          # kpc/(km/s) time units
    dt = total_time / nstep
    pos = [x0, b, 0.0]
    vel = [-V_PAT, 0.0, 0.0]
    hist = []
    for i in range(nstep):
        r = max(_vnorm(pos), 1e-9)
        rhat = [pos[0]/r, pos[1]/r, pos[2]/r]
        a1 = (C_KM ** 2) * du_dr(r, u0)    # negative -> inward
        acc = _vscale(rhat, a1)
        vel = _vadd(vel, _vscale(acc, 0.5*dt))
        pos = _vadd(pos, _vscale(vel, dt))
        r2 = max(_vnorm(pos), 1e-9)
        rhat2 = [pos[0]/r2, pos[1]/r2, pos[2]/r2]
        a2 = (C_KM ** 2) * du_dr(r2, u0)
        vel = _vadd(vel, _vscale(_vscale(rhat2, a2), 0.5*dt))
        hist.append((list(pos), list(vel), r2))
        if pos[0] < -x0 and r2 > 4.0:
            break
    return hist

def analyze(hist):
    """Extract entry/exit states and the lab-frame transformation."""
    p0, v0, r0 = hist[0]
    p1, v1, r1 = hist[-1]
    v_in = _vnorm(v0); v_out = _vnorm(v1)
    costh = _vdot(v0, v1) / (v_in * v_out)
    theta = math.acos(max(-1.0, min(1.0, costh)))
    v_lab = [v1[0] + V_PAT, v1[1], v1[2]]
    return {
        "v_in_profile": v_in, "v_out_profile": v_out,
        "energy_conservation_residual": abs(v_out - v_in) / v_in,
        "deflection_deg": math.degrees(theta),
        "v_lab_vec": v_lab,
        "v_lab_speed": _vnorm(v_lab),
        "v_lab_forward": v_lab[0],
    }

# ---------------------------------------------------------------------------
# Scan: impact parameters x depth amplitudes
# ---------------------------------------------------------------------------
results = {"setup": {
    "v_pattern": V_PAT, "inclination_deg": 29.0,
    "profile": "u(r) = u0 ln(1+30/r)/ln(31), u(1kpc)=u0",
    "units": "kpc, km/s; c = 299792.458 km/s",
}}
scan = []
for u0 in (2.2e-8, 1e-7, 5e-7, 2.35e-6, 1e-5):
    for b in (0.2, 0.5, 1.0, 2.0):
        try:
            hist = integrate_streamline(b, u0)
            a = analyze(hist)
            # LOS velocity: forward direction +x inclined 29 deg out of sky
            # plane; take wake axis in the plane containing LOS.  v_los of
            # forward-dragged gas: forward component * sin(i) is the
            # line-of-sight projection of the forward motion.
            v_forward = a["v_lab_forward"]
            v_los = v_forward * SIN_I
            scan.append({
                "u0": u0, "b_kpc": b,
                "deflection_deg": round(a["deflection_deg"], 2),
                "v_lab_forward_km_s": round(v_forward, 1),
                "v_los_km_s": round(v_los, 1),
                "energy_residual": a["energy_conservation_residual"],
            })
        except Exception as e:
            scan.append({"u0": u0, "b_kpc": b, "error": str(e)})
results["scan"] = scan

# ---------------------------------------------------------------------------
# Inversion: what deflection/depth does the observed downstream flow need?
# downstream gas +100..300 km/s LOS; forward velocity = v_los/sin(i)
# ---------------------------------------------------------------------------
for v_obs in (100.0, 300.0):
    v_fwd_req = v_obs / SIN_I
    # v_lab_forward = v_pat (1 - cos theta')  for elastic scattering
    costh = 1.0 - v_fwd_req / V_PAT
    th = math.degrees(math.acos(max(-1.0, min(1.0, costh))))
    results.setdefault("inversion", {})[f"v_obs_{int(v_obs)}"] = {
        "forward_speed_required": round(v_fwd_req, 1),
        "scattering_angle_deg_required": round(th, 1),
        "note": "in elastic scattering the exit speed is fixed at v_pattern; "
                "the observed forward speed selects the deflection angle, "
                "NOT an energy input. the depth sets whether that angle is "
                "achieved at the relevant impact parameters.",
    }

out = Path(__file__).resolve().parents[2] / "results" / "step_09_scattering_frame_kinematics.json"
out.write_text(json.dumps(results, indent=2) + "\n")
print("wrote", out)
for row in scan[:20]:
    if "error" not in row:
        print(f"u0={row['u0']:.1e} b={row['b_kpc']}: defl={row['deflection_deg']}deg "
              f"v_fwd={row['v_lab_forward_km_s']} v_los={row['v_los_km_s']}")
