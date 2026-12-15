#!/usr/bin/env python3
"""
Step 10: Nonlinear superposition audit of the core-plus-filament closure.

The quantitative concordance at the heart of the paper rests on step_02b,
which computes the combined depth of the compact perturber plus the
extended wake filament by superposing responses with the nonlinear
screening evaluated on the total local field.  In a nonlinear P(X) sector
the field equation does not superpose linearly: J depends on the TOTAL
gradient, so cross-terms exist.  This step tests the approximation
directly in the validated embedded solver (step_05 machinery, unchanged):

  A  = compact source at origin (charge 4 pi)
  B  = equal-charge source displaced downstream along the wake axis
  AB = both sources in one solve

and compares the nonlinear depth of AB against the linear superposition
psi_A + psi_B at the same points.  Significance for the paper:

  ratio > 1:  the nonlinear response is SUPER-additive -- step_02b is
              conservative and the true closure is stronger;
  ratio ~ 1:  superposition validated;
  ratio < 1:  sub-additive -- the step_02b closure overestimates the
              supply and the concordance weakens proportionally.

The combined solve is warm-started from psi_A + psi_B: the number of
Newton iterations it then requires is itself a measure of the
superposition error (an exact superposition principle would converge
instantly).

Outputs: results/step_10_nonlinear_superposition_audit.json
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import step_05_embedded_bvp as s5


def make_rho(zoff):
    rr2 = s5.SS ** 2 + (s5.ZZ - zoff) ** 2
    return (s5.SRC_TOTAL / (2.0 * np.pi) ** 1.5 / s5.SIG_SRC ** 3
            * np.exp(-rr2 / (2.0 * s5.SIG_SRC ** 2)))


def depth_along_axis_minus(psi):
    """depth accrued inward along the downstream axis (-z), relative to
    the box edge where psi vanishes."""
    radii = np.linspace(0.5, 9.0, 40)
    ss = radii * 1e-6  # essentially on-axis (s~0 first ring)
    zz = -radii
    ii = np.clip(ss / s5.ds - 0.5 + 0.5 / s5.ds, 0, s5.NS - 1)
    ii = np.clip(0.5 / s5.ds, 0, s5.NS - 1) * np.ones_like(radii)
    jj = np.clip((zz + s5.ZMAX) / s5.dz - 0.5, 0, s5.NZ - 1)
    from scipy.ndimage import map_coordinates
    vals = map_coordinates(psi, [ii, jj], order=1, mode="nearest")
    edge = map_coordinates(psi, [[0.5 / s5.ds], [( -9.7 + s5.ZMAX) / s5.dz - 0.5]], order=1, mode="nearest")[0]
    return radii, vals, float(edge)


def main():
    u0, eps = 0.016, 1e-3
    zB = -3.0  # downstream displacement of the second source, in r*

    rhoA = make_rho(0.0)
    rhoB = make_rho(zB)

    results = {"setup": {"u0": u0, "eps": eps, "zB_rstar": zB,
                         "charges": "each source normalized to 4 pi (equal)"}}

    # --- solve A alone ---
    s5.rho = rhoA
    psiA, rnA, itA = s5.solve_embedded(u0, "two_branch", eps, verbose=True)
    print(f"A done: it={itA} |R|={rnA:.2e}", flush=True)

    # --- solve B alone ---
    s5.rho = rhoB
    psiB, rnB, itB = s5.solve_embedded(u0, "two_branch", eps, verbose=True)
    print(f"B done: it={itB} |R|={rnB:.2e}", flush=True)

    # --- combined, warm start from superposition ---
    s5.rho = rhoA + rhoB
    psiAB, rnAB, itAB = s5.solve_embedded(u0, "two_branch", eps,
                                          psi0=psiA + psiB, verbose=True)
    print(f"AB done: it={itAB} |R|={rnAB:.2e} (warm-started from psiA+psiB)", flush=True)

    # --- compare ---
    radii, dA, edgeA = depth_along_axis_minus(psiA)
    _, dB, edgeB = depth_along_axis_minus(psiB)
    _, dAB, edgeAB = depth_along_axis_minus(psiAB)
    # depths relative to box edge: psi interior minus edge value
    depA = dA - edgeA
    depB = dB - edgeB
    depAB = dAB - edgeAB
    sup = depA + depB
    mask = (radii > 2.0) & (radii < 8.0) & (np.abs(sup) > 1e-9)
    ratio = depAB[mask] / sup[mask]
    results["comparison"] = {
        "residual_norms": {"A": rnA, "B": rnB, "AB": rnAB},
        "iterations": {"A": itA, "B": itB, "AB_warm": itAB},
        "radii": radii[mask].tolist(),
        "depth_A": depA[mask].tolist(),
        "depth_B": depB[mask].tolist(),
        "depth_AB_nonlinear": depAB[mask].tolist(),
        "depth_superposition": sup[mask].tolist(),
        "ratio_AB_over_superposition": ratio.tolist(),
        "ratio_mean": float(np.mean(ratio)),
        "ratio_std": float(np.std(ratio)),
    }
    m = float(np.mean(ratio))
    results["verdict"] = (
        "SUPER-additive: step_02b conservative, closure strengthens" if m > 1.05 else
        "sub-additive: step_02b overestimates supply" if m < 0.95 else
        "superposition validated within 5%")
    results["verdict_ratio_mean"] = m

    dest = Path(__file__).resolve().parents[2] / "results" / "step_10_nonlinear_superposition_audit.json"
    dest.write_text(json.dumps(results, indent=2) + "\n")
    print("wrote", dest, flush=True)
    print(f"VERDICT: ratio_mean={m:.3f} -- {results['verdict']}", flush=True)


if __name__ == "__main__":
    main()
