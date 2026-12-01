# Compass

*One page. Read it first in every session. Update it whenever the direction changes, and at each weekly log. Last
updated 2 Dec 2026 (Week 22 log; first version 23 Nov: a proposal, to be edited by the owner and agreed with the supervisors).*

## The narrative
Data are structured. We learn the simplest structure of the data. Data that lie on this structure are normal. The
simplest structure is not always learnable, so a learned tangent space serves as a surrogate.

## Where we stand (details and sources: [MAP.md](MAP.md) §5)
- **Real data.** Three things have helped, all of them simple structure:
  - a convolutional denoiser's residual with a closed-form tangent removed (slightly above nearest neighbour on the held-out split, which has been looked at twice; F1, corrected 23 Nov);
  - locality;
  - a built-in level-and-amplitude symmetry (fewer false alarms on drifting series; development split, 3 seeds).
- **The learned tangent** has not yet added detection on real data. It is thin because a single training stretch spans
  little of the healthy behaviour.
- **Synthetic data:** the learned set, the tangent, CDC-FM noise and the label-free certificates all work as theory
  says.
- **No dataset has yet been chosen because it suits the method.**

## The three open questions (every experiment names one; see [DIRECTIONS.md](DIRECTIONS.md) §1)
- **Q1. Can it be learned?** When can the structure be learned from the data at hand, and how can we tell without
  labels?
- **Q2. Known or learned?** Does building in known symmetries beat learning them, and does a learned tangent add
  anything on top?
- ~~Q3. Which structure is simplest?~~ **Parked (owner, 23 Nov):** no added complication for now. The description-length
  idea stays in DIRECTIONS §2 for later.

## Current branch
**Heavy-tailed cometrics paper (owner, 1 Dec):** Dark Machines (4 LHC channels) as the main case; PLAsTiCC and
UBnormal as cross-domain transfer. A cometric network trained with Student-$t$ noise sees distance from the normal set;
under Gaussian noise it cannot. Serves Q1 (loosely: when learned local geometry carries a usable signal; label-free
codimension check) and Q2 (nuisance projection of known healthy transformations). Plan:
`SG_AD/docs/planning/plan_heavy_tailed_cometrics_paper_2026-12-01.md`. Next: Phase 0 (2 Dec slides fixed & expanded with DM locked/DTE and transfer results; remaining: independent audit of DM locked test from saved scores, 5 result cards + LOG entries). The DM locked test was opened 30 Nov; PLAsTiCC,
UBnormal locked halves and the DM Secret set are still unopened.
*Parked 1 Dec:* the positive geometry paper (ECG), `plan_positive_geometry_paper_2026-11-23.md`.
Nothing running.

## To look at (unseen or unfinished results; checked 23 Nov, afternoon)
- **s37** (spacetime metric vs learned metric): run finished 23 Nov 10:18; a short-form draft report was built at 10:25,
  not read. `SG_AD/out/s37/` (logs `logs/run.log`, which crashed with a NameError, and `logs/run2.log`, which finished);
  report `SG_AD/docs/reports/s37/`; card `SG_AD/results/s37/card.md`.
- **s38** (geodesic network): finished; draft report not read. `SG_AD/docs/reports/s38/`; card `SG_AD/results/s38/card.md`.
- **SOTA_test x06** (why the orthogonal residual loses on PTB-XL): finished 20 Nov; a draft report was built by hand that day
  (`SOTA_test/docs/reports/x06/`), not read; card `SG_AD/results/x06/card.md` (23 Nov).
- **s33c** (per-window dimension at Tuning size): result card written 23 Nov, not read: `SG_AD/results/s33c/card.md`.
  `report_data/`); figures and tables built in `SG_AD/docs/reports/s33c/`, but no report text. `SG_AD/out/s33c/`.
- **Draft reports not read by the owner** (`SG_AD/docs/reports/INDEX.md`): s21 and s21c–f, s29 part A, s30 tests 1–2
  (with s34), s31 steps 1–2, s31 step 3, s32 and s32b, s32f, s32g, s35, s37, s38. Audited, not read: s22, s32e, s33a–b.

## Next steps (proposed, in order; the owner decides)
1. **Agree Q1–Q3 and the paper list** with the supervisors ([DIRECTIONS.md](DIRECTIONS.md) §4).
2. **Screen datasets** with existing code: ECG beats first, then DCASE (in hand), image features, a multi-unit set.
   Choose by learnability, not by score (DIRECTIONS §3). *Serves Q1.*
