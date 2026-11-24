# Weekly Log: [19 Nov – 25 Nov]

*Written 25 Nov 2026 for this week's supervisor meeting. Covers 19–25 Nov across `SG_AD`, `SOTA_test`, and `Research_Map/`.*
- **Interactive 3D Demo (in this folder):** [heartbeat_manifold_demo.html](heartbeat_manifold_demo.html) — self-contained browser visual of the real PTB-XL heartbeat manifold (67,787 healthy beats across Folds 1–8; 28 heart-rate bins, 51–105 bpm; interactive HR slider, rotatable 3D PCA spiral, 50/50 straight chord toggle, and varispeed-resampled toggle). Open directly in any browser; works offline.
- **Meeting Slides (in this folder):** [weekly_update_2026-11-25.pdf](weekly_update_2026-11-25.pdf) (built from `SG_AD/docs/presentations/weekly_update_2026-11-25.tex`).
- **Sources of truth:** `SG_AD/docs/PROGRESS_to_2026-11-23.md` (19–23 Nov), `SG_AD/LOG.md` & `SG_AD/FINDINGS.md` (23–24 Nov), `SOTA_test/docs/PROGRESS.md` (18–25 Nov), `SG_AD/gemini/paper_plan_supervisors.md`, `SG_AD/gemini/reassessment_and_convergence_report.md`, and `Research_Map/COMPASS.md`.
- **Evidence status labels:** ***audited*** (independent checking pass run), ***draft*** (report or card written, not independently checked), ***logged only*** (numbers in `PROGRESS.md` / `LOG.md`, no full report yet).

---

## 🎯 Focus of the Week

1. **Out-of-the-box SOTA benchmarking (`SOTA_test`: `x01`–`x06`, 18–20 Nov):** Evaluate our frozen denoiser + metric-network recipe under official protocols on DCASE 2022 (`x01`) and 10 s PTB-XL ECG (`x02`–`x05`), and diagnose why removing the learned tangent lowered PTB-XL detection (`x06`).
2. **Consolidation, audit, and Paper 1 focus (23–24 Nov):** Step back from sprawling parallel branches — build the single-page research map (`Research_Map/COMPASS.md`, `MAP.md`), claims ledger (`FINDINGS.md`, F1–F14), and 28 experiment cards; run a ground-up second-opinion audit (correcting 5 reports, notably `s21`'s theoretical floor and `s31_step3`'s hit-rate gains); and converge onto one focused **TMLR Paper 1** framing around two linked questions:
   - **Q2 (Known vs. learned geometry):** Under healthy operating shift, does a curved denoiser separate healthy shift from faults better than flat baselines and built-in symmetries?
   - **Q1 (Label-free learnability):** Can label-free geometric diagnostics predict *before seeing fault labels* whether the healthy manifold was genuinely learned?
3. **First clinical beat-level ECG test (`x07` → `x07b` → `x07b_checks`, 23–25 Nov):** Move from unaligned 10 s leads to R-peak-aligned 12-lead heartbeats on PTB-XL (Folds 1–7 train, Fold 8 early stopping, Fold 9 dev, **Fold 10 locked and untouched**) to isolate curved healthy heart-rate shift, verify the learned geometry without labels, fix data/aliasing issues (`x07b`), and run two zero-training mechanism checks (`Check A` extended window; `Check B` shift-searching NN).

---

## 📝 To-Do List

Carried over from Week 20:
- [x] Audit `s22` (fibre-trained projector, full report & independent audit, 19 Nov).
- [x] Finish `s33c` (Tuning-size regime dimension, 3 seeds) and wrap up the spacetime metric (`s37`) and geodesic path network (`s38`) runs.
- [x] Consolidate project claims (`FINDINGS.md`), research map (`COMPASS.md`), and freeze side branches (`s37`, `s38`, Volcano/Earthquake, DCASE mean spectra, Q3/MDL).
- [~] Paper title & framing: provisional TMLR framing and 7-week plan drafted (`SG_AD/gemini/paper_plan_supervisors.md`); awaiting supervisor sign-off.
- [ ] Single frozen test run (TSB-AD Eva look 3 / PTB-XL Fold 10): remains locked until the method is frozen.

New this week:
- [x] Run `SOTA_test` benchmarks on DCASE 2022 (`x01`) and 10 s PTB-XL (`x02`–`x05`), plus tangent diagnosis (`x06`).
- [x] Complete second-opinion audit of `SG_AD` reports (`s21`, `s30`, `s31_step3`, `s32f`, `s32g`), update `CLAUDE.md` / `docs/reference/reports.md` Rule 8, and update `FINDINGS.md` (`F4`, `F9`).
- [x] Review *Intrinsic Geometry Matching* (Lecha et al., arXiv:2610.16995) and park process geometry as Paper 2.
- [x] Run Phase 1 beat-level PTB-XL experiments (`x07`), exact Jacobian (`Step 1`), curvature/jitter diagnostics (`Tests 0–2`), clean re-run (`x07b`), and zero-training follow-ups (`Check A`, `Check B`).
- [x] Build today's weekly update slides ([weekly_update_2026-11-25.pdf](weekly_update_2026-11-25.pdf)) and live 3D heartbeat manifold demo ([heartbeat_manifold_demo.html](heartbeat_manifold_demo.html)).
- [ ] Agree with supervisors on TMLR framing, `E1` ECG protocol, and `E2` second domain (variable-speed bearings).

