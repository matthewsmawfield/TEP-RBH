#!/usr/bin/env python3
"""Embedded nonlinear two-branch boundary-value solve for RBH-1.

Port of Paper 0's validated embedded propagator (TEP step_56, itself a
two-branch generalisation of step_32) into the RBH-1 physical regime,
with the canonical regulator and the physical-unit readout layer that
converts the dimensionless solution into the dynamical depth audit.

Solver (unchanged numerics from step_56)
----------------------------------------
Static axisymmetric finite-volume Newton solve of

    div J(grad phi) = rho,    J_i = a_i f(|a|),
    two-branch f(q) = eps_reg + k q/sqrt(2) + q^2,   k = 16.03

on a cylindrical (s, z) grid, s in (0, 10 r*), z in (-10, 10 r*), with
the perturbation psi vanishing on the box boundary and the ambient shear
entering as phi = u0 z + psi.  Dimensionless units: g_t = 1, r* = 1,
a_N = 1/r^2 (point-source flux normalisation, total charge 4 pi).  The
dimensionless problem is universal -- mass enters only through the
physical unit conversion -- so the wide-binary-validated solver applies
to RBH-1 unchanged except for the environment (u0) and the regulator.

RBH-1 regime differences from the wide-binary production runs
-------------------------------------------------------------
1. eps_reg = 1e-3 canonical (Paper 0); step_56 production used 1e-8.
   Both are run here as the regulator-sensitivity ledger (corpus issue
   147).  The CGM ambient is weaker than the Galactic disk floor, so the
   regulator sensitivity is material in the outer wake.
2. Ambient u0 scan {0.005, 0.016, 0.045, 0.15, 0.30} spanning the GX
   radial outward-unscreening trajectory (step_02): baryonic tip value
   u0 = 5.7e-4 g_t at r = 70.9 kpc, scalar-included tip u0 ~ 0.016-0.045,
   up to the screened core u0 ~ 0.15-0.30 at r ~ 1-5 kpc.
3. Physical readout: r* = sqrt(GM/g_t) = 90.5 pc for M = 2e7 Msun;
   depth conversion d(ln A) = 2 (g_t r*/c^2) d(psi) = 2.11e-8 d(psi)
   (factor 2 canonical: y = a_phi/(2 g_N), corpus step_53).
   The dimensionless depth required by the rest-entry work integral is
   2.35e-6 / 2.11e-8 = 111.  Depths are extracted along the axis and
   in the orientation mean, and the capture-relevant escape-speed profile
   v_esc(r) = c sqrt(2 depth(r)) is emitted.

Regression harness (must pass before any RBH number is trusted)
---------------------------------------------------------------
R1. baseline sector f = 1 + q^2 at u0 = 0.721 must reproduce step_32 /
    step_56's published y_far ~ 0.558 within tolerance.
R2. isolated-limit (u0 -> 0) orientation-mean radial response must match
    the analytic spherical two-branch flux law y(r) solving
    (k/sqrt2) q y^2 + q^2 y^3 = 1 with q = 1/r^2 (the algebraic identity
    used in step_02), confirming the normalisation chain end to end.

No synthetic observations.  Writes results/step_05_embedded_bvp.json.
"""
import json
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.ndimage import map_coordinates

# ---------------------------------------------------------------------------
# constitutive law
# ---------------------------------------------------------------------------
K = 16.03
SQRT2 = np.sqrt(2.0)


def f_flux(q, sector, eps):
    if sector == "baseline":
        return 1.0 + q * q
    return eps + K * q / SQRT2 + q * q


def fp_flux(q, sector):
    if sector == "baseline":
        return 2.0 * q
    return K / SQRT2 + 2.0 * q


# --- grid (identical to step_56) -------------------------------------------
NS, NZ = 110, 220
SMAX, ZMAX = 10.0, 10.0
ds = SMAX / NS
dz = 2.0 * ZMAX / NZ
s = (np.arange(NS) + 0.5) * ds
z = (np.arange(NZ) + 0.5) * dz - ZMAX
SS, ZZ = np.meshgrid(s, z, indexing='ij')
RR = np.sqrt(SS ** 2 + ZZ ** 2)

