"""
Extract [O III] λ5007 and Hα Line Profiles from JWST NIRSpec Data (Program 3149)

Supports three reproducible real-data modes:
  1. `rereduce_x1d` (default for x1d): inverse-variance combination of the
     clean Step 06 re-reduced Level-3 x1d spectra (DQ == 0, TUNIT1 um -> Å).
  2. `archive_x1d`: inverse-variance combination of the raw MAST x1d files
     (`t001_x1d.fits`, `t002_x1d.fits`), retained for audit comparison.
  3. `cube_noddiff`: 0.3" x 0.3" tip-knot aperture extraction from the Step 06
     nod-difference re-reduced IFU cubes (`rereduce_wakepos1/2_g140m-f100lp_s3d.fits`),
     yielding the high-S/N (53.4σ [O III] λ5007, 71.7σ Hα) tip-knot spectra
     directly for LSF-convolved line-profile decomposition.

Author: M. Smawfield
"""

from __future__ import annotations

import argparse
import glob
import json
import os
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.ndimage import shift as nd_shift

# Constants
C_KMS = 299792.458
Z_RBH1 = 0.964

LINE_CATALOG = {
    "oiii_5007": {
        "label": "[O III] λ5007",
        "lambda_rest_A": 5006.843,
        "sigma_lsf_kms": 127.0,
        "half_window_A": 60.0,
    },
    "halpha": {
        "label": "Hα λ6563",
        "lambda_rest_A": 6562.801,
        "sigma_lsf_kms": 116.0,
        "half_window_A": 75.0,
    },
}

# Legacy module-level exports retained for backwards compatibility
c_kms = C_KMS
z_rbh1 = Z_RBH1
lambda_oiii_rest = LINE_CATALOG["oiii_5007"]["lambda_rest_A"]
lambda_oiii_obs = lambda_oiii_rest * (1.0 + z_rbh1)


def extract_line_from_x1d(fits_file: str | Path, line_key: str = "oiii_5007", output_file: str | Path | None = None):
    """Extract a 1D line profile from a JWST NIRSpec x1d FITS file with proper
    TUNIT1 micron-to-Angstrom conversion, full 1D vector reading (no scalar
    indexing), and DQ == 0 quality filtering.
    """
    spec = LINE_CATALOG[line_key]
    lam_obs_A = spec["lambda_rest_A"] * (1.0 + Z_RBH1)
    hw_A = spec["half_window_A"]

    with fits.open(fits_file) as hdul:
        if "EXTRACT1D" not in hdul:
            return None, None, None, {"error": "No EXTRACT1D extension", "file": str(fits_file)}
        data = hdul["EXTRACT1D"].data
        hdr = hdul["EXTRACT1D"].header

        wave_raw = np.asarray(data["WAVELENGTH"], dtype=float).squeeze()
        flux = np.asarray(data["FLUX"], dtype=float).squeeze()
        flux_err = np.asarray(data["FLUX_ERROR"], dtype=float).squeeze()
        dq = np.asarray(data["DQ"], dtype=int).squeeze() if "DQ" in data.names else np.zeros_like(wave_raw, dtype=int)

        if wave_raw.ndim != 1 or len(wave_raw) < 5:
            return None, None, None, {"error": f"Unexpected 1D vector shape {wave_raw.shape}", "file": str(fits_file)}

        tunit = str(hdr.get("TUNIT1", "um")).strip().lower()
        converted = ("um" in tunit) or (np.nanmedian(wave_raw) < 100.0)
        wavelength_A = wave_raw * 1.0e4 if converted else wave_raw

        in_window = (wavelength_A >= lam_obs_A - hw_A) & (wavelength_A <= lam_obs_A + hw_A)
        dq_ok = (dq == 0)
        valid = in_window & dq_ok & np.isfinite(flux) & np.isfinite(flux_err) & (flux_err > 0)

        if int(np.sum(valid)) < 5:
            return None, None, None, {
                "error": f"Insufficient valid DQ==0 points ({int(np.sum(valid))})",
                "file": str(fits_file),
                "tunit": tunit,
            }

        wave_line = wavelength_A[valid]
        flux_line = flux[valid]
        err_line = flux_err[valid]
        velocity = C_KMS * (wave_line - lam_obs_A) / lam_obs_A

        cont_mask = np.abs(velocity) > 500.0
        continuum = float(np.median(flux_line[cont_mask])) if np.sum(cont_mask) >= 3 else float(np.median(flux_line))
        pk_idx = int(np.argmax(flux_line - continuum))
        sn_peak = float((flux_line[pk_idx] - continuum) / err_line[pk_idx]) if err_line[pk_idx] > 0 else 0.0

        meta = {
            "file": str(fits_file),
            "line_key": line_key,
            "tunit_native": tunit,
            "converted_um_to_A": bool(converted),
            "n_points_total_in_window": int(np.sum(in_window)),
            "n_points_dq_flagged": int(np.sum(in_window & (~dq_ok))),
            "n_points_valid": int(len(velocity)),
            "vel_min_kms": float(velocity.min()),
            "vel_max_kms": float(velocity.max()),
            "peak_snr_formal": sn_peak,
        }

        if output_file is not None:
            np.savetxt(
                output_file,
                np.column_stack([velocity, flux_line, err_line]),
                header=f"velocity (km/s), flux, flux_error\n{spec['label']} from {os.path.basename(str(fits_file))} (DQ==0, TUNIT1={tunit})",
                fmt="%.6e",
            )
        return velocity, flux_line, err_line, meta