---

## 🔬 Progress & Experiments

### Strand A — Out-of-the-Box SOTA Benchmarks & 10 s ECG Diagnosis (`SOTA_test`: `x01`–`x06`, 18–20 Nov)

**`x01` (DCASE 2022 official score) & `x02`–`x05` (PTB-XL 10 s leads):**
- **Objective:** Check where the frozen denoiser + metric-network recipe falls under official benchmark protocols against published normal-only SOTA and flat references (NN, Mahalanobis) on the same vectors.
- **Setup:** Frozen `d03` recipe (1-D CNN, dilations 1–64, 10k steps, rank-16 metric network, read-out $2\sigma_0$, 3 seeds). `x01`: official DCASE 2022 harmonic-mean $\Omega$ across 21 sections from saved `d03` outputs. `x02`: PTB-XL 100 Hz raw 10 s records (8,157 train / 912 normal / 1,246 abnormal in Fold 10; per-lead and joined-leads front ends). `x03`: MCF benchmark preprocessing (heartpy 1 Hz HP, 35 Hz notch, 25 Hz LP + per-record min-max scaling). `x04`: `s22`-style fibre-trained projector on `x03` leads (anchors at $8\sigma_0$ and $2\sigma_0$).
- **Execution:** `SOTA_test/experiments/x01_dcase2022_official.py` – `x05_ptbxl_intervals.py`; draft reports in `SOTA_test/docs/reports/x01`–`x04`.

**`x06` (Why orthogonal residual loses on PTB-XL, 20 Nov):**
- **Objective:** Test whether the orthogonal residual $\|(I-P)r\|^2$ scored below $\|r\|^2$ on `x02`/`x03` because the metric network failed to learn a tangent, or because anomalies move along healthy directions.
- **Setup:** Seed-0 networks on `x02` and `x03`; measured shares of known healthy directions (time shift, amplitude, baseline) in learned $P$, local PCA, and random subspaces, and swapped each projector into the anomaly score.
- **Execution:** `SOTA_test/experiments/x06_tangent_diagnosis.py`; draft report `SOTA_test/docs/reports/x06/`; card `SG_AD/results/x06/card.md`.

---

### Strand B — Audits, Consolidation & Parked Branches (`SG_AD`, 19–24 Nov)

**`s22` Audit (19 Nov) & `s33c` (20–23 Nov):**
- **Objective:** Independently audit the `s22` fibre-trained nearest-point projector on synthetic toys/tori (`Q1`), and test whether per-window dimension estimators separate dimension shifts from no-change controls at Tuning size ($N = 2{,}048$, 3 seeds, 3 block lengths) (`s33c`, `Q1`).
- **Setup:** `s22` audited from saved `out/s22/` outputs with identity-map baseline and focal-distance checks. `s33c` extended `s33a` across 7 synthetic series types × 3 block lengths (128, 256, 512) × 3 seeds, adding a fixed-radius dimension estimator alongside fixed-$k$ NN, doubling, local PCA gap, and the RMM spectrum.
- **Execution:** `SG_AD/docs/reports/s22/` (audited); `SG_AD/results/s33c/card.md` (draft).

**Spacetime Metric (`s37`), Amortised Geodesics (`s38`), and IGM Review (20–23 Nov — Parked):**
- **Objective:** Derive and check the denoiser's Fisher–Rao spacetime metric against RMM (`s37`, saved models on `s01` family + Gaussian), test a single path network trained purely on discrete spacetime energy (`s38`, exact posteriors on line, plane, circle, 1-D mixture, 3 seeds), and review *Intrinsic Geometry Matching* (Lecha et al., arXiv:2610.16995).
- **Execution:** `SG_AD/experiments/s37_spacetime_vs_rmm.py`, `s38_geodesic_network.py`; cards `SG_AD/results/s37/card.md`, `s38/card.md`; review `SG_AD/docs/papers/intrinsic_geometry_matching_learning_observation_equivariant_process_geometry.md`. All parked on 23 Nov to protect Paper 1 delivery.