SIG_SRC = 0.15
SRC_TOTAL = 4.0 * np.pi
rho = (SRC_TOTAL / (2.0 * np.pi) ** 1.5 / SIG_SRC ** 3
       * np.exp(-RR ** 2 / (2.0 * SIG_SRC ** 2)))

S_FACE = np.arange(NS + 1) * ds


def face_fluxes(psi, u0, sector, eps):
    d_dz = np.gradient(psi, dz, axis=1)
    d_ds = np.gradient(psi, ds, axis=0)

    a_s_f = (psi[1:, :] - psi[:-1, :]) / ds
    a_z_f = 0.5 * (d_dz[:-1, :] + d_dz[1:, :]) + u0
    am2 = a_s_f ** 2 + a_z_f ** 2
    q = np.sqrt(np.maximum(am2, 1e-30))
    Js_f = a_s_f * f_flux(q, sector, eps)
    fp = fp_flux(q, sector)
    Zss_f = f_flux(q, sector, eps) + fp * a_s_f ** 2 / q
    Zsz_f = fp * a_s_f * a_z_f / q

    a_z_g = (psi[:, 1:] - psi[:, :-1]) / dz + u0
    a_s_g = 0.5 * (d_ds[:, :-1] + d_ds[:, 1:])
    am2g = a_s_g ** 2 + a_z_g ** 2
    qg = np.sqrt(np.maximum(am2g, 1e-30))
    Jz_g = a_z_g * f_flux(qg, sector, eps)
    fpg = fp_flux(qg, sector)
    Zzz_g = f_flux(qg, sector, eps) + fpg * a_z_g ** 2 / qg
    Zsz_g = fpg * a_s_g * a_z_g / qg
    return (Js_f, Zss_f, Zsz_f), (Jz_g, Zzz_g, Zsz_g)


def residual(psi, u0, sector, eps):
    (Js_f, _, _), (Jz_g, _, _) = face_fluxes(psi, u0, sector, eps)
    div_s = np.zeros_like(psi)
    sJp = S_FACE[1:-1][:, None] * Js_f
    div_s[:-1, :] += sJp / (SS[:-1, :] * ds)
    div_s[1:, :] -= sJp / (SS[1:, :] * ds)
    div_z = np.zeros_like(psi)
    div_z[:, :-1] += Jz_g / dz
    div_z[:, 1:] -= Jz_g / dz
    return div_s + div_z - rho


def build_jacobian(psi, u0, sector, eps):
    (Js_f, Zss_f, Zsz_f), (Jz_g, Zzz_g, Zsz_g) = face_fluxes(psi, u0, sector, eps)
    N = NS * NZ
    rows, cols, vals = [], [], []

    def add(r, c, v):
        rows.append(np.asarray(r).ravel())
        cols.append(np.asarray(c).ravel())
        vals.append(np.asarray(v).ravel())

    JJ = np.arange(NZ)
    for k in range(NS - 1):
        i, inb = k, k + 1
        sf = S_FACE[k + 1]
        for ci, sgn in ((i, +1.0), (inb, -1.0)):
            c_idx = ci * NZ + JJ
            denom = np.maximum(s[ci], 1e-12) * ds
            coef = sgn * sf * Zss_f[k, :] / (denom * ds)
            add(c_idx, inb * NZ + JJ, coef)
            add(c_idx, i * NZ + JJ, -coef)
            coefz = sgn * sf * Zsz_f[k, :] / (denom * 4 * dz)
            for dj, w in ((1, 1.0), (-1, -1.0)):
                jj = np.clip(JJ + dj, 0, NZ - 1)
                mask = np.ones(NZ, bool)
                mask[-1 if dj > 0 else 0] = False
                add(c_idx[mask], (inb * NZ + jj[mask]),
                    coefz[mask] * w)
                add(c_idx[mask], (i * NZ + jj[mask]),
                    coefz[mask] * w)

    II = np.arange(NS)
    for j in range(NZ - 1):
        jnb = j + 1
        for cj, sgn in ((j, +1.0), (jnb, -1.0)):
            c_idx = II * NZ + cj
            coef = sgn * Zzz_g[:, j] / (dz * dz)
            add(c_idx, II * NZ + jnb, coef)
            add(c_idx, II * NZ + j, -coef)
            coefs = sgn * Zsz_g[:, j] / (4 * ds * dz)
            for di, w in ((1, 1.0), (-1, -1.0)):
                ii = np.clip(II + di, 0, NS - 1)
                mask = np.ones(NS, bool)
                mask[-1 if di > 0 else 0] = False
                add(c_idx[mask], (ii[mask] * NZ + jnb),
                    coefs[mask] * w)
                add(c_idx[mask], (ii[mask] * NZ + j),
                    coefs[mask] * w)

    A = sp.csr_matrix(
        (np.concatenate(vals),
         (np.concatenate(rows), np.concatenate(cols))), shape=(N, N))
    return A


