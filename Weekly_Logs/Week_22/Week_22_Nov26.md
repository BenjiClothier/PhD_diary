# Weekly Log: [26 Nov – 2 Dec]

*Written 2 Dec 2026 for this week's supervisor meeting. Covers 25 Nov (post-meeting) – 2 Dec across `SG_AD`, `SOTA_test`, and `Research_Map/`.*
- **Meeting Slides (in this folder):** [weekly_update_2026-12-02.pdf](weekly_update_2026-12-02.pdf) — updated 2 Dec (11 main + 8 backup slides; built from `SG_AD/docs/presentations/weekly_update_2026-12-02.tex`; speaker-notes companion at `SG_AD/docs/presentations/weekly_update_2026-12-02_notes.pdf`).
- **Paper Plan:** `SG_AD/docs/planning/plan_heavy_tailed_cometrics_paper_2026-12-01.md` (*Heavy-tailed cometrics for geometric anomaly detection*, 1 Dec).
- **Sources of truth:** `SG_AD/gemini/gate1_summary_revised.md` (11-domain screen), `SG_AD/out/exp_dm_nu_sweep/SUMMARY.md`, `SG_AD/out/exp_dm_step2b_arch/SUMMARY.md`, `SG_AD/out/exp_dm_fp_diagnostic/SUMMARY.md`, `SG_AD/out/exp_synth_conformal_cometric/SUMMARY.md`, `SG_AD/out/exp_dm_locked_test_final/SUMMARY_LOCKED_TEST.md`, `SG_AD/out/exp_dm_dte_baseline/SUMMARY_DM_DTE.md`, `SG_AD/gemini/expansion/GATE1_EXPANSION_REPORT.md`, `SG_AD/gemini/expansion/EXPANSION_RESULTS_SUMMARY.md`, `SG_AD/gemini/expansion/exp_plasticc_cond/PLASTICC_V1_VS_V2_SUMMARY.md`, and `Research_Map/COMPASS.md`.
- **Evidence & provenance labels:** **`[run]`** = executed here (numbers read from saved summaries; **independent audit still pending in Phase 0**, and `SG_AD/LOG.md` / result cards / `FINDINGS.md` are not yet updated for 25 Nov – 1 Dec runs), **`[quoted]`** = published external number cited for context, **`[reading]`** = untested theoretical/causal interpretation.

---

## 🎯 Focus of the Week

1. **Zero-training Gate 1 screening across 11 domains & pivot to Dark Machines (25–26 Nov):** Before committing GPU weeks to multi-seed ECG (`E1`) and variable-speed bearings (`E2`), ran a unified zero-training screen across 11 real-world domains (`PTB-XL ECG`, `Ottawa` & `Paderborn` bearings, `voraus-AD` robot, `DyAD` EV batteries, `Real3D-AD`, `CARE` wind turbines, `IMAD-DS` motor, wearable gait, `EngineAD`, and **Dark Machines** LHC collisions). Ten domains closed before deep training; only **Dark Machines** passed cleanly with `+0.10` to `+0.25` raw-input AUC headroom and 4/4 local anisotropic cometric wins. Caught and fixed two major Dark Machines data-hygiene traps upfront (`26.9%` verbatim duplicates in C2a; asymmetric $|\eta_\text{jet}| \le 2.8$ cut inflating Flow `SI@1e-3` by $5.7\times$).
2. **Core geometric discovery — Heavy-tailed backward cometrics (26–30 Nov, + DTE 1 Dec):** Derived Propositions 1–2 showing why a learned backward cometric $G_\sigma(y) = \operatorname{Cov}(X_1 \mid Y = y)$ is blind to off-manifold distance under Gaussian training noise ($G_\sigma^{\text{Gauss}} = \sigma^2 P_\parallel$ on a flat sheet; $G_\sigma \to 0$ radially outside a compact manifold), whereas same-variance Student-$t_\nu$ noise produces exact conformal dilation $G_\sigma^{\text{Student-}t}(y) = \frac{(\nu-2)\sigma^2 + d_\perp^2}{\nu+c-2} P_\parallel$ and a far-field global-covariance horizon. Verified synthetically (`Exp A–D`), via 5-point $\nu$-sweeps, architecture ablations, top-0.1% false-positive anatomy, additive nuisance projection $G + \tau^2 u u^\top$, a full **4-channel 3-seed Dark Machines Locked Test** (**opened 30 Nov**), and matched Set Transformer **`DTE-IG`/`DTE-C`** baselines (1 Dec).
3. **Cross-domain transfer to astrophysics (`PLAsTiCC`) & human pose (`UBnormal`) (30 Nov – 1 Dec):** Ran a 5-domain non-HEP Gate 1 expansion (`PLAsTiCC`, `UBnormal`, `ShanghaiTech`, `Gaia DR3 XP`, `Vision OOD`, `ADBench` 7 largest). Exact Student-$t_5$ $\operatorname{tr}(G)$ beat Gaussian on **13/13** non-degenerate configs; `PLAsTiCC` (irregular light-curve sets, same Set Transformer) and `UBnormal` (articulated pose, `ResNet-MLP` proving backbone independence) passed and completed full 3-seed + $\nu$-sweep Dev runs (including `PLAsTiCC` v2 conditional flux-only $p(\mathbf{f} \mid \mathbf{t}, \mathbf{e}, \mathbf{b})$ on 1 Dec). **PLAsTiCC, UBnormal locked halves, and the DM Secret set remain 100% unopened.**
4. **Paper convergence & slide update (1–2 Dec):** Parked the ECG positive-geometry paper alongside Paper 2 (IGM process geometry); drafted the Phase 0–4 plan (`plan_heavy_tailed_cometrics_paper_2026-12-01.md`), updated `Research_Map/COMPASS.md`, and fixed/expanded today's slides ([weekly_update_2026-12-02.pdf](weekly_update_2026-12-02.pdf)) to disclose the 30 Nov DM Locked Test opening and add DTE and cross-domain transfer results.

---

## 📝 To-Do List

Carried over from Week 21:
- [~] Multi-seed ECG (`E1`) & variable-speed bearings (`E2`): **superseded/parked** after Gate 1 showed Ottawa (`1.000` 1-NN, single healthy bearing) and Paderborn (`0.966` global Mahalanobis, zero training speed variation) saturate before deep training, and ECG RR-resampled 1-NN beats `Net12` on 15/16 clinical subclasses. ECG paper parked 1 Dec.
- [~] Multi-seed repairs on carried-forward TSB-AD claims (`s30s`, `s32h`, `s18b`, `s12b`): **parked** with the ECG/TSB-AD positive-geometry branch.
- [x] Maintain scope freeze on `s37`, `s38`, IGM Paper 2, Q3/MDL, Volcano/Earthquake, and DCASE mean spectra.