**Research Map, Project Reorganisation & Second-Opinion Audit (23–24 Nov):**
- **Objective:** Resolve branch drift and audit both over-claiming and devil's-advocate under-reading across `s01`–`s38`.
- **Execution:** Built `PhD-Research-Log/Research_Map/{COMPASS.md, MAP.md, DIRECTIONS.md}`, seeded `SG_AD/FINDINGS.md` (F1–F14), compiled 28 plain-language experiment cards (`SG_AD/results/`), archived legacy repos, updated `CLAUDE.md` & `docs/reference/reports.md` Rule 8 (steelman + prosecutor pass, matched theoretical baselines, equivalence margins), and applied 5 report corrections (`s21`, `s30`, `s31_step3`, `s32f`, `s32g`). Full synthesis saved in `SG_AD/gemini/reassessment_and_convergence_report.md` and `SG_AD/gemini/paper_plan_supervisors.md`.

---

### Strand C — Clinical Beat-Level ECG Experiments (`SOTA_test`: `x07` → `x07b` → `x07b_checks`, 23–25 Nov)

**`x07`, Exact Jacobian (`Step 1`), and Curvature Probes (`Tests 0–2`) (23 Nov):**
- **Objective:** Test **Q2** (`C1`) and **Q1** (`C2`) on individual 12-lead PTB-XL heartbeats, where changing heart rate causes a smooth, physically curved deformation (neighbouring beat entering the fixed window) that can be contrasted directly against flat baselines and built-in varispeed resampling (`rs`).
- **Setup:** PTB-XL 1.0.3 (500 Hz, high-passed 0.5 Hz zero-phase), strict patient-disjoint split: **Folds 1–7 train** (NORM only, $n=5{,}663$ kept records), **Fold 8 early stopping**, **Fold 9 development**, **Fold 10 never opened**. Beat window $[R-0.40, R+0.80]$ s at 250 Hz ($12 \times 300 = 3{,}600$ dims), raw vs. RR-resampled (`rs`). Two heart-rate shifts: **Interior hole** ($[Q_{35}, Q_{65}] = 65.7\text{–}74.6$ bpm) and **Tails** (train inside $[Q_{25}, Q_{75}] = 62.8\text{–}78.6$ bpm; evaluate on slower/faster healthy hearts and 4 disease superclasses: `MI`, `STTC`, `CD`, `HYP`). Record score = 90th percentile of beat scores; 95% CIs from 2,000 patient-bootstrap draws. Followed by exact $3{,}600\times 3{,}600$ Jacobian analysis (`Step 1`), coarse read-outs up to $\sigma=3.0$ (`Test 0`), slow/fast beat chords (`Test 1`), Grassmannian tangent rotation & 20–150 ms shift invariance (`Test 2`).
- **Execution:** `SOTA_test/experiments/x07_ptbxl_beats.py`, `x07_jacobian_check.py`, `x07_curvature_tests.py`.

**`x07b` (Clean Phase 1 Re-Run, 24 Nov):**
- **Objective:** Fix all data/signal bugs caught in the `x07` audit (saturated `>10 mV` electrode spikes, `rs_window` aliasing, invalid C2 metric-network spectrum), extend denoiser noise training to $[0.02, 5.0]$ s.d. with coarse read-outs ($\sigma \in \{0.1, 0.4, 1.0, 2.0, 3.0, 4.0\}$), test a 40k-step run and positional-encoding ablation (`Net12+PosEnc`), add global-scale NN and distinct-record local PCA (64 records), and evaluate realistic R-peak jitter ($dt \sim U[-25, +25]$ ms).
- **Execution:** `SOTA_test/experiments/x07b_ptbxl_beats.py`, `x07b_geometry.py`; outputs in `SOTA_test/out/x07b/`; visual walkthrough & demo in `SG_AD/gemini/x07/` (copied here).

**`x07b_checks` (Zero-Training Follow-Up Checks A & B, 25 Nov):**
- **Objective:** Two targeted zero-training tests before scaling to multi-seed `E1`:
  - **Check A (boundary condition):** Does extending the beat window to $[R-0.40, R+1.20]$ s ($D = 4{,}800$) so the next R-peak enters slow/hole beats expose the interior heart-rate hole ($[Q_{35}, Q_{65}]$ and $[Q_{25}, Q_{75}]$)?
  - **Check B (mechanism test):** Is `Net12`'s $\pm 25$ ms jitter advantage over flat NN genuine curved geometry, or simply missing lag search in NN? Tested NN with $\pm 6$-sample ($\pm 24$ ms) shift search over core crop $[6, 294)$ (plus core crop without search as control) on `x07b`'s exact jitter draws.
- **Execution:** `SOTA_test/experiments/x07b_followup_checks.py`; outputs in `SOTA_test/out/x07b_checks/`.

---

## 📊 Results & Insights

### 1. Week 21 Headlines

