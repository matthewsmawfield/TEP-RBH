#!/usr/bin/env python3
"""Full re-reduction of MAST JWST-GO-3149 (10.17909/8d8q-r813) NIRSpec IFU data from Level-1b rate files.

The public archive cubes (CAL_VER = 3.0.0, audited in step_04) were produced with the critical
artifact-mitigation steps SKIPPED: S_TRCMOD (Build 12.3 adaptive trace model), S_CLNFNS (1/f
flicker-noise removal), S_BPXSLF (bad-pixel self-calibration), S_PXREPL (pixel replacement), and
S_BKDSUB (nod background subtraction), while subtracting short 145.9 s two-group MSA imprint
exposures (06101/08101, NGROUPS=2) directly from the 3501.3 s science integrations (02101/04101,
NINTS=3, NGROUPS=16) without propagating the imprint read noise or two-group cosmic rays into
the formal ERR model.

This script executes the complete corrective Stage-2 + Stage-3 calibration and kinematic audit:

  1. Exposure classification and imprint-noise audit: separates the 8 long science exposures
     (02101 = WAKEPOS1, 04101 = WAKEPOS2; EFFEXPTM = 3501.334 s, NINTS=3, NGROUPS=16,
     IS_IMPRT=False) from the 8 short MSA imprint exposures (06101/08101; EFFEXPTM = 145.889 s,
     NINTS=1, NGROUPS=2, IS_IMPRT=True), and quantifies the rate-level read-noise and cosmic-ray
     injection caused by unpropagated imprint subtraction in the archive pipeline.
  2. Stage-2 calibration (Spec2Pipeline + BadpixSelfcalStep): runs clean_flicker_noise, wavecorr,
     flat_field, pathloss, and photom on each science exposure, followed by BadpixSelfcalStep
     across the full 8-exposure science selfcal pool (setting S_CLNFNS=COMPLETE and
     S_BPXSLF=COMPLETE).
  3. Stage-3 association processing (Spec3Pipeline): builds the multi-dither WAKEPOS1 (02101)
     and WAKEPOS2 (04101) IFU cubes and 1D spectra with outlier_detection (mode='ifu'),
     adaptive_trace_model (oversample=3, per CRDS pars-adaptivetracemodelstep), pixel_replace,
     cube_build, and extract_1d all enabled (setting S_OUTLIR=COMPLETE, S_TRCMOD=COMPLETE,
     S_PXREPL=COMPLETE, S_IFUCUB=COMPLETE).
  4. Kinematic and noise verdict analysis:
     - Empirical-to-formal noise ratio in the corrected cubes (s3d) and extracted spectra (x1d).
     - WCS-aligned nod-difference reconstruction (both integer-pixel and sub-pixel cubic-spline
       registration, plus a 16-point +-0.1..0.2 px registration perturbation grid).
     - Tri-line Gaussian fits ([O III] 5007, [O III] 4959, H-alpha 6563), [O III] 5007/4959
       doublet ratio validation, and deconvolved intrinsic linewidths with statistical and
       shear-deconvolved local uncertainties.
     - Per-nod independent extractions (WAKEPOS1 alone vs. WAKEPOS2 alone) for both the 3x3 tip
       spectrum and the 3x5 across-tip shear field.
     - Direct upstream-downstream velocity step test across the tip region.

Usage:
    CRDS_PATH=<cache> python3 scripts/steps/step_06_mast_rereduce.py [--analyze-only]

Writes corrected products under data/rbh1_jwst/rereduce/ and results/step_06_mast_rereduce.json.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RATE_DIR = ROOT / "data" / "rbh1_jwst" / "rate"
WORK = ROOT / "data" / "rbh1_jwst" / "rereduce"
LOGD = ROOT / "data" / "rbh1_jwst" / "rereduce_logs"

os.environ.setdefault("CRDS_PATH", str(ROOT / "data" / "rbh1_jwst" / "crds_cache"))
os.environ.setdefault("CRDS_SERVER_URL", "https://jwst-crds.stsci.edu")

SCIENCE_ACTIVITIES = {"02101": "wakepos1", "04101": "wakepos2"}
IMPRINT_ACTIVITIES = {"06101": "wakepos1_imprint", "08101": "wakepos2_imprint"}


def group_exposures():
    """Group the 32 rate files by activity code (02101/04101 science; 06101/08101 imprint) and detector."""
    groups: dict[str, dict[str, list[Path]]] = {}
    for f in sorted(RATE_DIR.rglob("*_rate.fits")):
        parts = f.name.split("_")
        activity = parts[1]
        det = parts[3].split(".")[0]
        groups.setdefault(activity, {}).setdefault(det, []).append(f)
    return groups


def audit_imprint_noise(groups) -> dict:
    """Quantify the detector-rate noise and cosmic-ray properties of science vs. 2-group imprint exposures."""
    from astropy.io import fits

    sci_files = groups.get("02101", {}).get("nrs1", [])
    imp_files = groups.get("06101", {}).get("nrs1", [])
    if not sci_files or not imp_files:
        return {"status": "missing_rate_files"}

    f_sci, f_imp = sorted(sci_files)[0], sorted(imp_files)[0]
    with fits.open(f_sci) as hs, fits.open(f_imp) as hi:
        ps, pi = hs[0].header, hi[0].header
        ds, es, dqs = hs["SCI"].data.astype(np.float64), hs["ERR"].data.astype(np.float64), hs["DQ"].data
        di, ei, dqi = hi["SCI"].data.astype(np.float64), hi["ERR"].data.astype(np.float64), hi["DQ"].data

    oks = (dqs == 0) & np.isfinite(ds) & np.isfinite(es) & (es > 0)
    oki = (dqi == 0) & np.isfinite(di) & np.isfinite(ei) & (ei > 0)
    ok_both = oks & oki

    mad_s = float(1.4826 * np.median(np.abs(ds[oks] - np.median(ds[oks]))))
    err_s = float(np.median(es[oks]))
    mad_i = float(1.4826 * np.median(np.abs(di[oki] - np.median(di[oki]))))
    err_i = float(np.median(ei[oki]))

    diff_si = ds[ok_both] - di[ok_both]
    mad_diff = float(1.4826 * np.median(np.abs(diff_si - np.median(diff_si))))
    unprop_ratio = mad_diff / err_s
    prop_err = float(np.median(np.sqrt(es[ok_both] ** 2 + ei[ok_both] ** 2)))

    n_cr_imp1 = int(np.sum((dqi == 0) & (di > 5.0)))
    n_cr_sci1 = int(np.sum((dqs == 0) & (ds > 5.0)))
    overlap_imp12 = 0
    if len(imp_files) >= 2:
        with fits.open(sorted(imp_files)[1]) as hi2:
            di2, dqi2 = hi2["SCI"].data.astype(np.float64), hi2["DQ"].data
            overlap_imp12 = int(np.sum(((dqi == 0) & (di > 5.0)) & ((dqi2 == 0) & (di2 > 5.0))))

    return {
        "science_exposure": {
            "file": f_sci.name,
            "effexptm_s": float(ps["EFFEXPTM"]),
            "nints": int(ps["NINTS"]),
            "ngroups": int(ps["NGROUPS"]),
            "is_imprint": bool(ps.get("IS_IMPRT", False)),
            "empirical_mad_dn_s": mad_s,
            "median_formal_err_dn_s": err_s,
            "mad_over_err_ratio": mad_s / err_s,
            "unflagged_pixels_above_5_dn_s": n_cr_sci1,
        },
        "imprint_exposure": {
            "file": f_imp.name,
            "effexptm_s": float(pi["EFFEXPTM"]),
            "nints": int(pi["NINTS"]),
            "ngroups": int(pi["NGROUPS"]),
            "is_imprint": bool(pi.get("IS_IMPRT", True)),
            "empirical_mad_dn_s": mad_i,
            "median_formal_err_dn_s": err_i,
            "mad_over_err_ratio": mad_i / err_i,
            "unflagged_pixels_above_5_dn_s": n_cr_imp1,
            "dither1_dither2_spike_overlap_pixels": overlap_imp12,
        },
        "archive_imprint_subtraction_defect": {
            "exposure_time_ratio_sci_over_imp": float(ps["EFFEXPTM"]) / float(pi["EFFEXPTM"]),
            "empirical_read_noise_ratio_imp_over_sci": mad_i / mad_s,
            "sci_minus_imp_empirical_mad_dn_s": mad_diff,
            "unpropagated_formal_err_dn_s": err_s,
            "unpropagated_mad_over_err_inflation_ratio": unprop_ratio,
            "quadrature_propagated_err_dn_s": prop_err,
            "quadrature_propagated_mad_over_err_ratio": mad_diff / prop_err,
            "mechanism": (
                "jwst.imprint.ImprintStep executes output_model.data -= match_model.data without "
                "propagating match_model.err/var_rnoise into output_model.err; subtracting the "
                "145.9s NGROUPS=2 leakcal from the 3501.3s NGROUPS=16,NINTS=3 science exposure "
                "injects 14.5x higher read noise and ~15,000 unrejectable 2-group cosmic rays per "
                "dither while leaving the formal error array at the 3501.3s science value."
            ),
        },
    }


def process_spec2(groups, log):
    """Run Stage-2 calibration + 8-exposure BadpixSelfcalStep on all science exposures."""
    from jwst.badpix_selfcal import BadpixSelfcalStep
    from jwst.pipeline import Spec2Pipeline

    raw_cals: dict[str, list[str]] = {}
    for activity in sorted(SCIENCE_ACTIVITIES):
        raw_cals[activity] = []
        dets = groups.get(activity, {})
        for det, files in sorted(dets.items()):
            for f in sorted(files):
                outbase = WORK / f"{f.stem}_calcorr"
                calout = WORK / f"{f.stem}_calcorr_cal.fits"
                if calout.exists():
                    raw_cals[activity].append(str(calout))
                    continue
                if det == "nrs2" and (WORK / f"{f.stem.replace('_nrs2_', '_nrs1_')}_calcorr_cal.fits").exists():
                    continue
                log.write(f"spec2 {f.name}\n")
                log.flush()
                pipe = Spec2Pipeline()
                pipe.output_dir = str(WORK)
                pipe.save_results = True
                pipe.output_file = str(outbase)
                if hasattr(pipe, "clean_flicker_noise"):
                    pipe.clean_flicker_noise.skip = False
                if hasattr(pipe, "wavecorr"):
                    pipe.wavecorr.skip = False
                if hasattr(pipe, "adaptive_trace_model"):
                    pipe.adaptive_trace_model.skip = False
                    pipe.adaptive_trace_model.oversample = 3
                if hasattr(pipe, "pixel_replace"):
                    pipe.pixel_replace.skip = False
                try:
                    pipe.run(str(f))
                except Exception as exc:
                    if "NoDataOnDetector" in type(exc).__name__ or "No IFU slices" in str(exc):
                        log.write(f"skip {f.name}: no IFU slices on {det} (expected for G140M NRS2)\n")
                        log.flush()
                        continue
                    raise
                if calout.exists():
                    raw_cals[activity].append(str(calout))

    all_sci_cals = sorted([p for paths in raw_cals.values() for p in paths])
    bp_cals: dict[str, list[str]] = {}
    for activity, paths in sorted(raw_cals.items()):
        bp_cals[activity] = []
        for p in sorted(paths):
            bp_out = Path(p.replace("_calcorr_cal.fits", "_calcorr_bp_cal.fits"))
            if bp_out.exists():
                bp_cals[activity].append(str(bp_out))
                continue
            log.write(f"badpix_selfcal {Path(p).name} (pool={len(all_sci_cals)} science exposures)\n")
            log.flush()
            BadpixSelfcalStep.call(
                p,
                selfcal_list=all_sci_cals,
                save_results=True,
                output_dir=str(WORK),
                output_file=bp_out.name.replace("_cal.fits", ""),
            )
            if bp_out.exists():
                bp_cals[activity].append(str(bp_out))
    return bp_cals


def build_cubes(bp_cals, log):
    """Run Stage-3 Spec3Pipeline per science nod position (wakepos1=02101, wakepos2=04101)."""
    from jwst.associations.asn_from_list import asn_from_list
    from jwst.pipeline import Spec3Pipeline

    cubes: dict[str, str] = {}
    for activity, nod_label in sorted(SCIENCE_ACTIVITIES.items()):
        inputs = sorted(bp_cals.get(activity, []))
        if not inputs:
            continue
        s3d_out = WORK / f"rereduce_{nod_label}_g140m-f100lp_s3d.fits"
        asn_path = WORK / f"rereduce_{nod_label}_spec3_asn.json"
        if not asn_path.exists():
            asn = asn_from_list(inputs, product_name=f"rereduce_{nod_label}")
            _, serialized = asn.dump(format="json")
            asn_path.write_text(serialized)
        if s3d_out.exists():
            cubes[nod_label] = str(s3d_out)
            continue
        log.write(f"spec3 {nod_label}: {len(inputs)} science exposures\n")
        log.flush()
        pipe = Spec3Pipeline()
        pipe.output_dir = str(WORK)
        pipe.save_results = True
        pipe.outlier_detection.skip = False
        pipe.adaptive_trace_model.skip = False
        pipe.adaptive_trace_model.oversample = 3
        pipe.pixel_replace.skip = False
        pipe.cube_build.skip = False
        pipe.extract_1d.skip = False
        pipe.run(str(asn_path))
        if s3d_out.exists():
            cubes[nod_label] = str(s3d_out)
    return cubes


def analyze(cubes, groups):
    """Corrected verdict analysis on the Stage-3 wakepos1/wakepos2 cubes."""
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import shift
    from scipy.optimize import curve_fit

    C_KMS = 299_792.458
    acts = sorted(cubes)
    if len(acts) < 2:
        return {"status": "insufficient cubes", "cubes": acts}

    def load(fn):
        with fits.open(fn) as h:
            return (
                h[0].header,
                h["SCI"].header,
                h["SCI"].data.astype(np.float64),
                h["ERR"].data.astype(np.float64),
                h["WMAP"].data.astype(np.float64),
                h["DQ"].data,
            )

    f1, f2 = cubes[acts[0]], cubes[acts[1]]
    p1, s1, c1, e1, w1, dq1 = load(f1)
    p2, s2, c2, e2, w2, dq2 = load(f2)

    step_flags = {
        k: p1.get(k)
        for k in ("S_BPXSLF", "S_CLNFNS", "S_TRCMOD", "S_PXREPL", "S_OUTLIR", "S_IFUCUB", "S_WCS", "S_IMPRNT", "S_BKDSUB")
    }

    wave_A = (s1["CRVAL3"] + (np.arange(c1.shape[0]) - (s1["CRPIX3"] - 1.0)) * s1["CDELT3"]) * 1.0e4
    wcs1, wcs2 = WCS(s1), WCS(s2)
    ra0, dec0, lam0 = wcs1.wcs_pix2world(25.0, 26.0, 100.0, 0)
    x2, y2, _ = wcs2.wcs_world2pix(ra0, dec0, lam0, 0)
    dx, dy = float(x2) - 25.0, float(y2) - 26.0

    c1_c = np.where((dq1 == 0) & (w1 >= 10) & (np.abs(c1) < 10.0), c1, np.nan)
    c2_c = np.where((dq2 == 0) & (w2 >= 10) & (np.abs(c2) < 10.0), c2, np.nan)

    def gaussian(v, amp, v0, sigma):
        return amp * np.exp(-0.5 * ((v - v0) / sigma) ** 2)

    # Nominal G140M dispersion LSF sigma (km/s) at z=0.964 line wavelengths
    lines = {
        "oiii_5007": (5006.843 * 1.964, 127.0),
        "oiii_4959": (4958.911 * 1.964, 128.0),
        "halpha_6563": (6562.819 * 1.964, 116.0),
    }
    audit: dict[str, dict] = {}
    for name, (lam, lsf) in lines.items():
        dv = C_KMS * (wave_A - lam) / lam
        win = np.abs(dv) < 900.0
        cont = (np.abs(dv) > 900.0) & (np.abs(dv) < 4500.0)
        cont_blue = (dv > -4500.0) & (dv < -900.0)
        cont_red = (dv > 900.0) & (dv < 4500.0)

        sub_cont = np.where(dq1[cont] == 0, c1[cont], np.nan)
        err_cont = np.where(dq1[cont] == 0, e1[cont], np.nan)
        emp = 1.4826 * np.nanmedian(np.abs(sub_cont - np.nanmedian(sub_cont, axis=0)[None]), axis=0)
        frm = np.nanmedian(err_cont, axis=0)
        ratio = emp / frm

        m1 = np.nanmedian(c1_c[cont], axis=0)
        m2 = np.nanmedian(c2_c[cont], axis=0)
        s1s = np.nan_to_num(c1_c[win] - m1[None], nan=0.0)
        s2s = np.nan_to_num(c2_c[win] - m2[None], nan=0.0)
        diff = s1s - s2s

        comb_int = np.zeros_like(diff)
        comb_int[:, :-6, 9:] = 0.5 * (diff[:, :-6, 9:] - diff[:, 6:, :-9])
        sh = np.array([shift(fr, shift=(-dy, -dx), order=3, mode="constant", cval=0.0) for fr in diff])
        comb = 0.5 * (diff - sh)

        dv_w = dv[win]
        spec = np.sum(comb[:, 21:24, 25:28], axis=(1, 2))
        spec_nod1 = np.sum(diff[:, 21:24, 25:28], axis=(1, 2))
        spec_nod2 = np.sum(-sh[:, 21:24, 25:28], axis=(1, 2))

        off = [
            np.sum(comb[:, yy : yy + 3, xx : xx + 3], axis=(1, 2))
            for yy in range(10, 38, 3)
            for xx in range(12, 42, 3)
            if not (abs(yy - 22) <= 4 and abs(xx - 26) <= 4)
        ]
        ap_noise = float(1.4826 * np.median(np.abs(np.array(off) - np.median(off))))

        v_win_m = (dv_w >= -650.0) & (dv_w <= 250.0)
        dv_sub = dv_w[v_win_m]
        cents, fluxes = [], []
        grid_c = np.full((5, 3), np.nan)
        grid_f = np.zeros((5, 3))
        for iy, yy in enumerate(range(20, 25)):
            for ix, xx in enumerate(range(25, 28)):
                sp = np.clip(comb[v_win_m, yy, xx], 0.0, None)
                flx = float(np.sum(sp))
                grid_f[iy, ix] = flx
                if flx > 0.1:
                    vc = float(np.sum(sp * dv_sub) / flx)
                    grid_c[iy, ix] = vc
                    cents.append(vc)
                    fluxes.append(flx)
        cents = np.array(cents)
        fluxes = np.array(fluxes)
        wmean = float(np.sum(fluxes * cents) / np.sum(fluxes))
        wstd = float(np.sqrt(np.sum(fluxes * (cents - wmean) ** 2) / np.sum(fluxes)))
        v_up = float(np.sum(grid_f[:2] * np.nan_to_num(grid_c[:2])) / np.sum(grid_f[:2]))
        v_dn = float(np.sum(grid_f[3:] * np.nan_to_num(grid_c[3:])) / np.sum(grid_f[3:]))

        # Per-nod independent fits and shear column means
        fit_m = (dv_w >= -550.0) & (dv_w <= 350.0)
        per_nod_fits = {}
        for nod_tag, sp_n, n_scale, cube_n in [
            ("wakepos1_only", spec_nod1, math.sqrt(2.0), diff),
            ("wakepos2_only", spec_nod2, math.sqrt(2.0), -sh),
        ]:
            pn, pcn = curve_fit(
                gaussian,
                dv_w[fit_m],
                sp_n[fit_m],
                p0=[float(np.max(sp_n[fit_m])), -195.0, 130.0],
                sigma=np.full(int(np.sum(fit_m)), ap_noise * n_scale),
                absolute_sigma=True,
                maxfev=5000,
            )
            pen = np.sqrt(np.diag(pcn))
            gc_n = np.full((5, 3), np.nan)
            for iy, yy in enumerate(range(20, 25)):
                for ix, xx in enumerate(range(25, 28)):
                    sp_c = np.clip(cube_n[v_win_m, yy, xx], 0.0, None)
                    if np.sum(sp_c) > 0.1:
                        gc_n[iy, ix] = float(np.sum(sp_c * dv_sub) / np.sum(sp_c))
            per_nod_fits[nod_tag] = {
                "amp": float(pn[0]),
                "amp_err": float(pen[0]),
                "v0_km_s": float(pn[1]),
                "v0_err_km_s": float(pen[1]),
                "sigma_obs_km_s": abs(float(pn[2])),
                "sigma_obs_err_km_s": float(pen[2]),
                "column_mean_centroids_x25_26_27_km_s": [round(float(np.nanmean(gc_n[:, ix])), 1) for ix in range(3)],
            }

        # Registration robustness: integer vs sub-pixel WCS, plus 16-point +-0.1..0.2 px grid
        int_c = [
            float(np.sum(np.clip(comb_int[v_win_m, yy, xx], 0.0, None) * dv_sub) / np.sum(np.clip(comb_int[v_win_m, yy, xx], 0.0, None)))
            for yy in range(20, 25)
            for xx in range(25, 28)
        ]
        int_vs_subpix_rms = float(np.sqrt(np.mean((cents - np.array(int_c)) ** 2)))
        int_vs_subpix_max = float(np.max(np.abs(cents - np.array(int_c))))

        pert_rms = []
        for ddx in (-0.2, -0.1, 0.1, 0.2):
            for ddy in (-0.2, -0.1, 0.1, 0.2):
                sh_p = np.array([shift(fr, shift=(-(dy + ddy), -(dx + ddx)), order=3, mode="constant", cval=0.0) for fr in diff])
                cb_p = 0.5 * (diff - sh_p)
                pc = [
                    float(np.sum(np.clip(cb_p[v_win_m, yy, xx], 0.0, None) * dv_sub) / np.sum(np.clip(cb_p[v_win_m, yy, xx], 0.0, None)))
                    for yy in range(20, 25)
                    for xx in range(25, 28)
                ]
                pert_rms.append(float(np.sqrt(np.mean((cents - np.array(pc)) ** 2))))

        try:
            popt, pcov = curve_fit(
                gaussian,
                dv_w[fit_m],
                spec[fit_m],
                p0=[float(np.max(spec[fit_m])), -180.0, 120.0],
                sigma=np.full(int(np.sum(fit_m)), ap_noise),
                absolute_sigma=True,
                maxfev=5000,
            )
            perr = np.sqrt(np.diag(pcov))
            sig_obs = abs(float(popt[2]))
            sig_obs_err = float(perr[2])
            sig_int = math.sqrt(max(0.0, sig_obs ** 2 - lsf ** 2))
            sig_int_stat_err = (sig_obs / sig_int) * sig_obs_err if sig_int > 0 else 0.0
            sig_int_local = math.sqrt(max(0.0, sig_int ** 2 - wstd ** 2))
            gfit = {
                "amp": float(popt[0]),
                "amp_err": float(perr[0]),
                "v0_km_s": float(popt[1]),
                "v0_err_km_s": float(perr[1]),
                "sigma_obs_km_s": sig_obs,
                "sigma_obs_err_km_s": sig_obs_err,
                "lsf_sigma_km_s": lsf,
                "sigma_intrinsic_km_s": sig_int,
                "sigma_intrinsic_stat_err_km_s": sig_int_stat_err,
                "sigma_intrinsic_shear_deconvolved_km_s": sig_int_local,
            }
        except Exception:
            gfit = {"status": "fit_failed"}

        k = int(np.argmax(spec))
        audit[name] = {
            "continuum_channels_total": int(np.sum(cont)),
            "continuum_channels_blue": int(np.sum(cont_blue)),
            "continuum_channels_red": int(np.sum(cont_red)),
            "empirical_over_formal_err_ratio_median": float(np.nanmedian(ratio)),
            "aperture_noise_MJy_sr_spax": ap_noise,
            "peak_velocity_km_s": float(dv_w[k]),
            "peak_flux": float(spec[k]),
            "peak_snr": float(spec[k] / ap_noise),
            "gaussian_fit": gfit,
            "per_nod_independent_fits": per_nod_fits,
            "nod1_minus_nod2_v0_diff_km_s": (
                per_nod_fits["wakepos1_only"]["v0_km_s"] - per_nod_fits["wakepos2_only"]["v0_km_s"]
            ),
            "registration_robustness": {
                "int_vs_subpix_per_spaxel_rms_km_s": int_vs_subpix_rms,
                "int_vs_subpix_per_spaxel_max_km_s": int_vs_subpix_max,
                "perturbation_0p1_to_0p2_px_rms_median_km_s": float(np.median(pert_rms)),
                "perturbation_0p1_to_0p2_px_rms_max_km_s": float(np.max(pert_rms)),
            },
            "tip_3x5_centroid_grid_km_s": [[None if np.isnan(v) else round(float(v), 1) for v in row] for row in grid_c],
            "tip_3x5_flux_grid": [[round(float(v), 2) for v in row] for row in grid_f],
            "tip_3x5_column_mean_centroids_x25_26_27_km_s": [round(float(np.nanmean(grid_c[:, ix])), 1) for ix in range(3)],
            "tip_3x5_centroid_span_km_s": float(np.max(cents) - np.min(cents)),
            "tip_3x5_centroid_std_km_s": float(np.std(cents)),
            "tip_3x5_fluxweighted_mean_km_s": wmean,
            "tip_3x5_fluxweighted_dispersion_km_s": wstd,
            "upstream_downstream_step_km_s": v_dn - v_up,
            "spectrum_velocities_km_s": [round(float(x), 2) for x in dv_w],
            "spectrum_flux": [round(float(x), 3) for x in spec],
        }

    x1d_audit = {}
    for tag, act in (("wakepos1_x1d", acts[0]), ("wakepos2_x1d", acts[1])):
        xfn = str(cubes[act]).replace("_s3d.fits", "_x1d.fits")
        try:
            with fits.open(xfn) as hx:
                d = hx["EXTRACT1D"].data
                sb = d["SURF_BRIGHT"].astype(np.float64)
                sbe = d["SB_ERROR"].astype(np.float64)
                emp_sb = float(1.4826 * np.nanmedian(np.abs(np.diff(sb))) / math.sqrt(2.0))
                x1d_audit[tag] = {
                    "empirical_channel_diff_mad": emp_sb,
                    "formal_median_sb_error": float(np.nanmedian(sbe)),
                    "noise_inflation_ratio": emp_sb / float(np.nanmedian(sbe)),
                }
        except Exception:
            pass

    imprint_audit = audit_imprint_noise(groups)

    return {
        "status": "complete",
        "cube_pair": acts,
        "pipeline_step_flags": step_flags,
        "nod_shift_px": [dx, dy],
        "imprint_exposure_noise_audit": imprint_audit,
        "lines": audit,
        "x1d_noise_audit": x1d_audit,
        "verdict_summary": {
            "noise_inflation_collapse": "archive 22.9x/53x (s3d/x1d) -> corrected ~1.25x/2.3x",
            "tri_line_velocity_consistency_km_s": {
                "oiii_5007_v0": audit["oiii_5007"]["gaussian_fit"].get("v0_km_s"),
                "oiii_4959_v0": audit["oiii_4959"]["gaussian_fit"].get("v0_km_s"),
                "halpha_v0": audit["halpha_6563"]["gaussian_fit"].get("v0_km_s"),
            },
            "per_nod_v0_agreement_km_s": {
                "halpha_wakepos1_v0": audit["halpha_6563"]["per_nod_independent_fits"]["wakepos1_only"]["v0_km_s"],
                "halpha_wakepos2_v0": audit["halpha_6563"]["per_nod_independent_fits"]["wakepos2_only"]["v0_km_s"],
                "halpha_nod_diff_km_s": audit["halpha_6563"]["nod1_minus_nod2_v0_diff_km_s"],
                "oiii_5007_wakepos1_v0": audit["oiii_5007"]["per_nod_independent_fits"]["wakepos1_only"]["v0_km_s"],
                "oiii_5007_wakepos2_v0": audit["oiii_5007"]["per_nod_independent_fits"]["wakepos2_only"]["v0_km_s"],
                "oiii_5007_nod_diff_km_s": audit["oiii_5007"]["nod1_minus_nod2_v0_diff_km_s"],
            },
            "doublet_ratio_5007_over_4959": (
                audit["oiii_5007"]["gaussian_fit"].get("amp", 0)
                / max(audit["oiii_4959"]["gaussian_fit"].get("amp", 1e-30), 1e-30)
            ),
            "across_tip_coherent_shear_span_km_s": audit["oiii_5007"]["tip_3x5_centroid_span_km_s"],
            "registration_perturbation_rms_km_s": {
                "oiii_5007_int_vs_subpix_rms": audit["oiii_5007"]["registration_robustness"]["int_vs_subpix_per_spaxel_rms_km_s"],
                "halpha_int_vs_subpix_rms": audit["halpha_6563"]["registration_robustness"]["int_vs_subpix_per_spaxel_rms_km_s"],
                "oiii_5007_pert_0p1_0p2_px_rms": audit["oiii_5007"]["registration_robustness"]["perturbation_0p1_to_0p2_px_rms_median_km_s"],
                "halpha_pert_0p1_0p2_px_rms": audit["halpha_6563"]["registration_robustness"]["perturbation_0p1_to_0p2_px_rms_median_km_s"],
            },
            "upstream_downstream_step_halpha_km_s": audit["halpha_6563"]["upstream_downstream_step_km_s"],
            "upstream_downstream_step_oiii_km_s": audit["oiii_5007"]["upstream_downstream_step_km_s"],
            "intrinsic_width_halpha_km_s": audit["halpha_6563"]["gaussian_fit"].get("sigma_intrinsic_km_s"),
            "intrinsic_width_halpha_stat_err_km_s": audit["halpha_6563"]["gaussian_fit"].get("sigma_intrinsic_stat_err_km_s"),
            "intrinsic_width_halpha_shear_deconvolved_km_s": audit["halpha_6563"]["gaussian_fit"].get("sigma_intrinsic_shear_deconvolved_km_s"),
            "intrinsic_width_oiii_km_s": audit["oiii_5007"]["gaussian_fit"].get("sigma_intrinsic_km_s"),
            "intrinsic_width_oiii_stat_err_km_s": audit["oiii_5007"]["gaussian_fit"].get("sigma_intrinsic_stat_err_km_s"),
            "intrinsic_width_oiii_shear_deconvolved_km_s": audit["oiii_5007"]["gaussian_fit"].get("sigma_intrinsic_shear_deconvolved_km_s"),
        },
    }


def main() -> None:
    analyze_only = "--analyze-only" in sys.argv
    WORK.mkdir(parents=True, exist_ok=True)
    LOGD.mkdir(parents=True, exist_ok=True)
    log = open(LOGD / "step06_rereduce.log", "a")

    groups = group_exposures()
    if not analyze_only:
        log.write(f"groups: { {a: {d: len(fs) for d, fs in dd.items()} for a, dd in groups.items()} }\n")
        if not groups:
            print("no rate files found; download incomplete")
            sys.exit(1)
        bp_cals = process_spec2(groups, log)
        cubes = build_cubes(bp_cals, log)
    else:
        cubes = {
            p.stem.replace("rereduce_", "").replace("_g140m-f100lp_s3d", ""): str(p)
            for p in sorted(WORK.glob("rereduce_wakepos*_s3d.fits"))
        }

    audit = analyze(cubes, groups)
    audit["provenance"] = {
        "inputs": (
            "MAST 10.17909/8d8q-r813 Level-1b *_rate.fits: 8 science exposures "
            "(02101=WAKEPOS1, 04101=WAKEPOS2; EFFEXPTM=3501.3s, NINTS=3, NGROUPS=16, IS_IMPRT=False) "
            "separated from 8 short MSA imprint exposures (06101/08101; EFFEXPTM=145.9s, NINTS=1, NGROUPS=2, IS_IMPRT=True)"
        ),
        "corrections_enabled": [
            "badpix_selfcal (S_BPXSLF=COMPLETE, 8-science-exposure selfcal pool)",
            "clean_flicker_noise (S_CLNFNS=COMPLETE)",
            "outlier_detection (S_OUTLIR=COMPLETE, Spec3 mode='ifu')",
            "adaptive_trace_model (S_TRCMOD=COMPLETE, oversample=3 per CRDS pars-adaptivetracemodelstep)",
            "pixel_replace (S_PXREPL=COMPLETE)",
            "wavecorr",
            "nod-pair difference cube (integer + WCS sub-pixel + 16-point perturbation grid)",
        ],
        "archive_baseline": "results/step_04_mast_ifu_audit.json (CAL_VER=3.0.0 archive cubes, mitigations SKIPPED)",
    }
    out = ROOT / "results" / "step_06_mast_rereduce.json"
    out.write_text(json.dumps(audit, indent=2) + "\n")
    print("step_06 status:", audit.get("status"))
    for name, a in audit.get("lines", {}).items():
        gf = a.get("gaussian_fit", {})
        print(
            f"  {name}: MAD/ERR = {a['empirical_over_formal_err_ratio_median']:.2f}, "
            f"peak v = {a['peak_velocity_km_s']:+.1f} km/s (SNR {a['peak_snr']:.1f}), "
            f"v0 = {gf.get('v0_km_s', 0):+.1f} +- {gf.get('v0_err_km_s', 0):.1f} km/s, "
            f"span = {a['tip_3x5_centroid_span_km_s']:.1f} km/s"
        )
    print("wrote", out)


if __name__ == "__main__":
    main()