def extract_oiii_from_x1d(fits_file, output_file=None):
    """Backwards-compatible wrapper returning (velocity, flux, flux_err)."""
    v, f, fe, _ = extract_line_from_x1d(fits_file, line_key="oiii_5007", output_file=output_file)
    return v, f, fe


def combine_x1d_inverse_variance(fits_files: list[str | Path], line_key: str = "oiii_5007"):
    """Inverse-variance weighted combination of clean x1d exposures on a common velocity grid."""
    spectra = []
    metas = []
    for fp in fits_files:
        v, f, fe, m = extract_line_from_x1d(fp, line_key=line_key)
        metas.append(m)
        if v is not None:
            spectra.append((v, f, fe))
    if not spectra:
        return None, None, None, {"files": metas, "error": "No valid x1d spectra"}

    v_ref = spectra[0][0]
    num = np.zeros_like(v_ref)
    den = np.zeros_like(v_ref)
    for v, f, fe in spectra:
        if len(v) == len(v_ref) and np.allclose(v, v_ref, atol=1e-3):
            fi, ei = f, fe
        else:
            fi = np.interp(v_ref, v, f)
            ei = np.interp(v_ref, v, fe)
        w = 1.0 / np.maximum(ei ** 2, 1e-30)
        num += w * fi
        den += w
    f_comb = num / den
    e_comb = 1.0 / np.sqrt(den)
    return v_ref, f_comb, e_comb, {
        "n_exposures_combined": len(spectra),
        "combination_method": "inverse_variance_weighted",
        "files": metas,
    }