| # | Finding | Verdict | Evidence / Grade | Status |
|---|---|---|---|---|
| 1 | **PTB-XL heartbeats form a strongly curved manifold** (arc/chord $7.7\times$, full 3,600-D tangent rotates $103^\circ$ across 51–105 bpm), and the coarse CNN denoiser learns a smooth, non-memorising ($d_1/d_2 = 0.96\text{–}0.98$), heart-rate-rotating Jacobian ($0.92 \to 0.48$) | Positive (geometry) | Real PTB-XL (67,787 Folds 1–8 beats; Fold 9 dev, seed 0) | Logged (`x07b` / demo) |
| 2 | **Coarse denoiser holds nominal false alarms on `tails` HR shift** (`far5` **5.7%** at 20k, **5.0%** at 40k vs **21.1–25.9%** for flat baselines) and beats normalised NN on `HYP` (**0.873 vs 0.827**), but trails flat NN on aligned fault AUC (**0.799–0.818 vs 0.873**) | Mixed (FA positive; aligned fault AUC negative) | Real PTB-XL Fold 9 dev, seed 0, 2,000 patient bootstrap | Logged (`x07b`) |
| 3 | **Check A & Check B (25 Nov):** Extending the beat window to $+1.20$ s makes the interior hole visible ($+0.07$ to $+0.16$ novelty AUC) but still weak at 5% FA (`far5` 2.6–4.5%). Adding $\pm 24$ ms shift search to NN **removes `Net12`'s jitter fault-AUC edge** (`-0.077` raw, `-0.054` rs), while `Net12` keeps lower `far5` (5–6% vs 10–22%) and higher `HYP` | Check A: positive/weak; Check B: negative for denoiser jitter edge | Real PTB-XL Fold 9 dev, paired patient bootstrap, margin $\pm 0.03$ | Logged (`x07b_checks`) |
| 4 | **`Net12+PosEnc` fails to break CNN shift-blindness** (50 ms shift AUC 0.53–0.58; fault AUC `+0.004 [-0.002, +0.011]`), and exact Jacobian count tracks read-out scale ($125 \to 54 \to 25 \to 17$) rather than training size $N$ | Negative (PosEnc & C2 dim plateau) | Real PTB-XL Fold 9 dev, seed 0 | Logged (`x07b`) |
| 5 | **Second-opinion audit repairs two core earlier claims (`F4`, `F9`):** `s21` learned-tangent `CDC-FM` sits on the **exact noisy-target Bayes floor** (`0.074 vs 0.077` at $d=4, 16\text{k}$; `0.088 vs 0.083` at $d=8$); `s31_step3` affine equivariance halves drift FA (`0.572 → 0.315`), passes its built-in quotient negative control, and lifts hit rate `+0.049` to `+0.153` on 5/11 longer-stretch metrics | Positive (recalibrated theory & tables) | `s21`: synthetic, 4 replicates; `s31_step3`: real Tuning-48, 3 seeds | Updated in `FINDINGS.md` & reports |
| 6 | **Out-of-the-box `SOTA_test` (`x01`–`x06`):** Beats flat baselines on DCASE (`60.7 vs 55.2/56.3`) and 10 s PTB-XL (`0.768 vs 0.598/0.576`), far below published SOTA (`78.1`, `0.860`). In `x06`, learned $P$ holds time shift & amplitude (78–90%), yet orthogonal residual loses because normal and abnormal records have identical tangent share (`0.347 vs 0.342`) | Mixed (mechanism clarified) | Real DCASE / PTB-XL Fold 10 (`x02`–`x04` 3 seeds; `x06` seed 0) | Draft reports (`x01`–`x06`) |
| 7 | **Audits & parked branches (`s22`, `s33c`, `s37`, `s38`):** `s22` realistic fibre map fails on one stretch due to denoised anchor error; `s33c` fixed-radius/doubling see dimension jumps at $N=2{,}048$ while RMM fails 2→4; `s38` path network hits `1.0000` of exact geodesics on line/plane (parked) | `s22`/`s33c` RMM: negative; `s38`: positive (toy, parked) | Synthetic (3 seeds for `s33c`, `s38`; 1 seed for `s37`) | `s22` audited; `s33c`/`s37`/`s38` draft cards |

---

### 2. Visualizing the Heartbeat Manifold & PTB-XL Experimental Setup

Before training any models, binning all 67,787 kept healthy beats (Folds 1–8) across 28 heart-rate bins (51–105 bpm) shows directly why fixed-window heartbeats form a curved manifold in $\mathbb{R}^{3{,}600}$: as heart rate rises, the next R-peak walks hyperbolically across the window, tracing a spiral whose arc length is **$7.7\times$** its straight chord and whose full 3,600-D tangent vector rotates **$103^\circ$** from 51 to 105 bpm. A 50/50 straight chord between a 55 bpm beat and a 101 bpm beat lands far off-manifold (distance 2.74 from the curve, 4.12 from a real 79 bpm beat) with a half-height ghost peak.

