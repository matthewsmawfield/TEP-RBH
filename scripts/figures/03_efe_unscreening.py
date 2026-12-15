#!/usr/bin/env python3
"""
Figure 3: EFE-truncated outward unscreening along GX's trajectory (step_07).

Panel (a): effective coupling G_tilde/G versus galactocentric radius, with the
ram-pressure scaling of a hydrodynamic wake for sign contrast.
Panel (b): filament-interior Jeans mass versus radius against the observed
wake clump band.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.style import set_pub_style, COLORS, FIG_SIZE, save_fig

set_pub_style()

d = json.load(open('results/step_07_efe_jeans.json'))
prof = d['efe_profile']
fil = d['filament_interior_track']['profile']

r = np.array([p['r_kpc'] for p in prof])
coupling = np.array([p['coupling_over_G'] for p in prof])
mj = np.array([f['jeans_mass_filament_msun'] for f in fil])
mj_newton = d['filament_interior_track']['newtonian_jeans_mass_msun']

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), constrained_layout=True)
c_metric = COLORS['model_metric']
c_thermal = COLORS['model_thermal']
c_obs = COLORS['observation']

# panel a: coupling growth vs ram-pressure fade
ax = axes[0]
ax.plot(r, coupling, color=c_metric, lw=2.5, label=r'TEP: $\tilde{G}_{\rm EFE}/G$ (two-branch, EFE-truncated)')
# ram pressure fades as density falls: normalized power-law decline rho ~ r^-2 => ram ~ r^-2
ram = (r / r[0]) ** -2
ax.plot(r, ram * coupling[0], color=c_thermal, lw=2, ls='--', label=r'Standard: ram pressure $\rho v^2$ (normalized)')
ax.set_xscale('log'); ax.set_yscale('log')
ax.set_xlabel(r'Galactocentric radius $r$ [kpc]')
ax.set_ylabel(r'Normalized strength')
ax.axvline(62, color='gray', ls=':', lw=1)
ax.text(64, 1.4, 'wake end', rotation=90, fontsize=8, color='gray')
ax.axvline(70.9, color=c_obs, ls=':', lw=1)
ax.text(72, 1.4, 'tip ($R_{\\rm vir}$)', rotation=90, fontsize=8, color=c_obs)
ax.legend(fontsize=8, loc='center left')
ax.set_title('(a) Outward amplification vs. outward fade', loc='left', fontsize=11)

# panel b: Jeans mass into the clump band
ax = axes[1]
ax.plot(r, mj, color=c_metric, lw=2.5, label=r'$\tilde{M}_J(r)$ filament interior ($n=1$ cm$^{-3}$, $T=10^4$ K)')
ax.axhline(mj_newton, color=c_thermal, lw=2, ls='--', label=f'Newtonian $M_J$ = {mj_newton:.1e} $M_\\odot$')
ax.axhspan(1e6, 1e7, color=c_obs, alpha=0.15, label=r'observed clump band $10^6$–$10^7\,M_\odot$')
ax.set_xscale('log'); ax.set_yscale('log')
ax.set_xlabel(r'Galactocentric radius $r$ [kpc]')
ax.set_ylabel(r'Jeans mass $[M_\odot]$')
ax.legend(fontsize=8, loc='upper right')
ax.set_title('(b) Collapse threshold crossed at large radius', loc='left', fontsize=11)

save_fig(fig, 'figure_04_efe_unscreening')
print('saved figure_04_efe_unscreening')