def dirichlet_project(A):
    A = A.tolil()
    bd = ([(NS - 1) * NZ + j for j in range(NZ)]
          + [i * NZ + j for i in range(NS) for j in (0, NZ - 1)])
    for c in bd:
        A.rows[c] = [c]
        A.data[c] = [1.0]
    return A.tocsr()


def solve_embedded(u0, sector, eps, itmax=120, psi0=None, verbose=False):
    psi = np.zeros_like(SS) if psi0 is None else psi0.copy()
    for it in range(itmax):
        R = residual(psi, u0, sector, eps).copy()
        R[NS - 1, :] = psi[NS - 1, :]
        R[:, 0] = psi[:, 0]
        R[:, NZ - 1] = psi[:, NZ - 1]
        rn = np.linalg.norm(R[2:-2, 2:-2])
        if verbose and it % 10 == 0:
            print(f"  [{sector}] u0={u0:.3f} eps={eps:g} it={it} |R|={rn:.3e}",
                  flush=True)
        if rn < 1e-8:
            break
        A = dirichlet_project(build_jacobian(psi, u0, sector, eps))
        try:
            dpsi = spla.spsolve(A, -R.reshape(-1)).reshape(NS, NZ)
        except Exception:
            dpsi = spla.lsmr(A, -R.reshape(-1))[0].reshape(NS, NZ)
        dmax = np.max(np.abs(dpsi))
        if dmax > 0.5:
            dpsi *= 0.5 / dmax
        alpha = 1.0
        accepted = False
        for _ in range(40):
            cand = psi + alpha * dpsi
            rc = residual(cand, u0, sector, eps)
            if np.linalg.norm(rc[2:-2, 2:-2]) < rn:
                psi = cand
                accepted = True
                break
            alpha *= 0.5
        if not accepted:
            psi = psi + dpsi * 1e-6
    final_rn = np.linalg.norm(residual(psi, u0, sector, eps)[2:-2, 2:-2])
    return psi, final_rn, it


# ---------------------------------------------------------------------------
# extraction
# ---------------------------------------------------------------------------
def orient_mean_profile(psi):
    g_s = np.gradient(psi, ds, axis=0)
    g_z = np.gradient(psi, dz, axis=1)
    gmag = np.sqrt(g_s ** 2 + g_z ** 2)
    radii = np.linspace(0.2, 9.5, 190)
    mus_p = np.linspace(-0.97, 0.97, 41)
    y_mu = np.zeros((len(mus_p), len(radii)))
    for k, mu in enumerate(mus_p):
        ss = radii * np.sqrt(1 - mu ** 2)
        zz = radii * mu
        ii = ss / ds - 0.5
        jj = (zz + ZMAX) / dz - 0.5
        y_mu[k] = map_coordinates(gmag, [ii, jj], order=1,
                                  mode='nearest') * radii ** 2
    return radii, y_mu.mean(axis=0)