> **Live presentation tool:** Open [heartbeat_manifold_demo.html](heartbeat_manifold_demo.html) to scrub heart rate live (`Space` to animate, drag the 3D PCA spiral, `C` to toggle the 50/50 chord, `R` to toggle varispeed resampling, `D` for dark mode, `F` for fullscreen).

![Real PTB-XL healthy heartbeats curve smoothly through signal space](fig5_heartbeat_curvature.png)

*How to read it.* **A:** Lead-II stack sorted by heart rate — the second R-peak curves smoothly across the fixed window (`+60/HR`). **B:** 12-lead mean trajectory in 3D PCA (63% variance) with tangent arrows, the off-manifold 50/50 straight chord (orange diamond) vs. a real 79 bpm beat (green circle), and the collapsed varispeed-resampled curve (grey dotted). **C:** Pairwise cosine alignment of local heart-rate tangents in full 3,600-D space (a flat line would be solid yellow `1.0`).

![Raw fixed 1.20 s beat windows vs varispeed resampled beats](ecg_raw_vs_rs_top.png)

*How to read it.* **A (`raw`):** Fixed 1.20 s window around the R-peak — at 95 bpm the second R-peak walks into the window, creating the nonlinear shift. **B (`rs`):** Varispeed resampling stretches each beat by $s_i = \mathrm{RR}_i/\mathrm{RR}_\text{ref}$, aligning the cardiac cycle onto one grid (the built-in symmetry baseline).

![Patient-disjoint PTB-XL 10-fold split and heart-rate shift splits](fig3_heart_rate_splits_and_folds.png)

*How to read it.* **A:** Strict zero-leakage split (Folds 1–7 train, Fold 8 early stopping, Fold 9 dev, **Fold 10 locked**). **B–C:** Heart-rate histogram of Folds 1–7 normals ($n=5{,}663$, median 69.9 bpm) showing the Interior Hole (`65.7–74.6 bpm`, interpolation) and Tails (`<62.8` & `>78.6 bpm`, extrapolation).

---

### 3. Beat-Level ECG Results: `x07b` (Clean Re-Run) + `Check A` & `Check B` (25 Nov)

**Pipeline hygiene catches fixed between `x07` and `x07b`:**
- Dropping Folds 1–8 records exceeding 10 mV on *any* lead removed 12 normal records (worst: `ecg_id 12251` with clean Lead II `1.15 mV` alongside a `37.4 mV` V5 electrode spike), lowering Ledoit–Wolf shrinkage $19\times$ (`0.029 → 0.0015`). Fold 9 was left untouched (4 abnormal records > 10 mV).
- Adding a shared 100 Hz low-pass + dynamic $0.9\cdot 125/s$ Hz low-pass inside `rs_window` reduced slow-beat high-frequency aliasing ratio in $[0.8, 1]\cdot 125/s$ Hz from `1.91×` (`x07`) to `1.16×` (`x07b`).

**Main `tails` comparison on Fold 9 dev (record score = 90th percentile of beats, seed 0, 2,000 patient-bootstrap draws):**

| Arm (`tails` split, Fold 9 dev) | Condition | Novelty AUC (↓ 0.5) | `far5` (↓ 5%) | Shift vs. Fault (↑) | Fault AUC (↑) | `HYP` AUC (↑) |
|---|---|---:|---:|---:|---:|---:|
| Normalised NN (`raw`) | Clean | 0.671 `[0.635, 0.707]` | 22.6% | 0.740 | **0.873** `[0.854, 0.890]` | 0.827 |
| NN, global scale (`raw`) | Clean | 0.677 | 15.8% | 0.699 | 0.833 | **0.906** |
| Local PCA, 64 records (`raw`) | Clean | 0.694 | 21.1% | 0.723 | 0.862 | — |
| Mahalanobis, Ledoit–Wolf (`raw`) | Clean | 0.675 | 25.9% | 0.642 | 0.802 | — |
| `Net12` denoiser, $\sigma=2.0$ (`raw`) | Clean | 0.607 `[0.569, 0.645]` | **5.7%** `[3.2, 11.3]` | 0.728 | 0.799 `[0.776, 0.822]` | 0.873 ($\sigma=3$) |
| `Net12` + PosEnc, $\sigma=2.0$ (`raw`) | Clean | 0.623 | 6.4% | 0.725 | 0.803 | — |
| `Net12`, 40k steps, $\sigma=3.0$ (`raw`) | Clean | 0.620 | **5.0%** | 0.742 | 0.818 *(still falling)* | — |
| Resampled NN (`rs`) | Clean | 0.624 | 7.9% | **0.804** | 0.861 | — |
| Resampled `Net12`, $\sigma=3.0$ (`rs`) | Clean | **0.594** | **5.5%** | 0.766 | 0.817 | — |
| Normalised NN (`raw`, no lag search) | ±25 ms jitter | 0.627 `[0.590, 0.665]` | 26.3% | 0.688 | 0.816 `[0.796, 0.838]` | 0.789 |
| **Shift-searching NN (±24 ms, `raw`)** *(Check B)* | ±25 ms jitter | 0.680 `[0.645, 0.716]` | 22.4% | **0.742** | **0.875** `[0.857, 0.892]` | 0.829 |
| `Net12` denoiser, $\sigma=3.0$ (`raw`) | ±25 ms jitter | **0.608** `[0.570, 0.647]` | **6.4%** | 0.726 | 0.798 `[0.775, 0.822]` | **0.871** |
| Resampled NN (`rs`, no lag search) | ±25 ms jitter | 0.548 `[0.510, 0.586]` | 11.4% | 0.723 | 0.772 `[0.747, 0.796]` | 0.743 |
| **Shift-searching NN (±24 ms, `rs`)** *(Check B)* | ±25 ms jitter | 0.648 `[0.613, 0.683]` | 10.1% | **0.796** | **0.868** `[0.849, 0.886]` | 0.828 |
| Resampled `Net12`, $\sigma=3.0$ (`rs`) | ±25 ms jitter | 0.592 `[0.554, 0.630]` | **5.3%** | 0.765 | 0.814 `[0.793, 0.837]` | **0.864** |