def extract_tip_from_rereduce_cubes(data_dir: Path, line_key: str = "oiii_5007"):
    """Extract the 0.3" x 0.3" tip-knot aperture 1D spectrum from the Step 06
    nod-difference re-reduced JWST NIRSpec IFU cubes (WAKEPOS1 / WAKEPOS2),
    using exact WCS nod registration, DQ == 0 and weight >= 10 masking, and
    empirical off-source 3x3 aperture noise (matching step_06_mast_rereduce.py).
    """
    from astropy.wcs import WCS

    spec = LINE_CATALOG[line_key]
    lam_obs_A = spec["lambda_rest_A"] * (1.0 + Z_RBH1)

    c1_path = data_dir / "rereduce" / "rereduce_wakepos1_g140m-f100lp_s3d.fits"
    c2_path = data_dir / "rereduce" / "rereduce_wakepos2_g140m-f100lp_s3d.fits"
    if not (c1_path.exists() and c2_path.exists()):
        return None, None, None, {"error": "Re-reduced s3d cubes not found"}

    with fits.open(c1_path) as h1, fits.open(c2_path) as h2:
        c1 = np.asarray(h1["SCI"].data, dtype=np.float64)
        dq1 = np.asarray(h1["DQ"].data)
        w1 = np.asarray(h1["WMAP"].data, dtype=np.float64) if "WMAP" in h1 else np.full_like(c1, 100.0)
        hdr1 = h1["SCI"].header

        c2 = np.asarray(h2["SCI"].data, dtype=np.float64)
        dq2 = np.asarray(h2["DQ"].data)
        w2 = np.asarray(h2["WMAP"].data, dtype=np.float64) if "WMAP" in h2 else np.full_like(c2, 100.0)
        hdr2 = h2["SCI"].header

    wave_A = (hdr1["CRVAL3"] + (np.arange(c1.shape[0]) - (hdr1["CRPIX3"] - 1.0)) * hdr1["CDELT3"]) * 1.0e4
    wcs1, wcs2 = WCS(hdr1), WCS(hdr2)
    ra0, dec0, lam0 = wcs1.wcs_pix2world(25.0, 26.0, 100.0, 0)
    x2, y2, _ = wcs2.wcs_world2pix(ra0, dec0, lam0, 0)
    dx, dy = float(x2) - 25.0, float(y2) - 26.0

    c1_c = np.where((dq1 == 0) & (w1 >= 10) & (np.abs(c1) < 10.0), c1, np.nan)
    c2_c = np.where((dq2 == 0) & (w2 >= 10) & (np.abs(c2) < 10.0), c2, np.nan)

    dv = C_KMS * (wave_A - lam_obs_A) / lam_obs_A
    win = np.abs(dv) < 1600.0
    cont = (np.abs(dv) > 900.0) & (np.abs(dv) < 4500.0)

    m1 = np.nanmedian(c1_c[cont], axis=0)
    m2 = np.nanmedian(c2_c[cont], axis=0)
    s1s = np.nan_to_num(c1_c[win] - m1[None], nan=0.0)
    s2s = np.nan_to_num(c2_c[win] - m2[None], nan=0.0)
    diff = s1s - s2s

    sh = np.array([nd_shift(fr, shift=(-dy, -dx), order=3, mode="constant", cval=0.0) for fr in diff])
    comb = 0.5 * (diff - sh)

    vel = dv[win]
    flux_ap = np.sum(comb[:, 21:24, 25:28], axis=(1, 2))

    # Empirical off-source 3x3 aperture noise (exact Step 06 noise estimator)
    core_m = np.abs(vel) < 900.0
    off = [
        np.sum(comb[core_m, yy : yy + 3, xx : xx + 3], axis=(1, 2))
        for yy in range(10, 38, 3)
        for xx in range(12, 42, 3)
        if not (abs(yy - 22) <= 4 and abs(xx - 26) <= 4)
    ]
    ap_noise = float(1.4826 * np.median(np.abs(np.array(off) - np.median(off))))
    err_ap = np.full_like(flux_ap, ap_noise)

    sn_peak = float(np.max(flux_ap) / ap_noise) if ap_noise > 0 else 0.0
    meta = {
        "source": "step_06_rereduce_noddiff_s3d",
        "cubes": [c1_path.name, c2_path.name],
        "line_key": line_key,
        "aperture_spaxels": "3x3 (y=21:24, x=25:28; 0.3 x 0.3 arcsec)",
        "nod_shift_dx_dy_px": [dx, dy],
        "n_channels": int(len(vel)),
        "aperture_noise_MJy_sr_spax": ap_noise,
        "peak_snr": sn_peak,
        "sigma_lsf_kms": spec["sigma_lsf_kms"],
    }
    return vel, flux_ap, err_ap, meta


def main():
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Extract real JWST NIRSpec RBH-1 emission-line profiles")
    parser.add_argument("--data-dir", type=Path, default=repo_root / "data" / "rbh1_jwst")
    parser.add_argument("--source", choices=["cube_noddiff", "rereduce_x1d", "archive_x1d"], default="cube_noddiff")
    parser.add_argument("--line", choices=list(LINE_CATALOG.keys()), default="oiii_5007")
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--meta-output", type=Path, default=None)
    args = parser.parse_args()

    out_path = args.output or (repo_root / "data" / f"rbh1_{args.line}_{args.source}.dat")
    meta_path = args.meta_output or (repo_root / "results" / f"extract_{args.line}_{args.source}_meta.json")

    if args.source == "cube_noddiff":
        v, f, fe, meta = extract_tip_from_rereduce_cubes(args.data_dir, line_key=args.line)
    elif args.source == "rereduce_x1d":
        files = sorted(glob.glob(str(args.data_dir / "rereduce" / "rereduce_wakepos*_x1d.fits")))
        v, f, fe, meta = combine_x1d_inverse_variance(files, line_key=args.line)
    else:
        files = sorted(glob.glob(str(args.data_dir / "t00*_x1d.fits")))
        v, f, fe, meta = combine_x1d_inverse_variance(files, line_key=args.line)

    if v is None:
        raise RuntimeError(f"Extraction failed: {meta}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    np.savetxt(
        out_path,
        np.column_stack([v, f, fe]),
        header=(
            f"velocity_kms flux flux_err\n"
            f"line={args.line} source={args.source} sigma_lsf_kms={LINE_CATALOG[args.line]['sigma_lsf_kms']}"
        ),
        fmt="%.6e",
    )
    meta_path.parent.mkdir(parents=True, exist_ok=True)
    meta["output_spectrum_file"] = str(out_path)
    meta_path.write_text(json.dumps(meta, indent=2))
    print(f"Extracted {args.line} ({args.source}): {len(v)} channels -> {out_path}")
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