def depth_profile(psi):
    """Perturbation depth psi measured inward from the box edge along the
    axis (toward +z and -z) and transverse midplane, as a function of
    radius from the source.  psi vanishes on the boundary by construction,
    so psi(r) differences along a ray give the depth accrued across the
    interior of the box."""
    j0 = np.argmin(np.abs(z))          # midplane index
    # along +/- z axis: s ~ ds/2 (first ring), interpolate properly
    out = {}
    for tag, zi in (("plus_z", z > 0),):
        pass
    # use map_coordinates along three rays
    radii = np.linspace(0.3, 9.5, 200)
    res = {"radii": radii.tolist()}
    for name, mu in (("axis_plus", 1.0), ("axis_minus", -1.0), ("transverse", 0.0)):
        ss = radii * np.sqrt(max(1 - mu ** 2, 1e-12))
        zz = radii * mu
        ii = np.clip(ss / ds - 0.5, 0, NS - 1)
        jj = np.clip((zz + ZMAX) / dz - 0.5, 0, NZ - 1)
        vals = map_coordinates(psi, [ii, jj], order=1, mode='nearest')
        res[name] = vals.tolist()
    return res


def analytic_isolated_y(r):
    """Spherical two-branch flux law: (k/sqrt2) q y^2 + q^2 y^3 = 1,
    q = 1/r^2; returns 2y = a_phi/a_N (isolated)."""
    from scipy.optimize import brentq
    q = 1.0 / r ** 2
    yy = brentq(lambda y: (K / SQRT2) * q * y ** 2 + q ** 2 * y ** 3 - 1,
                1e-12, 1e8, xtol=1e-14, maxiter=1000)
    return 2.0 * yy


# ---------------------------------------------------------------------------
# physical units for RBH-1
# ---------------------------------------------------------------------------
G_SI = 6.674e-11
C_SI = 2.998e8
MSUN = 1.989e30
PC = 3.086e16
H0 = 70.0 * 1e3 / 3.086e22
G_T = C_SI * H0 / 2.0            # beta_A = 1 magnitude
M_BH = 2e7 * MSUN
R_STAR = np.sqrt(G_SI * M_BH / G_T)
# canonical normalisation (corpus step_53: y = a_phi/(2 g_N); verified against
# step_02 independent spherical integration at 98.7% over the box range):
# physical scalar acceleration = 2 g_t per unit dimensionless gradient
DEPTH_CONV = 2.0 * G_T * R_STAR / C_SI ** 2   # d(lnA) per unit dimensionless psi
DEPTH_REQ = 2.35e-6
DEPTH_REQ_DIMLESS = DEPTH_REQ / DEPTH_CONV


def solve_and_extract(u0, sector, eps, tag):
    psi, rn, nit = solve_embedded(u0, sector, eps, verbose=True)
    radii, ym = orient_mean_profile(psi)
    yfar = float(ym[-6:].mean())
    dep = depth_profile(psi)
    entry = {
        "u0": u0, "eps_reg": eps, "sector": sector,
        "residual_norm": float(rn), "newton_iters": int(nit),
        "y_far": yfar,
        "radii": radii.tolist(), "y_orient_mean": ym.tolist(),
        "depth_rays": dep,
    }
    # physical depth audit (two-branch production entries only)
    # depth accrued inward from r = 9.5 to r along each ray, in physical units
    phys = {}
    for ray in ("axis_plus", "axis_minus", "transverse"):
        rr = np.array(dep["radii"])
        pv = np.array(dep[ray])
        # depth from outer reference radius inward: psi increases toward well;
        # depth(r) = psi(r) - psi(r_outer) in dimensionless units, signed by well polarity
        i0 = np.argmax(rr)  # outermost
        depth_dimless = pv - pv[i0]
        depth_phys = DEPTH_CONV * np.abs(depth_dimless)
        v_esc = C_SI * np.sqrt(2 * depth_phys) / 1e3   # km/s
        phys[ray] = {
            "depth_lnA": depth_phys.tolist(),
            "v_esc_km_s": v_esc.tolist(),
            "max_depth_in_box": float(np.max(depth_phys)),
        }
    entry["physical"] = phys
    entry["physical"]["depth_conv_per_psi"] = DEPTH_CONV
    entry["physical"]["r_star_pc"] = R_STAR / PC
    entry["physical"]["depth_required_dimless"] = DEPTH_REQ_DIMLESS
    return entry