![Record-level score distributions across arms on tails split](x07b_score_distributions.png)

*How to read it.* One dot per Fold-9 record (90th percentile of beat scores), black bar = median; top row = raw beats, bottom row = resampled beats. Green (`held-out normal`) should sit level with blue (`in-band normal`) and below orange (`abnormal`).

**Key `x07b` + `Check A` + `Check B` insights:**
- **Read-out noise scale was critical (`Test 0` / `x07b`):** At fine scale ($\sigma = 0.1$), `Net12` acted as a local noise filter (exact Jacobian dimension ~370, fault AUC 0.58–0.60). Moving to coarse scale ($\sigma = 2.0\text{–}3.0$) lifted fault AUC to **0.818** (40k steps, `+0.018 [+0.011, +0.024]` over 20k and still descending on Fold 8) while holding `far5` at **5.0–5.7%** vs **21.1–25.9%** for flat baselines.
- **What the denoiser learned without fault labels (`Tests 1–2`, `x07b` C2):**
  - *Zero memorisation:* $d_1/d_2 = 0.96\text{–}0.98$ (matching inputs) and held-out/training residual ratio $0.98\text{–}1.02$ across $N = 2\text{k}\dots\text{all}$.
  - *Rotating tangent plane:* Exact $3{,}600\times 3{,}600$ Jacobian top-32 Grassmannian overlap decays smoothly with heart-rate difference (`0.92` same record $\to$ `0.72` $|\Delta\text{HR}|<3$ bpm $\to$ `0.48` $\ge 20$ bpm; random `0.005–0.009`), though $|\Delta\text{HR}|$ and Euclidean distance (`0.77 → 0.42`) are confounded.
  - *Chord iteration:* Iterating $D(\cdot, \sigma=3.0)$ on a 50/50 blend of a slow and fast beat pulls the ghost half-height peak back toward a full-height QRS peak (figure below), though on scalar score separation of chords vs. real unseen beats, NN (`0.958`) and local PCA (`0.864`) still beat `Net12` (`0.802`).
  - *Honest C2 caveats:* The Jacobian count above 0.5 tracks read-out scale (`124–126 → 53–55 → 24–25 → 16–17` at $\sigma = 0.4, 1, 2, 3$) rather than training size $N$, so it is a scale-dependent effective dimension rather than a fixed intrinsic dimension plateau. Jacobian asymmetry is substantial (`0.25–0.47`).
