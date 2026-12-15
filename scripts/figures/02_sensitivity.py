#!/usr/bin/env python3
"""
Cooling Sensitivity Analysis (Figure 2) — v0.6 regeneration

Recalibrated to the literature CGM parameters audited in step_03:
  n_CGM = 1e-3 cm^-3, Z = 0.2 Z_sun (RBH-1 measured metallicity),
  T_post = 1.25e7 K (published post-shock temperature), t_dyn from w = 1 kpc.

Cooling functions follow step_03_literature_conservation_audit.py:
  Lambda(Z=1.0) = 2.5e-23 erg cm^3 s^-1, Lambda(Z=0.2) = 1.0e-23 erg cm^3 s^-1.
At the fiducial point the ratio t_cool/t_dyn = 5,150 (pre-compression),
matching step_03 output.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.style import set_pub_style, COLORS, FIG_SIZE, save_fig

set_pub_style()

# Constants (cgs)
k_B = 1.380649e-16
m_p = 1.67262192369e-24
mu = 0.6
MYR = 3.156e13
KPC = 3.086e21

# Step-03 consistent parameters
T_post = 1.2404e7         # K, derived in step_03 from the published 954 km/s frame velocity
w_dyn = 1.0 * KPC        # cm, dynamical width scale used in step_03
lambda_z1 = 2.5e-23      # erg cm^3 s^-1, solar metallicity
lambda_z02 = 1.0e-23     # erg cm^3 s^-1, Z = 0.2 Z_sun

c_s = np.sqrt((5.0 / 3.0) * k_B * T_post / (mu * m_p))
t_dyn = w_dyn / c_s      # seconds

n_vals = np.logspace(-4, 1, 200)

def ratio_curve(lam):
    t_cool = (1.5 * k_B * T_post) / (n_vals * lam)
    return t_cool / t_dyn

ratio_z1 = ratio_curve(lambda_z1)
ratio_z02 = ratio_curve(lambda_z02)

fig, ax = plt.subplots(figsize=FIG_SIZE['double_column'], constrained_layout=True)

c_thermal = COLORS['model_thermal']
c_metric = COLORS['model_metric']
c_obs = COLORS['observation']

ax.loglog(n_vals, ratio_z02, color=c_thermal, linewidth=2.5,
          label=r'$Z = 0.2\,Z_\odot$ (RBH-1 measured)')
ax.loglog(n_vals, ratio_z1, color=c_thermal, linewidth=1.5, linestyle=':',
          label=r'$Z = 1.0\,Z_\odot$ (solar-metallicity baseline)')

ax.axhline(y=1.0, color='black', linestyle='--', linewidth=1.5,
           label=r'Critical threshold ($t_{\rm cool} = t_{\rm dyn}$)')

ax.fill_between(n_vals, 1.0, 1e6, color=c_thermal, alpha=0.08)
ax.fill_between(n_vals, 1e-3, 1.0, color=c_metric, alpha=0.1)

ax.text(3e-2, 2e4, 'Cooling Bottleneck\n(gas stays hot)', color=c_thermal,
        ha='center', fontsize=10)
ax.text(3e-2, 0.05, 'Rapid Cooling\n(star formation possible)', color=c_metric,
        ha='center', fontsize=10)

# Fiducial literature CGM point on the Z = 0.2 curve
n_fid = 1e-3
ratio_fid = (1.5 * k_B * T_post) / (n_fid * lambda_z02) / t_dyn
ax.plot(n_fid, ratio_fid, 'o', color=c_obs, markersize=9, zorder=5)
ax.annotate(rf'Literature CGM: $n = 10^{{-3}}$ cm$^{{-3}}$'
            '\n'
            rf'$t_{{\rm cool}}/t_{{\rm dyn}} = {ratio_fid:,.0f}$',
            xy=(n_fid, ratio_fid), xytext=(1.3e-4, 4e3),
            arrowprops=dict(arrowstyle='->', color='black'), fontsize=9)

# v0.5 text point for contrast (n = 0.1, solar)
n_old = 0.1
ratio_old = (1.5 * k_B * T_post) / (n_old * lambda_z1) / t_dyn
ax.plot(n_old, ratio_old, 's', color='gray', markersize=7, zorder=5)
ax.annotate(rf'dense solar baseline: $n = 0.1$, $Z_\odot$'
            '\n'
            rf'ratio $= {ratio_old:,.0f}$ (bottleneck underestimated)',
            xy=(n_old, ratio_old), xytext=(3e-3, 2.0),
            arrowprops=dict(arrowstyle='->', color='gray'), fontsize=9, color='gray')

ax.set_xlabel(r'Gas Density $n$ [cm$^{-3}$]')
ax.set_ylabel(r'$t_{\rm cool} / t_{\rm dyn}$')
ax.set_title('Cooling Sensitivity at Literature CGM Parameters', loc='left')
ax.set_xlim(1e-4, 10)
ax.set_ylim(1e-2, 1e6)
ax.legend(loc='upper right', fontsize=8, framealpha=0.9)

save_fig(fig, 'figure_02_sensitivity')
print(f"fiducial ratio (n=1e-3, Z=0.2): {ratio_fid:,.0f}")
print(f"v0.5-text ratio (n=0.1, Z=1.0): {ratio_old:,.0f}")
print(f"t_dyn = {t_dyn/MYR:.2f} Myr, c_s = {c_s/1e5:.0f} km/s")
