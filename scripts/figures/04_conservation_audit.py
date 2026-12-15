#!/usr/bin/env python3
"""Figure 4: Conservation-law failure of the standard shocked-wake model (step_03)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import json, os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.style import set_pub_style, COLORS, save_fig

set_pub_style()
d = json.load(open('results/step_03_literature_conservation_audit.json'))
table = d['momentum_braking_and_imf_audit']['braking_table']

fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True)
c_thermal = COLORS['model_thermal']; c_metric = COLORS['model_metric']

ax = axes[0]
for mass, color, marker in [(2e7, c_thermal, 'o'), (1e7, '#B5541E', 's')]:
    rows = sorted([t for t in table if t['M_bh_msun']==mass], key=lambda t: t['epsilon_SF'])
    eps = [t['epsilon_SF'] for t in rows]
    v0 = [t['required_v0_linear_floor_km_s'] for t in rows]
    ax.plot(eps, v0, marker+'-', color=color, lw=2.2, ms=7, label=f'$M_\\bullet = {mass/1e7:.0f}\\times10^{{7}}\\,M_\\odot$')
    for x, y, lb in zip(eps, v0, [t['braking_length_L_brake_kpc'] for t in rows]):
        xt = x*0.38 if x >= 1.0 else x*1.15
        ax.annotate(f'$L_{{\\rm brake}}$={lb:.1f} kpc', xy=(x, y), xytext=(xt, y*0.55), fontsize=7.5, color=color)
ax.axhspan(1500, 5000, color=c_metric, alpha=0.12)
ax.axhline(5000, color=c_metric, ls='--', lw=1.5)
ax.text(0.115, 5600, 'GR super-kick ceiling 5,000 km/s', fontsize=8, color=c_metric)
ax.axhline(1500, color=c_metric, ls=':', lw=1)
ax.text(0.115, 1650, 'realistic recoil 1,500 km/s', fontsize=8, color=c_metric)
ax.set_xscale('log'); ax.set_yscale('log')
ax.set_xlim(0.085, 1.3); ax.set_ylim(900, 3e5)
ax.set_xticks([0.1, 0.2, 1.0]); ax.set_xticklabels(['0.1', '0.2', '1.0'])
ax.set_xlabel(r'star-formation efficiency $\epsilon_{\rm SF}$')
ax.set_ylabel(r'required initial velocity $v_0$ [km/s]')
ax.set_title('(a) Momentum braking requires impossible recoil', loc='left', fontsize=11)
ax.legend(fontsize=8, loc='upper right', framealpha=0.9)

ax = axes[1]
bars = ax.bar(['4 kpc limb', '1.5 kpc tip'], [393.0, 2796.0], color=c_thermal, alpha=0.85, width=0.5)
ax.axhline(100, color=c_metric, ls='--', lw=2, label='100% physical ceiling')
for rect, v in zip(bars, [393.0, 2796.0]):
    ax.text(rect.get_x() + rect.get_width()/2, v*1.12, f'{v:,.0f}%', ha='center', fontsize=11)
ax.set_yscale('log')
ax.set_ylabel('required baryon-interception efficiency')
ax.set_ylim(30, 9000)
ax.legend(fontsize=8, loc='upper left')
ax.set_title('(b) Baryon conservation violated by factors of 4 to 28', loc='left', fontsize=11)

fig.subplots_adjust(bottom=0.18)
save_fig(fig, 'figure_03_conservation_audit')