3. **Outline Paper B** from existing results, and list the missing seeds. No new runs. *Serves Q1.*
4. ~~**s36:** known symmetries built in, plus a learned tangent for the rest. *Paper A.*~~ **Superseded 23 Nov** by the
   positive geometry paper (Current branch); built-in symmetry is now a baseline arm there (RevIN, beat resampling).

## Parked (not pursued until one of Q1–Q3 needs it)
- **Paper 2 idea (owner, 23 Nov): observation-equivariant process geometry.** Score healthy transitions
  $(x_t, x_{t+\tau})$ with a LogDet-trained process cometric (Lecha et al., arXiv:2610.16995). Untouched until Paper 1
  (positive geometry paper) is submitted. Brief: `SG_AD/docs/planning/brief_paper2_igm_process_geometry_PARKED_2026-11-23.md`.
- Spacetime metric and geodesic network (s37, s38 after s37 finishes).
- Exp/Log maps.
- Stretch-denoiser variants.
- Posterior read-outs.
- New 12-view members.
- s20b.
- New Volcano and Earthquake experiments.
- Tsunami_AD.
- The 12 Nov "healthy novelty" headline as it stands.
- *Frozen 23 Nov until the plan's week-4 decision:* Q3/MDL, Paper C, twelve-view additions, new TSB-AD architectures,
  s23 (dropped from the paper), s36 as originally specified, mean-spectrum DCASE (d03–d08, x01).

## Decision log
*How to read it.* One row per change of direction. Add a row before starting anything that fits none of Q1–Q3, and say
what is parked because of it. Dates before 23 Nov are reconstructed from the logs (MAP §2).

| date | from → to | who | stated reason |
|---|---|---|---|
| ~15 Jul (week 4) | MVTec image features → TSB-AD univariate series | owner | "a harder baseline" |
| 16 Sep (week 12) | elaborate $(L, d)$ pipeline → closed-form Hankel_AD | owner | something simple enough to verify |
| 22 Sep | + local CDC scorer (Hankel_CDC_AD) | owner | non-stationary series |
| 29 Sep | graph-based CDC → learned estimators (DG_AD) | owner | scaling cost; no gain over NN |
| 30 Sep | write Hankel_AD up as a paper | supervisors | draft later judged modest novelty, not submitted |
| 19 Oct | + nearest-point maps (NP_AD) | owner | an exact nearest point on the healthy set |
| 22 Oct | the 12 views become the yardstick | owner and Claude | leaderboard update of 20 Oct |
| 27 Oct | DG_AD → Wavelet_AD | owner | multi-scale; the owner's wavelet package |
| 28 Oct | "stick with geometry until it works" | supervisor | — |
| 30 Oct | leave the baseline track → SG_AD | owner | build principled geometric DL; find what it is good at |
| 3 Nov | aim: "which score detects what" | owner | average VUS-PR only a reference |
| 4–6 Nov | + Volcano_AD, Earthquake_AD, Tsunami_AD | owner, after the supervisor meeting | applications |
| 11 Nov | drop statistical read-outs; geometric read-outs only | owner | "far too complicated" |
| 12 Nov | cross-domain paper; DCASE first (Sound_AD) | owner | TSB-AD results alone weak |
| 18 Nov | "rare is not abnormal"; + SOTA_test | owner | judge where geometry tells new-healthy from faulty |
| 20 Nov | + spacetime metric, geodesic network | owner | learn the metric from the denoiser's spacetime geometry |
| 23 Nov | research map; proposal to streamline | owner | lost direction; too many branches |
| 23 Nov | Q3 (description length) and Paper C parked | owner | no added complication for now |
| 23 Nov | Paper A (s31 step 3 + s36) → positive geometry paper: curved denoiser geometry under healthy shift, ECG beats first | owner | audit 23 Nov: s31 step 3 ≈ RevIN; F8 (curved set excuses a new period) is the strongest positive mechanism |
| 23 Nov | Paper 2 idea (process geometry, IGM/LogDet) noted and parked until Paper 1 is submitted | owner | capture the idea without drifting from Paper 1 |
| ~25–26 Nov (reconstructed) | positive geometry paper (ECG) → zero-training screen of 11 domains (Gate 1) → Dark Machines | owner | ECG, bearings, robotics, turbines, 3D scans showed no headroom over simple baselines; DM left +0.10 to +0.25 AUC |
| 1 Dec | → heavy-tailed cometrics paper: DM main, PLAsTiCC and UBnormal cross-domain; ECG paper parked | owner | Student-$t$ cometric mechanism holds on 4 DM channels and transfers to two other domains |