New this week:
- [x] Run zero-training Gate 1 screen across 11 domains (`gate1_summary_revised.md`) and audit Dark Machines data hygiene (`26.9%` C2a duplicates; $|\eta_\text{jet}| \le 2.8$ cut mismatch).
- [x] Develop and validate Heavy-Tailed Backward Cometrics on Dark Machines: pilots (`dm01`–`dm02`), negative Delphes kernel check, 5-point $\nu$-sweep, architecture ablations (`step2a`/`step2b`), 3-seed Dev across all 4 channels, top-0.1% FP anatomy, and synthetic verification (`Exp A–D`).
- [x] Run 4-channel 3-seed Dark Machines Locked Test (`out/exp_dm_locked_test_final/`, opened 30 Nov) and matched Set Transformer `DTE-C` / `DTE-IG` baseline (`out/exp_dm_dte_baseline/`, 1 Dec).
- [x] Run 5-domain Gate 1 expansion (`GATE1_EXPANSION_REPORT.md`) and 3-seed + $\nu$-sweep Dev transfer experiments on `PLAsTiCC` WFD/DDF (v1 & v2 conditional flux) and `UBnormal` pose (`EXPANSION_RESULTS_SUMMARY.md`, `PLASTICC_V1_VS_V2_SUMMARY.md`).
- [x] Draft `plan_heavy_tailed_cometrics_paper_2026-12-01.md`, update `Research_Map/COMPASS.md`, and fix/expand [weekly_update_2026-12-02.pdf](weekly_update_2026-12-02.pdf) (disclosing the 30 Nov DM Locked Test opening).
- [ ] Phase 0 closure: independently audit DM Locked Test from saved score files (`out/exp_dm_locked_test_final/`), write the 5 missing result cards + `SG_AD/LOG.md` entries, and update `FINDINGS.md` only post-audit.
- [ ] Agree with supervisors today (2 Dec) on venue, frozen primary vault recipe, PLAsTiCC v1/v2 + redshift reference arm, DM Secret label check, and `Q1`/`Q2` wording.

---

## 🔬 Progress & Experiments

### Strand A — Zero-Training Gate 1 Screening (11 Initial Domains + 5-Domain Expansion, 25–26 & 30 Nov)

**Initial 11-Domain Screen (25–26 Nov):**
- **Objective:** Avoid investing weeks of GPU training on saturated, confounded, or known-physics-solved benchmarks; verify where local anisotropic geometry ($r^\top G_k(x)^{-1} r$) genuinely beats global Mahalanobis, $k$-NN, and hard orthogonal projection $(I-P)r$ while leaving raw-input headroom below published deep SOTA `[quoted]`.
- **Setup:** Unified zero-training probe suite (`Global_Maha`, `Global_PCA`, `1-NN`/`k-NN`, `MFA_16`, `LPCA_orth`, `LPCA_zloc`, `LPCA_maha`) plus forensic shortcut/confounder checks on `PTB-XL ECG`, `Ottawa` & `Paderborn` bearings, `voraus-AD` robot, `DyAD` EV batteries, `Real3D-AD`, `CARE` wind turbines, `IMAD-DS` motor, `Truong–Oudre`/`Daphnet` gait, `EngineAD` fleet, and **Dark Machines** (all 4 channels on raw 4-vectors).
- **Execution:** `SG_AD/experiments/gate1_*.py`, `SOTA_test/experiments/x09_care_gate1.py`; outputs in `SG_AD/out/gate1_*` and `SOTA_test/out/x09_care_gate1/`; plain-English synthesis in `SG_AD/gemini/gate1_summary_revised.md`.

**5-Domain Non-HEP Expansion Screen (30 Nov):**
- **Objective:** Find non-HEP scientific domains with genuine headroom and test backbone independence while probing zero-training exact Gaussian vs. Student-$t_5$ kernel $\operatorname{tr}(G_\sigma(y))$ across diverse fields.
- **Setup:** 14 configurations across `PLAsTiCC` (WFD & DDF extragalactic light curves, zero `hostgal_photoz`), `UBnormal` & `ShanghaiTech` skeleton human pose (`PCA-64` & `raw544`), `Gaia DR3 XP` stellar spectra, `Vision OOD` (`CIFAR-10` DINOv2-Small / Conv-VAE, `FashionMNIST` VAE), and the 7 largest `ADBench` datasets (`cover`, `shuttle`, `fraud`, `backdoor`, `campaign`, `celeba`, `ALOI`); deterministic `sha256` Dev/Locked splits (all locked halves untouched).
- **Execution:** `SG_AD/experiments/gate1_expansion_common.py`, `gate1_exp_*.py`; report `SG_AD/gemini/expansion/GATE1_EXPANSION_REPORT.md`.

---

### Strand B — Theory, Synthetic Verification & Dark Machines Dev Development (26–30 Nov)

**Heavy-Tailed Backward Cometrics Theory & Synthetic Suite (`Exp A–D`, 30 Nov):**
- **Objective:** Derive exact analytical behaviour of $G_\sigma(y) = \operatorname{Cov}(X_1 \mid Y = y)$ under Gaussian vs. same-variance Student-$t_\nu$ perturbations (`Propositions 1–2`) and verify numerically with trained networks (`mechanism test` + `boundary condition`).
- **Setup:** **Exp A:** Flat $d=4$ subspace in $\mathbb{R}^{20}$, $\nu \in \{3, 5, 10, \infty\}$, $\delta = d(y, \mathcal{M}) \in [0, 4]$ (checking exact formula vs. neural $\operatorname{tr} G$, query quadratic $r^\top G(y)^{-1} r$ cancellation, and footpoint $r^\top G(m)^{-1} r$ recovery). **Exp B:** Compact curved 2-torus in $\mathbb{R}^{16}$ (radial outward vs. ambient normal probes, $\delta \in [0, 6]$). **Exp C:** 16-D uniform tangent clutter ($D=24$, 3 seeds). **Exp D:** Isolated rare healthy cluster ($p_\text{rare} \in \{0.2\%, 1\%, 10\%\}$, shift $+4.0$, 3 seeds).
- **Execution:** `SG_AD/experiments/exp_synth_conformal_cometric.py`; outputs in `SG_AD/out/exp_synth_conformal_cometric/`.

