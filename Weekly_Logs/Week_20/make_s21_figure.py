"""Figure for the week 20 highlights: SG_AD s21c-s21f (CDC-FM on tori), from saved outputs only.

Reads SG_AD/out/s21/clean_target.json (written by SG_AD/experiments/s21f_clean_target_2026-11-12.py) and plots the
error of each arm's clean estimate against the true clean window (median over 2,000 uniform held-out windows, read-out
level sigma = sigma_n), one dot per replicate (training seeds 0, 1, 2 on stretch 0; seed 0 on a second stretch).
Reference lines: the identity map (returns its input: doing nothing) and an ideal projector (sqrt(d/64) x identity),
as in the s21f script. Nothing is trained or re-scored.
Run: python make_s21_figure.py   (writes s21_cdcfm_clean_error.png next to this file)
"""
import json, os, sys
SG = "/vol/grid-solar/sgeusers/clothibenj/git/myGit/SG_AD"
sys.path.insert(0, SG)
from sg_ad import reportkit as rk

d = json.load(open(os.path.join(SG, "out/s21/clean_target.json")))
plt = rk.style()
ARMS = [  # (key, label, role), top to bottom
    ("independent", "full coverage: ordinary denoiser on independent draws (ceiling)", "reference"),
    ("velocity_oracle", "CDC-FM, true tangent (oracle)", "reference"),
    ("velocity_neighbour", "CDC-FM, paper's neighbour estimate (given true d)", "reference"),
    ("velocity_coarse", "CDC-FM, noise along OUR metric network's tangent", "method"),
    ("velocity_random", "CDC-FM, same noise sizes in random directions", "control"),
    ("velocity_plain", "same velocity network, round (isotropic) noise", "control"),
    ("ordinary", "ordinary denoiser, one stretch (today's network)", "reference"),
]
SET = [("d4_N2048", "d = 4, 2,048 windows"), ("d8_N2048", "d = 8, 2,048 windows"),
       ("d4_N16384", "d = 4, 16,384 windows"), ("d8_N16384", "d = 8, 16,384 windows")]
fig, axes = plt.subplots(2, 2, figsize=(13, 7.2), sharey=True)
for ax, (s, title) in zip(axes.ravel(), SET):
    rows = []
    for key, label, role in ARMS:
        v = [d[k] for k in d if k.startswith(f"{s}|{key}|") and k.endswith("|c1")]
        rows.append((label, v, role))
    rk.arm_rows(ax, rows, xlabel="error of the clean estimate vs the true clean window (rms; lower is better)")
    ident = d[f"{s}|identity|c1"]; dim = int(s[1]); ideal = ident * (dim / 64) ** 0.5
    rk.refline(ax, ident, "returns its input\n(doing nothing)")
    rk.refline(ax, ideal, "ideal\nprojector")
    ax.set_title(title); ax.set_xlim(0, 0.36); ax.set_ylim(-0.6, len(rows) + 0.5)
rk.role_legend(fig, names={"method": "our method (CDC-FM + metric network)", "control": "control arm (one ingredient removed)",
               "reference": "reference (ordinary, paper's estimate, oracle, ceiling)"},
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02))
fig.suptitle("Synthetic tori, one training stretch: error of each network's clean estimate on unseen healthy windows (s21c-s21f; one dot per training replicate)",
             x=0.01, ha="left", fontsize=11, fontweight="bold")
fig.tight_layout(rect=(0, 0.04, 1, 1))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "s21_cdcfm_clean_error.png")
fig.savefig(out); print("wrote", out)