- **Position channels did not break shift-blindness:** `Net12+PosEnc` stayed nearly shift-invariant (50 ms shift AUC `0.53–0.58` vs `1.000` for NN/LPCA) and gave no fault gain (`+0.004 [-0.002, +0.011]` at $\sigma=2.0$; `-0.052` on interior at $\sigma=3.0$).
- **Check A (25 Nov — extended window $[R-0.40, R+1.20]$ s):** Confirmed that `x07`/`x07b`'s $[R-0.40, R+0.80]$ s window hid the interior hole because the next R-peak only landed inside 5% of slow and 10% of hole beats. Extending to $+1.20$ s brings the next R-peak inside **94% / 99% / 99%** of slow / hole / fast beats, raising interior novelty AUC by **$+0.07$ to $+0.16$** (all CIs $> 0$): normalised NN `0.559 [0.520, 0.599]`, global NN `0.539`, local PCA `0.507` (wider hole $[Q_{25}, Q_{75}]$: `0.58–0.64`). However, `far5` stays at **2.6–4.5%**, so the interior hole remains weak at the 5% operating point. Resampling eliminates that novelty (`0.43–0.47`) at a measurable fault-AUC cost (`-0.040 [-0.052, -0.030]` for NN).
- **Check B (25 Nov — $\pm 24$ ms shift-searching NN under jitter):** Coordinate-locked NN lost `-0.058` (raw) and `-0.089` (rs) fault AUC under $\pm 25$ ms jitter, making `rs Net12` look `+0.042 [+0.018, +0.068]` ahead in `x07b`. Adding a simple $\pm 6$-sample ($\pm 24$ ms) lag search over the core crop completely restores NN (fault change `+0.001`, jitter-vs-clean beat AUC `0.503`; core crop alone does nothing). Against shift-searching normalised NN, `Net12` ($\sigma=3.0$) trails in fault AUC (`-0.077 [-0.096, -0.058]` raw, `-0.054 [-0.072, -0.037]` rs) and shift-vs-fault (`-0.031` rs), **but retains substantially lower false alarms on unseen heart rates (`far5` 5.3–6.4% vs 10.1–22.4%, novelty AUC 0.59–0.61 vs 0.65–0.68) and stronger `HYP` detection (0.86–0.87 vs 0.83)**.

![Chord-vs-curve iteration at sigma 3.0](chord_iterate_2rows.png)

*How to read it.* Two slow/fast beat pairs on Lead II (interior split, $\sigma=3.0$). Averaging a slow (blue) and fast (orange) beat produces a ghost half-height second R-peak (dashed black); 8 denoising steps (green) restore a crisp full-height peak (caveat: QRS overshoots and T-wave flattens slightly).

![Check A extended window showing next R-peak entering slow and hole beats](checkA_window.png)

*How to read it.* **Left:** A 70.2 bpm Fold-9 hole beat vs. its nearest training beat (75.9 bpm); the vertical dashed line at `+0.80 s` shows why the old window missed the second R-peak (`~+0.86 s`). **Right:** Median Lead II by heart-rate group across the extended `[R-0.40, R+1.20]` s window.

![Check B coordinate-locked NN vs shift-searching NN under R-peak jitter](checkB_shift_search.png)

*How to read it.* A Fold-9 normal beat shifted by `-21.3 ms` (orange) relative to the clean beat (blue). Coordinate-locked NN (green) matches a flat/distorted beat; adding a $\pm 6$-sample ($\pm 24$ ms) lag search (dashed red) snaps cleanly back onto the shifted QRS complex.

---

### 4. Earlier-Work Consolidation, Corrections & Other Experiments

- **Second-opinion audit & `FINDINGS.md` updates (24 Nov):**
  - **`s21` / `F9` (exact noisy-target Bayes floor):** Earlier drafts compared `CDC-FM` against an unreachable clean-target ideal projector (`0.035 / 0.049`). When trained on noisy targets $X = C + \sigma_n \xi$ ($\sigma_n = 0.1$) and read out at $\sigma = c\sigma_n$, the exact Bayes denoiser on a known flat $d$-subspace is $D^*(Y) = PY + \frac{1}{1+c^2}(I-P)Y$, giving clean-target RMS floor $\sigma_n\sqrt{(d(1+c^2) + (64-d)/(1+c^2))/64} = \mathbf{0.077}$ ($d=4$) and $\mathbf{0.083}$ ($d=8$) at $c=1$. Learned-tangent `CDC-FM` (**0.074** at $d=4, 16\text{k}$, **0.088** at $d=8, 16\text{k}$; **0.106** vs **0.288** ordinary at $d=8, 2\text{k}$) sits directly on that exact theoretical limit, whereas random-direction noise fails (`0.100 / 0.119`).
  - **`s31_step3` / `F4` (built-in affine equivariance):** Surfaced two results already in `paired.csv`: (a) a built-in mechanistic negative control (8/11 non-quotient FA rows have 95% CIs $<0$, while all 3 already-invariant quotient FA rows straddle 0) and (b) 5/11 longer-stretch `seen` hit-rate gains wholly above 0 (`+0.049` to `+0.153`, 0/11 negative) alongside the halving of drifting FA (`0.572 → 0.315`).
  - **Other corrections:** `s30` Table 19 hard `{0,1}` projector already ruled out eigenvalue shrinkage (`0.809 → 0.611`, `1.000` AUC); `s32f` noted 7 local-PCA `NaN`s and empty-tangent shift eigenvectors; `s32g` V5 corrected a false negative on memorisation (`347_UCR` `0.093–0.487`, `230_MGAB` `0.421–0.667`).