**Dark Machines Pilots, $\nu$-Sweep, Architecture Ablations & Diagnostics (26–30 Nov):**
- **Objective:** Build an exact $SO(2) \times S_N$-respecting two-network Set Transformer (Network 1: projection $m_\sigma(y)$ via $x_1$-CFM; Network 2: low-rank + diagonal cometric $G_\sigma(y) = M M^\top + \operatorname{diag}(\varepsilon)$ via coordinate-equivariant LogDet NLL), compare against a matched `MADE_Masked` RQS Flow, test physics-based Delphes noise vs. Student-$t_\nu$ noise, ablate depth/rank/shared-trunk, diagnose top-0.1% SM false positives, and test additive calibration nuisance projection $G_\text{proj} = G + \tau^2 u u^\top$ (`Q2`).
- **Setup:** Deduplicated `sha256` group split (`50%` train / `25%` Dev / `25%` Locked Test), symmetric $|\eta_\text{jet}| \le 2.8$ cut-cleaning, `Chi2Z` variable-dimension normalisation fitted strictly on validation SM across 7 scales $\sigma \in [0.2, 2.0]$. Swept $\nu \in \{2.5, 3, 5, 10, \infty\}$ with fixed unit variance $\operatorname{Cov}(x_0) = I_D$ on C2a and C1; ablated $L \in \{2, 3, 4\}$, $r \in \{0, 4, 8, 16\}$, and shared vs. separate trunks; ran 3-seed Dev across all 4 channels (C2a `6.2k`, C1 `95k`, C2b `148k`, C3 `1.0M` unique train events); analysed top-0.1% SM false alarms on C1 Dev (zero retraining).
- **Execution:** `SG_AD/experiments/pilot_dm01*`–`pilot_dm02*`, `exp_dm_nu_sweep.py`, `exp_dm_made_flow_baseline.py`, `exp_dm_step2a_*`, `exp_dm_step2b_*`, `exp_dm_3seed_stability.py`, `exp_dm_chan2b_chan3_generalization.py`, `exp_dm_fp_tail_diagnostic.py`.

---

### Strand C — Dark Machines 4-Channel 3-Seed Locked Test & Matched `DTE-IG`/`DTE-C` (30 Nov – 1 Dec)