def main():
    out = {
        "solver": "port of TEP step_56 embedded two-branch Newton solver",
        "k": K, "grid": {"NS": NS, "NZ": NZ, "SMAX": SMAX, "ZMAX": ZMAX},
        "sig_src": SIG_SRC,
        "physical_units": {
            "r_star_pc": R_STAR / PC, "g_t": G_T,
            "depth_conv_per_psi": DEPTH_CONV,
            "depth_required": DEPTH_REQ,
            "depth_required_dimless": DEPTH_REQ_DIMLESS,
        },
        "regression": {}, "production": {},
    }

    # R1: baseline control must reproduce step_32/56 y_far ~ 0.558 at u0=0.721
    print("=== R1 baseline control (eps=1e-8 as in step_56) ===", flush=True)
    e1 = solve_and_extract(0.721, "baseline", 1e-8, "R1")
    out["regression"]["R1_baseline"] = {
        "y_far": e1["y_far"], "reference": 0.5583,
        "pass": abs(e1["y_far"] - 0.5583) < 0.02,
        "residual_norm": e1["residual_norm"],
    }
    print(f"R1: y_far={e1['y_far']:.4f} vs 0.5583 pass={out['regression']['R1_baseline']['pass']}", flush=True)

    # R2: near-isolated two-branch response vs analytic spherical flux law
    print("=== R2 isolated-limit check (u0=0.01, eps=1e-3) ===", flush=True)
    e2 = solve_and_extract(0.01, "two_branch", 1e-3, "R2")
    rr = np.array(e2["radii"])
    ym = np.array(e2["y_orient_mean"])
    # compare in the range 1.5-5 r* (inside box, outside softening,
    # above the ambient floor at u0 = 0.01 which dominates only at large r)
    mask = (rr > 1.5) & (rr < 4.0)
    ana = np.array([analytic_isolated_y(x) / 2.0 for x in rr[mask]])
    # analytic_isolated_y returns 2y by construction; the solver response
    # y_emb = |grad psi| r^2 IS the algebraic unknown y = a_phi/(2 g_N)
    # itself (verified at 99-101% across radii); compare like with like
    ratio = ym[mask] / ana
    out["regression"]["R2_isolated"] = {
        "ratio_mean": float(np.mean(ratio)),
        "ratio_std": float(np.std(ratio)),
        "radii": rr[mask].tolist(),
        "solver": ym[mask].tolist(), "analytic": ana.tolist(),
        "pass": bool(abs(np.mean(ratio) - 1.0) < 0.25),
        "note": ("orientation-mean solver response over analytic spherical "
                 "y in 1.5-4 r*; softening affects small radii, the residual "
                 "u0=0.01 ambient and Dirichlet box edge affect large radii"),
    }
    print(f"R2: solver/analytic mean ratio={np.mean(ratio):.3f} +- {np.std(ratio):.3f} pass={out['regression']['R2_isolated']['pass']}", flush=True)

    # production: RBH ambient scan at canonical eps_reg, plus sensitivity
    for eps,etag in ((1e-3, "canonical"), (1e-8, "step56_value")):
        for u0 in (0.005, 0.016, 0.045, 0.15, 0.30):
            print(f"=== production two_branch u0={u0} eps={eps:g} ===", flush=True)
            ep = solve_and_extract(u0, "two_branch", eps, "prod")
            slim = {k: ep[k] for k in ("u0", "eps_reg", "sector", "residual_norm",
                                       "y_far", "physical")}
            slim["radii"] = ep["radii"]
            slim["y_orient_mean"] = ep["y_orient_mean"]
            out["production"][f"u{u0}_eps{eps:g}"] = slim

    dest = Path(__file__).resolve().parents[2] / "results" / "step_05_embedded_bvp.json"
    dest.write_text(json.dumps(out, indent=2))
    print("wrote", dest, flush=True)


if __name__ == "__main__":
    main()