- **`SOTA_test` `x01`–`x06` (18–20 Nov):**
  - `x01` (DCASE 2022, 3 seeds): primary orthogonal residual **60.65** (residual 60.42, NN 55.19, Mahalanobis 56.26; published top system 78.09 [P]). Metric network adds `+0.22 [-0.38, +0.80]`.
  - `x02` (PTB-XL raw 100 Hz, per lead, 3 seeds): denoiser residual **0.768** `[0.749, 0.787]`, orthogonal residual **0.754** (`-0.014 [-0.019, -0.009]`), NN **0.598**, Mahalanobis **0.576** (published MCF/TSRNet/MMAE-ECG 0.860 [P]). `x03` per-record min-max scaling dropped every score (`0.668` residual; `0.719` if test leads left unscaled) by removing diagnostic voltage differences. `x04` fibre-trained projector scored `0.595` (`-0.073` vs `x03` residual).
  - `x06` (20 Nov, corrected same day): Learned $P$ genuinely holds known healthy directions (time-shift share `0.78–0.89`, amplitude `0.88–0.90`, vs local PCA `0.04–0.05` on shift). An initial claim that anomalies lie along healthy directions was **withdrawn**: per-record tangent share is identical for normal and abnormal records (`0.347 vs 0.342`, AUC `0.48`), and a random subspace gives the same tangent-residual AUC (`0.732 vs 0.728`). Abnormal residuals grow isotropically along and across $P$, so discarding $P$ drops ~1/4 of useful signal.
- **Audits & parked branches (`s22`, `s33c`, `s37`, `s38`):**
  - `s22` (audited 19 Nov): Exact anchors + exact normals teach $\pi$ on toys/4-torus, but realistic denoised anchors + metric normals leave more offset than doing nothing on 10/12 one-stretch maps. Phase B on Tuning-48 is dropped.
  - `s33c` (draft card 23 Nov): At $N=2{,}048$, doubling (81/81 right-sign) and fixed-radius ($c=4, 8$) separate dimension changes cleanly, whereas fixed-$k$ NN flips sign and the learned RMM spectrum fails 2→4 (6–9/36 right-sign), consistent with `F7`.
  - `s37` & `s38` (draft cards 23 Nov, **parked**): In `s37`, neither denoiser chords nor RMM wins overall; denoiser breaks posterior-mean rules at high noise (negative chords, asymmetry up to 0.73) and clean-mean spacetime dimension is unusable (`-130.8` vs true `5`). In `s38`, a single amortised geodesic network matched exact shortest paths to `1.000 [1.000, 1.000]` on line and plane (and matched 800-step optimisation on circle/mixture), though near-pair training does not extrapolate to far pairs. Saved for post-Paper-1 work alongside IGM (Paper 2).

---

## ⏭️ Next Steps

### Questions for Today's Supervisor Meeting (25 Nov)
1. **Paper 1 framing & target venue:** Does targeting **TMLR** with the two-path de-risked framing (Q2: curved denoiser vs. flat baselines & built-in symmetries under healthy shift + Q1: label-free learnability gate) feel right?
2. **ECG scope (`E1`) after `x07b` + `Check A`/`Check B`:** Now that Check B shows shift-searching NN eliminates `Net12`'s jitter fault-AUC lead while `Net12` keeps markedly lower `tails` false alarms (`far5` 5% vs 10–22%) and stronger `HYP` detection — and Check A shows the interior hole is weak even with a $+1.20$ s window — what exact ECG protocol should we run for multi-seed `E1` (e.g., training `Net12` to convergence past 40k steps, adding `MFA`, `RevIN`, and shift-searching NN, and framing ECG around the `far5`/voltage vs. aligned-AUC trade-off)?
3. **Second domain (`E2`):** Do you agree with **variable-speed bearings** (Ottawa / Paderborn — unseen shaft speed with no sharp R-peak anchor and a clean interior speed gap) as the primary second dataset alongside ECG?

### Planned Work (Pending Meeting Sign-Off)
1. **Multi-seed ECG (`E1`, Fold 9 dev only):** 3 seeds, denoiser trained to convergence (Fold-8 early stopping), adding `MFA`, `RevIN`, and shift-searching NN. **PTB-XL Fold 10 remains strictly untouched** until the method is frozen.
2. **Screen Dataset 2 (`E2` — variable-speed bearings):** Apply the Q1 label-free learnability gate (non-memorisation $d_1/d_2$, exact Jacobian geometry, interior speed-gap check) before launching full training.
3. **Multi-seed repairs on carried-forward claims:** Finish 3-seed updates on `s30s` (adding local PCA & MFA), `s32h` (early stopping), `s18b` (3 seeds), and `s12b` foot-point fix so every Paper 1 claim has multi-seed intervals.
4. **Maintain strict scope freeze:** Keep `s37`, `s38`, IGM Paper 2, Q3/MDL, Volcano/Earthquake, and DCASE mean spectra parked until Paper 1 is submitted.