**4-Channel Locked Test (`exp_dm_locked_test_final`, opened 30 Nov) & Matched `DTE` (`exp_dm_dte_baseline`, 1 Dec):**
- **Objective:** Evaluate the frozen 2-network Student-$t_5$ recipe (`L=4, r=16, Chi2Z`) on the held-out 25% Dark Machines Locked Test across all 4 channels (34 BSM signals total) against matched `MADE_Masked` Flow, Gaussian 2-net control ($\nu = \infty$), and matched Set Transformer `DTE-C` / `DTE-IG` (Livernoche et al., ICLR 2024 Spotlight `[quoted]`).
- **Setup:** 3 seeds (`2026, 2027, 2028`), exact event alignment (`3.7k` C2a, `53k` C1, `82k` C2b, `301k` C3 Locked SM), paired event-level bootstrap 95% CIs on 3-seed averaged standardized scores. Reported both Cut-Cleaned (primary) and Official Uncleaned regimes, plus both `Chi2Z` and `PerDoF`.
- **Disclosure:** The DM Locked Test was opened 30 Nov with 6 candidate scoring rules; our pre-lock pitch (30 Nov 10:26) named `z50(nll+trG)` first and also listed `z50(iso+trG)` — both are reported below (they differ by `0.002` macro AUROC). `DTE` was added on 1 Dec using our `[0.10, 3.00]` noise range (Phase 2 `E2` will test DTE's published noise schedule on Dev). The official DM Secret dataset (`Zenodo 4443151`) remains unopened.
- **Execution:** `SG_AD/experiments/exp_dm_locked_test_final.py`, `analyze_locked_test_final.py`, `exp_dm_dte_baseline.py`, `analyze_dm_dte_vs_locked.py`; outputs in `SG_AD/out/exp_dm_locked_test_final/` and `SG_AD/out/exp_dm_dte_baseline/`.

---

### Strand D — Cross-Domain Transfer: `PLAsTiCC` (v1 & v2) & `UBnormal` Pose (30 Nov – 1 Dec)

**`PLAsTiCC` Extragalactic Transients — v1 Joint (30 Nov) & v2 Conditional Flux-Only (1 Dec):**
- **Objective:** Test whether the exact Dark Machines Set Transformer + `Chi2Z` pipeline transfers with zero architectural redesign to irregular multiband astrophysical light curves (strictly no GP fitting, no templates, no `hostgal_photoz` redshift shortcut).
- **Setup:** Strictly separated cadences: **WFD** (`43,854` InnerTrain / `24,508` Dev normals / `8` rare classes; `245,602` Locked normals untouched) and **DDF** (`13,792` InnerTrain / `7,747` Dev normals / `6` rare classes; `7,768` Locked normals untouched); exact $S_N$ invariance verified (`7.1e-15`). **v1 (30 Nov):** joint perturbation on `(dt, flux, err, band)` over `[-60, +180]d` (`MAX_OBS=64`). **v2 (1 Dec):** conditional flux-only cometric $p(\mathbf{f} \mid \mathbf{t}, \mathbf{e}, \mathbf{b})$ keeping exogenous survey cadence clean, fixed survey-depth scaling (`asinh(flux/20)` WFD, `asinh(flux/5)` DDF), `wide96` window on WFD (`[-120, +300]d` + 16 off-season probes) and `active64` on DDF, applied **symmetrically** to CFM, `MADE_Masked`, and `DTE-C`/`DTE-IG` (3 seeds + 5-pt $\nu$-sweep).
- **Execution:** `SG_AD/experiments/exp_plasticc_cometric.py`, `exp_plasticc_cond_cometric.py`; outputs in `SG_AD/gemini/expansion/exp_plasticc/` and `exp_plasticc_cond/`.

**`UBnormal` Skeleton Human Pose (30 Nov):**
- **Objective:** Test **backbone independence** by replacing the Set Transformer with a plain 4-layer `ResNet-MLP` (`d=384, r=16`) on fixed-dimensional `PCA-64` 16-frame pose segments (`94.7%` variance explained).
- **Setup:** Clip-disjoint `158/28` Inner-Train/Val clips (`256,679` train segments); evaluated on 100 Dev clips (`151,607` segments; **`111` Locked Test clips untouched**), 3 seeds + 5-pt $\nu$-sweep, both unweighted and STEP-style confidence-weighted (`ConfW`) frame-level smooth AUROC / AUPRC / `SI@1e-3`, against matched `MADE_RQS`, `DTE-C`, `DTE-IG`, and Gaussian control.
- **Execution:** `SG_AD/experiments/exp_ubnormal_cometric.py`; outputs in `SG_AD/gemini/expansion/exp_ubnormal/`.

---

## 📊 Results & Insights

### 1. Week 22 Headlines

| # | Finding | Verdict | Evidence / Grade | Status |
|---|---|---|---|---|
| 1 | **Heavy-tailed conformal cometric mechanism holds across 3 domains, 2 backbones & 13/13 Gate 1 configs:** Switching *only* training noise from Gaussian to same-variance Student-$t$ lifts pure zero-residual $\operatorname{tr}(G)$ by **`+0.137`** on DM Locked (`0.714 → 0.848`), **`+0.192` / `+0.227`** on PLAsTiCC WFD (v1/v2), **`+0.061` / `+0.112`** on PLAsTiCC DDF (v1/v2), and **`+0.016`** on UBnormal (monotonic inflation $1.68\times \to 2.79\times$) | **Positive** (mechanism, pending Phase 0 audit & 3-seed sweeps) | `[run]` DM 4-ch Locked (3 seeds), PLAsTiCC & UBnormal Dev (3 seeds; sweeps 1 seed), synthetic Exp A–B | Unaudited (`plan` §2 P1–P4, P7–P8) |
| 2 | **Dark Machines 4-channel 3-seed Locked Test:** Frozen 2-net Student-$t_5$ `z50(iso+trG)` (`0.855` AUC, `2.05` `SI@1e-3`) and pre-lock `z50(nllF+trG)` (`0.853`, `2.01`) beat matched `MADE` (`0.832`, `1.07`; `+0.020 [0.018, 0.022]`, C1 parity `+0.001`), matched `DTE-IG` (`0.805`, `0.49`; `+0.042 [0.038, 0.045]`), and Gaussian 2-net (`0.835`; `+0.019 [0.018, 0.021]`); Dev → Locked drift $\le 0.007$ | **Positive** (utility on DM; pending Phase 0 audit & `E2`/`E4` fairness checks) | `[run]` DM Locked Test (opened 30 Nov), 3 seeds, paired event bootstrap; DM Secret untouched | Unaudited (`SUMMARY_LOCKED_TEST.md`, `SUMMARY_DM_DTE.md`) |
| 3 | **Top-0.1% false-alarm anatomy (C1 Dev) & nuisance projection (`Q2`):** Flow's top-53 normal false alarms are busy 10-particle events with $4.6\times$ rarer particle-type counts (Jaccard `0.019` with $\operatorname{tr}(G)$), whereas $\operatorname{tr}(G)$ stays at $1.0\times$ typical size/rarity. Additive projection $G + \tau^2 u u^\top$ cuts $\Delta\eta=1$ boost `FAR1` from `33.3%` (Flow) to `2.5%` (costing `-0.082` AUC) | **Positive** (mechanism & `Q2`; needs matched DTE comparison `E3`) | `[run]` C1 Dev, 3 seeds (`exp_dm_fp_diagnostic`); C1 $\ge 4$-jet (`pilot_dm02`) | Unaudited |
| 4 | **Cross-domain transfer (`PLAsTiCC` & `UBnormal`, Dev):** Framework beats matched Flow in **3/3 domains**. On `PLAsTiCC` v2 conditional flux, beats matched `MADE` and `DTE-IG` on both WFD (`0.705–0.718` vs `0.667`/`0.684`) and DDF (`0.681–0.736` vs `0.658`/`0.583`), though best v2 arm is **Gaussian footpoint** (`0.718`/`0.736`) and v1 `DTE-IG` hit `0.730` on WFD. On `UBnormal` (ResNet-MLP), footpoint recovers **`+0.101`** over query $G(y)$ (`0.727 → 0.828`) and matches `DTE-IG` unweighted (`0.831 vs 0.834`) while leading `ConfW` (`0.861 vs 0.847`) and `SI@1e-3` (`6.21 vs 5.34`) | **Positive on Dev vs Flow; mixed/nuanced vs DTE & across rules** (vaults confirm claims) | `[run]` Strictly Dev splits (3 seeds); **PLAsTiCC & UBnormal locked halves 100% unopened** | Unaudited (`EXPANSION_RESULTS_SUMMARY.md`, `PLASTICC_V1_VS_V2_SUMMARY.md`) |
| 5 | **Gate 1 hygiene & negative results saved weeks:** Closed 10/11 initial domains + 3/5 expansion families before GPU spend; fixed Dark Machines' `26.9%` C2a duplicates and $5.7\times$ asymmetric $|\eta|$ cut leak; documented Delphes detector-smearing kernel failure (`0.49` AUC) and synthetic isolated rare-mode boundary (`Exp D`: coarse $\operatorname{tr}(G)$ flags isolated rare cluster) | **Positive** (process & boundary conditions) | `[run]` Zero-training screens + `pilot_dm01`/`exp_synth` | Unaudited |

---

### 2. Gate 1 Screening & Dark Machines Data Hygiene

- **Initial 11-domain screen (`gate1_summary_revised.md`):** Separating genuine dataset defects (`Ottawa` 1.000 single healthy bearing; `Paderborn` 0.966 global Mahalanobis + zero training speed variation; `IMAD-DS` 1.000 spectrum saturation; `Truong` sensor/age confounding `0.869`; `EngineAD` 0.50–0.52 chronological noise where a 5%-FPR coin flip reproduces the paper's `0.64–0.65` weighted F1) and known-physics/apples-to-oranges kills (`PTB-XL ECG` RR-resampled 1-NN, `CARE` global Mahalanobis `0.647` vs AE `0.66`, `voraus-AD` tracking errors `0.959`, `Real3D-AD` ICP `0.844`, `DyAD` mileage confounder `0.941`) left **Dark Machines** as the sole clean winner (`+0.245` raw-input headroom on C2a; 4/4 local cometric wins over global Mahalanobis, $k$-NN, and hard $(I-P)r$).
- **Two Dark Machines leaks fixed before training:**
  1. **Channel 2a verbatim duplicates (`26.9%`):** `5,390` of `20,005` SM rows appear twice identically (`0%` in signals). Grouping by `sha256` kinematic hash prevents train/test clone leakage (leaving `6.2k` unique train events vs. `14.6k` in 100%-train published runs).
  2. **Asymmetric forward-jet cut ($5.7\times$ `SI@1e-3` inflation):** In C1, C2b, and C3, `100%` of SM background obeys $|\eta_\text{jet}| \le 2.8$ whereas `15%–38%` of BSM signal events exceed it. Applying $|\eta_\text{jet}| \le 2.8$ symmetrically drops matched Flow `SI@1e-3` on C1 from `4.69` to `0.82` (primary results use Cut-Cleaned; Official Uncleaned reported alongside for context).
- **5-domain non-HEP expansion (`GATE1_EXPANSION_REPORT.md`):** Passed **PLAsTiCC** (`WFD` `LPCA_maha 0.638` vs `Global_Maha 0.575`, `kNN 0.511`, zero redshift shortcut; `DDF` `0.623`) and **UBnormal** (`LPCA_maha 0.832` vs `Global_Maha 0.744`, `kNN 0.795`, `+0.069` below ECCV `STEP 0.901` `[quoted]`). Killed `ShanghaiTech` (saturated at `0.862` + `bbox_aspect 0.802` shortcut), `Gaia DR3 XP` (brightness confounder `0.975`, then bright linear saturation `0.927`), `Vision OOD` (`DINOv2` saturated `0.972`; CIFAR VAE isotropic ball `61.5/64`), and `ADBench` 7 largest (4/7 saturated `0.965–0.998`, 3/7 binary/duplicate). Crucially, zero-training exact Student-$t_5$ $\operatorname{tr}(G)$ beat Gaussian on **13/13** non-degenerate configs!

![Gate 1 5-domain expansion screen showing universal Student-t5 dilation and headroom verdicts](gate1_expansion_overview.png)

*How to read it.* **A:** Zero-training exact posterior cometric trace $\operatorname{tr}(G)$ (zero residual $r$) under Gaussian ($\nu=\infty$, grey) vs. Student-$t_5$ (orange) — Student-$t_5$ wins on every non-degenerate dataset, rescuing Gaussian far-field collapse by `+0.12` to `+0.87` AUROC. **B:** Classical Gate 1 ceiling vs. published deep SOTA `[quoted]`; only PLAsTiCC WFD/DDF and UBnormal leave clean headroom (green).

---

### 3. Mechanism & Theory Verification: Heavy-Tailed Backward Cometrics

On a flat $k$-dimensional manifold $\mathcal{M} \subset \mathbb{R}^D$ (codimension $c = D - k$) with local uniform prior and query $y = (y_\parallel, y_\perp)$ at normal distance $d_\perp = \|y_\perp\|$:
- **Gaussian blind spots (Proposition 1a & 2a):** The Gaussian kernel factorises $e^{-\|y_\parallel - x_\parallel\|^2 / 2\sigma^2}\,e^{-d_\perp^2 / 2\sigma^2}$; $d_\perp$ cancels out of Bayes' rule identically, giving $G_\sigma^{\text{Gauss}}(y) = \sigma^2 P_\parallel$ everywhere. Outside a compact curved manifold, exponential weights collapse onto the single nearest point so $G_\sigma^{\text{Gauss}}(y) \to 0$ (explaining why Gaussian $\log\det G$ scored `0.474` on C2a).
- **Student-$t_\nu$ conformal dilation & horizon (Proposition 1b & 2b):** Writing unit-variance Student-$t_\nu$ noise as a Gaussian scale mixture $s \sim \operatorname{Inv-Gamma}(\frac{\nu}{2}, \frac{(\nu-2)\sigma^2}{2})$ yields the exact conjugate posterior variance and conformal cometric:
  $$G_\sigma^{\text{Student-}t}(y) \;=\; \frac{(\nu - 2)\sigma^2 + d_\perp^2}{\nu + c - 2}\,P_\parallel$$
  giving on-manifold sharpening $\frac{\nu-2}{\nu+c-2} < 1$ (matching C1's empirical curve `0.375` vs `0.380` at $\nu=5$ for $k/D=0.75, c=3$) and quadratic off-manifold dilation $1 + \frac{d_\perp^2}{(\nu-2)\sigma^2}$ (and far-field horizon $G_\sigma \to \operatorname{Cov}(X_1)$ on compact manifolds).

![Gaussian vs Student-t cometric nu-sweep on Dark Machines Channels 1 and 2a](dm_cometric_sweep_geo.png)

*How to read it.* **A:** On Channel 1 ($\sigma=0.5$, 1 seed Dev), switching only from Gaussian ($\nu=\infty$) to Student-$t_\nu$ with fixed unit noise variance contracts normal SM patch size (`0.75 → 0.14`) and expands BSM/SM inflation monotonically (`1.19× → 2.85×`). **B:** Scoring by cometric size $\operatorname{tr}(G)$ alone (dropping residual $r$ completely) jumps from `0.515 → 0.693` (C2a) and `0.822 → 0.932` (C1), beating matched MADE Flow on both channels.

![Synthetic verification of Propositions 1 and 2 across Exp A to Exp D](synth_geometry_verification.png)

*How to read it.* **a (`Exp A`, flat $d=4$ in $\mathbb{R}^{20}$):** Neural $\operatorname{tr}(G)$ tracks exact conformal dilation for $\delta \le 3$ (overshoots at $\delta=4$: `1.50` vs `0.96` at $\nu=3$; Phase 1 `E1` adds 3 seeds), while the inset confirms query quadratic $r^\top G(y)^{-1} r$ saturates via conformal cancellation whereas footpoint $r^\top G(m(y))^{-1} r$ keeps growing. **b (`Exp B`, compact 2-torus in $\mathbb{R}^{16}$):** Gaussian collapses $5\times$ radially outward (`0.513 → 0.103`), whereas Student-$t_5$ climbs toward global covariance (`2.01`). **c (`Exp C`):** 16-D uniform tangent clutter resistance (`Stud-t trace(G) 0.989 → 1.000` vs Gaussian `0.436 → 0.000`). **d (`Exp D` boundary condition):** On an *isolated* rare healthy cluster ($p_\text{rare} \le 10\%$, shift $+4$), coarse-scale heavy tails mix modes and flag the rare cluster via $\operatorname{tr}(G)$ (`Anom_vs_Rare = 0.000`), whereas $\|r\|^2$ separates true anomalies cleanly at $p_\text{rare} \ge 1\%$.

**Architecture ablations (`step2b`) & negative Delphes kernel (`pilot_dm01`):**
- **Separate trunks are geometrically necessary:** Freezing Network 1's projection trunk for the cometric head dropped C1 $\operatorname{tr}(G)$ by **`-0.021`** AUC (`0.930 → 0.909`) and `-1.39` `SI@1e-2` (`4.52 → 3.13`), and C2a by `-0.016`, because $m_\sigma$ projects *out* $d_\perp$ while $G_\sigma$ must preserve it.
- **Insensitive to depth & rank:** Depth $L \in \{2, 3, 4\}$ varied C1 `z50` by $\le 0.002$ (`0.931–0.933`); low-rank couplings ($r = 4\dots 16$) improved held-out SM LogDet NLL by `0.042` nats/DoF over diagonal (`r=0`) on both channels.
- **Negative result — Delphes detector smearing kernel (`0.49` AUC):** State-dependent MET smearing induced a kinematic cut-wall bias ($\rho_\text{MET} = -0.368$) and narrow angular resolution (`0.005 rad`) left 90% of directions full-dimensional.

---

### 4. Dark Machines 4-Channel 3-Seed Locked Test, Matched DTE & False-Alarm Anatomy

**Cut-Cleaned Locked Test (`Chi2Z` unified rule; DTE in its best `Raw` norm; 3-seed mean ± sample s.d.; opened 30 Nov, DTE added 1 Dec; DM Secret untouched):**

| Method (3 seeds: 2026–2028) | `C2a` (`3.7k`) | `C1` (`53k`) | `C2b` (`82k`) | `C3` (`301k`) | **4-Ch AUC** | **4-Ch `SI@1e-2`** | **4-Ch `SI@1e-3`** |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matched `MADE_Masked` Flow | `0.675 ± .003` | `0.906 ± .001` | `0.848 ± .000` | `0.899 ± .002` | `0.832` | `1.94` | `1.07` |
| Matched `DTE-C` *(ICLR '24, Raw)* | `0.641 ± .007` | `0.889 ± .023` | `0.798 ± .013` | `0.903 ± .011` | `0.808` | `1.69` | `0.88` |
| Matched `DTE-IG` *(ICLR '24, Raw)* | `0.635 ± .004` | `0.897 ± .012` | `0.785 ± .016` | `0.904 ± .007` | `0.805` | `1.31` | `0.49` |
| Gaussian `trace(G)` ($\nu=\infty$, no $r$) | `0.542 ± .005` | `0.809 ± .009` | `0.678 ± .003` | `0.827 ± .020` | `0.714` | `1.92` | `1.88` |
| Gaussian 2-net `z50(iso+trG)` | `0.697 ± .003` | `0.896 ± .003` | `0.847 ± .002` | `0.902 ± .010` | `0.835` | `2.49` | `1.79` |
| Student-$t_5$ pullback $\|r\|^2$ | `0.685 ± .002` | `0.773 ± .012` | `0.820 ± .002` | `0.845 ± .007` | `0.781` | `1.56` | `1.21` |
| **Student-$t_5$ pure `trace(G)` (no $r$)** | `0.686 ± .007` | **`0.926 ± .001`** | `0.833 ± .013` | **`0.948 ± .000`** | `0.848` | **`2.95`** | **`2.76`** |
| **Student-$t_5$ `z50(nllF+trG)`** *(pre-lock)* | `0.699 ± .004` | `0.919 ± .002` | `0.855 ± .009` | `0.937 ± .001` | `0.853` | `2.72` | `2.01` |
| **Student-$t_5$ `z50(iso+trG)`** *(2 nets)* | **`0.711 ± .004`** | `0.910 ± .001` | **`0.861 ± .005`** | `0.936 ± .001` | **`0.855`** | `2.73` | `2.05` |

- **Paired 95% event-level bootstrap CIs on 3-seed averaged standardized scores (4-Ch Macro $\Delta$AUC):**
  - Pure Student-$t_5$ `trace(G)` vs. Gaussian `trace(G)`: **`+0.137 [+0.133, +0.141]`** (every channel `+0.119` to `+0.158`).
  - 2-net `z50(iso+trG)` vs. `MADE_Masked`: **`+0.020 [+0.018, +0.022]`** (`C2a +0.032`, `C1 +0.001 [-0.001, +0.003]` bounded parity, `C2b +0.012`, `C3 +0.035`; wins **12/12** seed-channel runs, **26/34** signals on AUC, **27/34** on `SI@1e-3`).
  - 2-net `z50(iso+trG)` vs. `DTE-IG (Raw)`: **`+0.042 [+0.038, +0.045]`** (every channel $>0$; wins **29/34** signals on AUC, **27/34** on `SI@1e-3`); vs. `DTE-C (Raw)`: **`+0.040 [+0.037, +0.043]`** (**30/34** signals).
  - 2-net `z50(iso+trG)` vs. Gaussian 2-net: **`+0.019 [+0.018, +0.021]`**.
- **Zero Dev overfitting & Official Uncleaned context:** Dev → Locked shifts are $\le 0.007$ on every channel and model (`z50`: `0.858 → 0.855`; `trace(G)`: `0.849 → 0.848`; `MADE`: `0.831 → 0.832`). On Official Uncleaned Locked Test (`Chi2Z`), `z50(iso+trG)` averages **`0.870`** AUC (`4.90` `SI@1e-3`, `7.30` `SI@1e-4`) vs. `MADE 0.852` (`3.86`, `1.80`) and `DTE-IG 0.825` (`3.52`).
- **Additive nuisance projection (`Q2`, C1 $\ge 4$-jet):** Adding calibration tangents $G_\text{proj} = G + \tau^2 u u^\top$ cuts longitudinal boost ($\Delta\eta = +1.0$) `FAR1` from `33.3%` (`Flow`) to **`2.5%`** ($13\times$ safer) and $+10\%$ JES `FAR5` from `6.6%` to `4.5%` (`NovAUC 0.483 vs 0.558`), at a `-0.082` AUROC trade-off. Unmitigated scalar `DTE` was audited on C2a (`Boost1 FAR1 = 4.3%–4.9%`); Phase 2 `E3` runs a single matched C1 shift comparison across Flow, DTE, $G$, and $G_\text{proj}$.

![Dark Machines 4-channel Locked Test AUROC and tight-tail SI vs matched MADE Flow and DTE](dm_locked_vs_dte.png)

*How to read it.* **A:** 3-seed Cut-Cleaned Locked Test AUROC across all 4 Dark Machines channels and 4-channel macro average (`Stud-t5 z50` leads overall at `0.855`; pure zero-residual `Stud-t5 tr(G)` leads multi-jet C1/C3 at `0.926`/`0.948`). **B:** 4-channel macro median discovery significance `SI@1e-2` and `SI@1e-3`, where pure `tr(G)` (`2.95 / 2.76`) and `z50` (`2.73 / 2.05`) outperform `MADE` (`1.94 / 1.07`), `DTE-C` (`1.69 / 0.88`), and `DTE-IG` (`1.31 / 0.49`).

![Top-0.1% normal false-alarm anatomy on Dark Machines Channel 1 Dev](dm_fp_anatomy_geo.png)

*How to read it.* **A (C1 Dev, 52,976 SM events, 3 seeds):** Top-53 normal false alarms barely overlap (`2/53`, Jaccard `0.019`). The 44 Flow-only false alarms (orange crosses) score `4.5–9 IQR` on Flow while sitting calmly near bulk (`0–2.5 IQR`) on $\operatorname{tr}(G)$. **B:** Flow flags busy 10-particle normal collisions ($2.0\times$ multiplicity, $4.6\times$ rarer particle-type counts; `6.97%` FAR on rarest type-counts vs. `0.54%` for $\operatorname{tr}(G)$), whereas $\operatorname{tr}(G)$ stays at $1.0\times$ typical size/rarity and places its false alarms on the high-energy / high-MET kinematic boundary where new physics lives.

---

### 5. Cross-Domain Transfer: `PLAsTiCC` (v1 → v2) & `UBnormal` Pose (Strictly Dev Splits)

**PLAsTiCC Extragalactic Transients (3 seeds, zero `hostgal_photoz`, locked halves unopened):**

| Cadence & Input | `MADE_Masked` | `DTE-IG` (Raw) | `Gauss tr(G)` | **`Stud-t tr(G)`** *(no $r$)* | **`Stud-t z50 / iso`** | **Best Framework Arm** |
|---|---:|---:|---:|---:|---:|---:|
| **WFD v1** *(joint `active64`, $\nu=5$)* | `0.656 ± .002` | **`0.730 ± .005`** | `0.499 ± .010` | `0.689 ± .003` (`+0.192`) | `0.703 ± .005` | `Stud-t2.5 hybrid` `0.726` *(s2026)* |
| **WFD v2** *(cond. flux `wide96`, $\nu=3$)* | `0.667 ± .001` | `0.684 ± .017` | `0.463` | `0.683 ± .009` (**`+0.227`**) | `0.705` / `0.706` | **`Gauss quad_foot` `0.718 ± .004`** *(s2026 $\nu=5$ `iso` `0.737`)* |
| **DDF v1** *(joint `active64`, $\nu=5$)* | **`0.672 ± .003`** | `0.633` | `0.571` | `0.630` (`+0.061`) | `0.647 ± .010` | `Stud-t3 tr(G)` `0.662` *(s2026)* |
| **DDF v2** *(cond. flux `active64`, $\nu=3$)* | `0.658 ± .011` | `0.583 ± .059` | `0.497` | `0.606 ± .025` (**`+0.112`**) | `0.681` / `0.708` | **`Gauss quad_foot` `0.736 ± .001`** *(s2026 $\nu=10$ `0.737`)* |

- **Key PLAsTiCC insights:** Moving to conditional flux-only `v2` (removing 67%–80% exogenous cadence dilution symmetrically for all models) flipped both cadences so our framework beats matched `MADE` and `DTE-IG` with 95% CIs $> 0$ (WFD `Stud-t3 z50` vs `MADE +0.036 [+0.024, +0.047]`, vs `DTE-IG +0.014 [+0.007, +0.021]`; DDF `Stud-t3 iso` vs `MADE +0.049`, vs `DTE-IG +0.099`). **Honest caveats:** (1) On v2, the strongest single arm is Gaussian-noise **footpoint Mahalanobis** (`0.718` WFD / `0.736` DDF) because smooth luminous transients (`SLSN-I`, `PISN`) have small conditional variance amplified by $G(m(y))^{-1}$ — heavy tails are required for size-only $\operatorname{tr}(G)$ (`+0.227`/`+0.112`), not for that rule; (2) on v1 WFD, `DTE-IG` reached `0.730` (Phase 2/3 will let every baseline use its better representation); (3) without redshift, brightness-defined lookalikes (`SNIax`, `CaRT`, `SNIa-91bg`) stay near chance (`0.46–0.55`) across all models.

![PLAsTiCC v2 conditional flux-only WFD nu-sweep, 3-seed head-to-head, and per-class breakdown](plasticc_cond_wfd_results.png)

*How to read it.* **A:** Conditional flux WFD $\nu$-sweep showing monotonic inflation (`0.98× → 5.05×`), pure $\operatorname{tr}(G)$ climbing from `0.476 → 0.705`, and $\nu=5$ re-emerging as the sweet spot (`z50 0.720`, `iso 0.737` on seed 2026). **B:** 3-seed head-to-head beating matched `MADE` (`0.667`) and `DTE-IG` (`0.684`). **C:** Per-class breakdown (`AGN ~0.996`, `TDE ~0.82–0.85`, `ILOT ~0.74`, `PISN ~0.71`, while `CaRT`/`SNIax` remain near `0.50` without redshift).

**UBnormal Skeleton Human Pose (`ResNet-MLP` in `PCA-64`, 100 Dev clips, 3 seeds; 111 locked clips unopened):**

| Model (`ResNet-MLP`, 3 seeds) | Rule | Unweighted Smooth AUC | Raw AUC | AUPRC | `SI@1e-3` | **ConfW Smooth AUC** | **ConfW `SI@1e-3`** |
|---|---|---:|---:|---:|---:|---:|---:|
| `MADE_RQS` *(Flow)* | `MADE_RQS` | `0.782 ± .001` | `0.755` | `0.801` | `4.30` | `0.821` | `~5.5` |
| `DTE_IG_mean` *(ICLR '24)* | `DTE_IG_mean` | **`0.834 ± .003`** | `0.770` | `0.851` | `5.34` | `0.847` | `5.63` |
| `DTE_C` *(ICLR '24)* | `DTE_C` | `0.829 ± .003` | `0.768` | `0.845` | `5.15` | `0.852` | `6.19` |
| `CFM_nuinf` *(Gauss control)* | `hybrid_foot_qvol` | `0.803 ± .000` | `0.759` | `0.835` | `6.12` | `0.827` | — |
| `CFM_nu5` *(query div-by-$G$)* | `quad_full_query` | `0.727 ± .007` | `0.670` | `0.779` | `5.67` | `0.729` | — |
| `CFM_nu5` *(footpoint rescue)* | `quad_full_foot` | `0.828 ± .008` | `0.754` | `0.854` | `5.98` | `0.838` | `6.56` |
| **`CFM_nu5` (Ours, 3-seed)** | **`hybrid_foot_qvol`** | `0.831 ± .003` | **`0.781`** | **`0.854`** | **`6.21`** | **`0.861`** | **`7.05`** |

- **Key UBnormal insights:** (1) Proves **backbone independence** (plain 4-layer `ResNet-MLP` beats matched `MADE_RQS` by `+0.049` and sits above `[quoted]` full 211-clip `STG-NF 0.718` and `MoCoDAD 0.683`, noting our split is a 100-clip Dev half); (2) dramatically confirms **conformal query cancellation vs. footpoint rescue**: moving $G_\sigma$ from query $y$ to denoised footpoint $m_\sigma(y)$ recovers **`+0.101` AUROC** (`0.727 → 0.828`); (3) unweighted parity with `DTE-IG` (`0.831 vs 0.834`), while leading on Raw AUROC, `ConfW` (`0.861 vs 0.847`), and `SI@1e-3` (`6.21 vs 5.34`; **clip-level bootstrap CIs still to compute**). **Honest caveat:** Pure $\operatorname{tr}(G)$ gains only `+0.016` (1 seed: `0.745 → 0.761`) because Gaussian $G$ already inflates $1.68\times$ here (diagnosed in Phase 2 `E7`).

![UBnormal human pose ResNet-MLP nu-sweep and 3-seed comparison](ubnormal_results.png)

*How to read it.* **A:** Monotonic $\operatorname{tr}(G)$ inflation across $\nu$ (`1.68× → 2.79×`) with `Footpoint Hybrid` peaking at $\nu = 5.0$ (`0.834` seed 2026). **B:** 3-seed head-to-head showing `+0.101` footpoint vs. query rescue (`0.828 vs 0.727`), unweighted parity with `DTE-IG` (`0.831 vs 0.834`), and #1 `ConfW` performance (`0.861`).

---

### 6. Steelman + Prosecutor Reconciliation & Four Open Problems (`plan` §2–§3)

- **Reconciled verdict (1 Dec):** The **mechanism** is a **positive** finding (same direction across every dataset and backbone tested, large on DM and PLAsTiCC, small on UBnormal; pending Phase 0 audit and 3-seed sweeps). **Task utility** is **positive on DM** (Locked Test, beats matched Flow, DTE, and Gaussian control) and **positive on Dev against matched baselines** in PLAsTiCC and UBnormal (beating Flow 3/3 domains, beating DTE on PLAsTiCC v2, matching DTE on UBnormal AUROC while leading tail/ConfW metrics — becoming paper claims once unopened vaults confirm them).
- **Four concrete problems to fix before writing:**
  1. **DM Locked Test already opened (30 Nov):** Independently audit saved locked score files (check zero duplicate-group overlap, symmetric cut, validation-only `Chi2Z`) and disclose both `z50` rules transparently. Keep PLAsTiCC, UBnormal, and DM Secret strictly unopened until Phase 3.
  2. **Rule proliferation:** Freeze **one** mechanism read-out (pure $\operatorname{tr} G$) and **one** primary utility rule (`z50(iso+trG)`, `Chi2Z`, $\nu=5$, two networks) before Phase 3; report all other rules in full tables.
  3. **"Isn't this DTE?" (hidden scale vs. tails):** DTE (ICLR 2024) hides the noise variance so the network infers a scalar noise scale; under Student-$t$, $s = \sigma^2(\nu-2)/u$ is also hidden, and on a flat plane $\operatorname{tr}(G) = k\,\mathbb{E}[s \mid y]$ (`[reading]`). Phase 1 **`E0`** directly tests whether any hidden scale with enough spread (log-uniform / two-point Gaussian vs. Student-$t$ vs. known-$\sigma$ Gaussian) inflates $\operatorname{tr}(G)$ off-manifold — potentially generalizing the paper's principle to *"hide the scale"*. Phase 2 **`E2`** tests DTE with its published noise schedule; **`E3`** tests matrix nuisance projection $G + \tau^2 u u^\top$ head-to-head against scalar DTE on C1.
  4. **Flow baseline strength (`C2a` `0.675` vs. quoted `0.791`):** Test the stated training-size explanation (`6.2k` unique vs. `14.6k` 100%-train) directly via a 25/50/100% learning curve (**`E4`**) and, if labelled, on the DM Secret set.

---

## ⏭️ Next Steps

### Decisions for Today's Supervisor Meeting (2 Dec)
1. **Target venue:** Target **TMLR** (rolling; suits a mechanism paper with honest mixed-utility boundaries) or aim for a **2027 conference** if `E0` (hidden-scale principle) and `E2` (published-schedule DTE fairness) come out cleanly positive?
2. **Primary vault recipe:** Agree to freeze pure $\operatorname{tr}(G)$ (mechanism) and **`z50(iso+trG)`**, `Chi2Z`, $\nu=5$, 2 networks (utility) before opening PLAsTiCC, UBnormal, and DM Secret?
3. **PLAsTiCC vault representation & redshift reference arm:** Use **v2 conditional flux** as primary (giving each baseline its better input across v1/v2), and add a `hostgal_photoz` reference arm only to display the information ceiling for brightness-defined classes (`SNIax`, `CaRT`, `SNIa-91bg`)?
4. **DM Secret dataset & `COMPASS.md` Q-tag:** Check whether `Zenodo 4443151` has public labels (cleanest 100%-train vault to directly resolve the C2a `0.711 vs 0.791` gap), and confirm the `Q1 (loose) + Q2` framing in `COMPASS.md`.

### Planned Work (`plan_heavy_tailed_cometrics_paper_2026-12-01.md`, Phases 0–4)
1. **Phase 0 — Close the books (2–3 days, no new runs):** Independent audit of DM Locked Test from saved score files; write the 5 missing result cards (`synthetic`, `DM Dev + nu-sweep`, `DM Locked + DTE`, `PLAsTiCC v1/v2`, `UBnormal`) and `SG_AD/LOG.md` entries; update `FINDINGS.md` only post-audit. *(2 Dec slides fixed today.)*
2. **Phase 1 — Theory & synthetic (Week 1):** Formalize Propositions 1–2 + DTE hidden-scale relation (`T1`) with math-review pass; 3-seed `Exp A–D` (`E1`); **`E0` hidden-scale ablation** (known-$\sigma$ Gaussian vs. Student-$t$ vs. log-uniform & two-point hidden-scale Gaussian on `Exp A`, DM C2a & C1 Dev); overnight literature review (`DTE`, heavy-tailed diffusion, Tweedie covariance OOD, IGM, DM challenge).
3. **Phase 2 — Fairness & direction on Dev (Weeks 2–3):** `E2` (DTE published vs. our schedule on DM C2a/C1 & PLAsTiCC v1/v2), `E3` (matched C1 calibration shift: Flow, DTE, $G$, $G + \tau^2 u u^\top$), `E4` (C2a/C1 MADE learning curve), `E5` (label-free codimension check from $\frac{\nu-2}{\nu+c-2}$), `E6` (3-seed DM $\nu$-sweeps), `E7` (UBnormal Gaussian inflation diagnosis + clip-level bootstrap CIs).
4. **Phase 3 — Freeze & open vaults (Week 4):** Write `prereg_vaults_<date>.md`, obtain owner sign-off, then run **one shot each** on PLAsTiCC WFD/DDF locked, UBnormal 111 locked clips, and DM Secret (if labelled).
5. **Phase 4 — Write & audit (Weeks 4–7):** Full reports + audits for every paper result, writing-style and math-review passes before supervisor draft. Keep ECG paper, Paper 2 (IGM process geometry), `s37`/`s38`, and other Gate 1 domains strictly parked.
