# Research map: geometric anomaly detection, 24 June – 23 November 2026

*Written 23 Nov 2026 for the owner, and usable to brief the supervisors. It looks back. Where to go next is in
[DIRECTIONS.md](DIRECTIONS.md) (missed ideas, datasets, papers) and [COMPASS.md](COMPASS.md) (the one-page plan); the
proposed new way of working is in [PROPOSAL_new_organisation.md](PROPOSAL_new_organisation.md).*

**What this is built from (read it before trusting a detail).** Summary documents only, not every log entry:
- the STATUS files of SG_AD, Wavelet_AD, Volcano_AD, Earthquake_AD, Sound_AD and SOTA_test;
- each weekly log's focus section, and the Week 18 and Week 20 highlights;
- Hankel_AD's report of 1 Oct and Hankel_CDC_AD's results summary;
- DG_AD's audit of 27 Oct ("the build-and-abandon pattern") and SG_AD's audit of 12 Nov ("audit of the paper's claims").

Where this map and a log entry disagree, the log entry wins. Each number is quoted from the document named beside it;
nothing here was re-run.

**Status labels.** *Real, held-out*: TSB-AD's Eva split or another untouched test set. *Real, development*: TSB-AD's
Tuning split or a dataset's development part. *Synthetic*: generated data with a known answer. *Reading*: an
explanation that has not been tested (mine unless attributed).

**Terms used throughout.**
- *Window (delay vector):* $W$ consecutive samples of a series. The *healthy set* is the set of windows a healthy
  system produces.
- *Denoiser $D$:* a network trained to remove added noise from healthy windows. $D(x)$ is the *clean estimate*;
  the *residual* $r = x - D(x)$ is the anomaly evidence.
- *Tangent:* the directions in which healthy windows vary at a point. The *metric network* (RMM, Riemannian metric
  matching) learns them; $P$ projects onto them. *Tangent share* $= \lVert Pr\rVert^2/\lVert r\rVert^2$.
- *CDC (carré du champ):* the operator that defines the tangent from how a diffusion spreads. *CDC-FM:* flow matching
  with noise stretched along the tangent.
- *Nearest neighbour (NN):* distance to the closest training window. *12 views:* an average of NN scores over 12 fixed
  representations of the window (no geometry); the project's strongest number, kept as a reference.
- *TSB-AD-U:* a benchmark of univariate series. *Tuning* = 48 development series; *Eva* = 350 held-out series.
  *VUS-PR:* its main metric (0 to 1, higher is better).

---

## 1. The whole path in one picture

![Lineage of the project, phase by phase](fig/lineage.png)

*How to read it.* Time runs downward, one box per phase. Each node is one experiment or group, or one decision. An arrow
means "led to". Green: positive on real data. Yellow: positive on synthetic data, or weak evidence. Red: negative.
Grey: mixed, or a reference. Blue: a decision. The dotted line marks what was left behind when the work moved from
image features (many samples) to single univariate series (few samples).

**The path in five sentences.**
1. The idea started on image features (MVTec AD), where the carré du champ tangent gave a small gain on a benchmark
   already at its ceiling.
2. In mid-July the work moved to TSB-AD univariate series "for a harder benchmark", and stayed there for about 17
   of the 21 weeks.
3. On those series every learned or estimated tangent added little or nothing over simpler scores. The real-data gains
   came from locality (Hankel_CDC_AD), a convolutional denoiser (DG_AD) and, in November, a built-in symmetry (s31).
4. By November the reason was found: each series offers one short healthy stretch, and the tangent cannot be learned
   from so little of the healthy behaviour (s18, s32e, s32g).
5. The response was to look for other domains (12 Nov onwards). So far the tangent has not helped on real data there
   either, but no domain has yet been chosen because it suits the method.

---

## 2. The path, phase by phase

Each phase gives: why it started; what was found; what it led to; what was later corrected.

### Phase 0. Carré du champ on image features (24 Jun – 14 Jul; weekly logs, weeks 1–3)
- **Why.** Nearest neighbour breaks down in high dimension. A tangent from the carré du champ might generalise across
  sparsely sampled healthy structure (Week 1 focus).
- **Found.** CDC drift on PatchCore features of MVTec AD raised mean image AUROC from 0.9916 to 0.9952 over 15
  categories; 7 categories were at or near 1.0 for both (`Weekly_Logs/Week_03/Week_03_July8.md`, results table).
  *Real, single run.*
- **Caveats.** These are my readings and were not checked:
  - the benchmark is at its ceiling;
  - the hyperparameters came from a per-category Optuna search, and MVTec AD has no validation split, so the search
    probably optimised the test AUROC (Week 2 log).
- **Led to.** "Find a harder baseline" (Week 4), which became TSB-AD.
- **Why it matters now.** This is the only phase in which the method ran on data with dense coverage: pretrained
  features and many patches per image. Section 5 shows that coverage is what the learned tangent needs.

### Phase 1. CDC on delay vectors, TSB-AD (15 Jul – 15 Sep; weeks 4–11)
- **Why.** A harder benchmark. Each series' windows are treated as points near a phase-space manifold.
- **Found.**
  - Across 870 series, CDC scored 0.488 VUS-PR against 0.51 for a robust PCA baseline (Week 4).
  - Choosing the window length $L$ and dimension $d$ became the main task from week 8 to week 11 ("Find L!!").
  - Week 11 reported a "SOTA breakthrough" of 0.6157 over 857 series.
- **Corrected.** Week 12 found that the VUS-PR sliding window had been held constant, whereas TSB-AD derives it per
  series; the Week 11 figure was not on the official protocol or split. The owner then deliberately simplified the
  $(L, d)$ pipeline (Week 12 focus).
- **Led to.** Hankel_AD.

### Phase 2. Hankel_AD and Hankel_CDC_AD (16 Sep – 6 Oct; weeks 12–14)
- **Why.** First, a simple closed-form detector that could be verified end to end: one global subspace of delay vectors
  per series. Second, a local tangent version (CDC at the nearest healthy window) for non-stationary series.
- **Found.**
  - Global subspace: Eva 0.573 VUS-PR after an audit fixed five bugs. The derivation of the $(L, d)$ rule did not
    hold under its own setup. The 0.613 ensemble used test-period calibration and its gain was almost all on one
    dataset family (`Hankel_AD/docs/report_2026-10-01.md` §1). *Real, held-out.*
  - CDC tangent against plain NN: no difference (Tuning +0.019, p = 0.31; 27 OPPORTUNITY series −0.006, p = 0.37).
    Both were about 10 times the global subspace on OPPORTUNITY (multi-regime human activity). **The gain came from
    locality, not from the tangent** (`Hankel_CDC_AD/docs/cdc_vs_distance_results_summary.md`). *Real.*
  - Most "sequence" anomalies become ordinary shape anomalies once the window spans them (taxonomy v2).
  - Whakaari tremor, 5–6 Oct: a plain tremor-level alarm did better than Hankel_AD (Week 14).
- **Supervisors, 30 Sep.** Write Hankel_AD up as a paper. The internal draft judged its novelty modest; it was not
  submitted (Week 14).
- **Led to.** DG_AD. The CDC package scaled badly and never beat NN, so the geometry was to be learned by networks.

### Phase 3. DG_AD (learned geometry) and NP_AD (29 Sep – 27 Oct; weeks 14–17)
- **Why.** Amortise the carré du champ with networks (a denoiser plus a metric network), with no graph to build per
  dataset.
- **Found.**
  - The frozen learned score scored Eva 0.594, **+0.026 [+0.007, +0.045] over single-view NN** (5 seeds). This is
    the project's only held-out comparison.
  - The gain belongs to the denoiser. The learned tangent added +0.008 [−0.006, +0.023], unresolved. A closed-form,
    network-free tangent removal added +0.024 [+0.014, +0.035] on Eva (`SG_AD/docs/audit_paper_claims_2026-11-12.md`,
    claims 2 and 8). *Real, held-out.*
  - 16 Oct: most of the projector's error lies in its target, the clean estimate, not in the network.
  - After TSB-AD's leaderboard update of 20 Oct, the 12 views reached 0.639 on Tuning and 0.675 on Eva, using no
    geometry at all.
  - Haar ladder, per-series U-Net (−0.149 against the 12 views), `fiberad` energy detector (−0.180), NP_AD
    nearest-point maps (0.489 against DG_AD's 0.532).
- **Audit, 27 Oct** (`DG_AD/docs/audit_method_pattern_2026-10-27.md`, at the owner's request). It named the
  **build-and-abandon pattern**:
  - geometric corrections were worth 0 to 0.02; representation, scale and normalisation were worth about 0.1;
  - designs that synthetic data selected, real data rejected;
  - the data were checked only after each method was built;
  - a disappointing design was replaced rather than ablated.
- **Eva looks used:** 2 (7 Oct, 22 Oct).
- **Led to.** Wavelet_AD.

### Phase 4. Wavelet_AD (27 – 30 Oct)
- **Why.** Multi-scale detection with the owner's wavelet package; why does it fall short of the 12 views?
- **Found** (`Wavelet_AD/STATUS.md`).
  - Wavelet energy scored 0.542 against 0.639 for the 12 views. It was the best score on 1–3-sample anomalies.
  - The best window length follows the anomaly's length, not the period.
  - The best fixed combination was 12 views plus a window-statistics member, 0.681.
  - A phase score detected synthetic timing anomalies well, but added only about +0.01 on Tuning as an extra
    member.
- **Supervisors, 28 Oct.** "Does time-series data lie on a manifold?" About 4 dimensions at large neighbourhoods; noise
  dominates at small ones. Supervisor direction: "stick with geometry until it works", "make the learned CDC work".
- **Owner, 30 Oct.** Leave the statistical-baseline track; find what learned geometry is good at, then the problem
  that suits it.
- **Led to.** SG_AD.

### Phase 5. SG_AD tools (30 Oct – 8 Nov)
- **Found** (`SG_AD/STATUS.md`).
  - *Synthetic:* a convolutional denoiser learns the projection, the tangents and the dimension, and leaves unseen
    healthy windows healthy (s01). It needs a CNN, not an MLP (s09, s13). With a CNN backbone, RMM learns the tangent
    (s12 Part A).
  - *Tuning:* the whole-window residual scored 0.484 (s02b). The tangent plane adds nothing, and the median learned
    dimension is 1 (s12 Part B). About half the anomalies are barely seen by any score (s14).
  - The learned dimension follows how much of the healthy set the data cover, not the number of windows (s18,
    s18b; tori, one seed).
- **Supervisors, 4 Nov:** five questions (Week 19): "4d seems small"; island hopping; a label-free measure of the
  manifold's accuracy; make the MLP act as a CNN; which lens for volcano and earthquake data.
- **Led to.** s18–s23, and three application projects (Volcano 4 Nov, Earthquake 4 Nov, Tsunami 6 Nov; Tsunami never
  started).

### Phase 6. Projectors, read-outs and applications (4 – 12 Nov)
- **Designs.** Four design notes in two days (10–11 Nov): a projector network (four architectures), a multi-scale
  network (three architectures), the nuisance bundle, and tangent novelty. Most were not built.
- **Found.**
  - Noise along the learned tangent turns a denoiser into a projection on tori; the same noise in random directions
    does not (s21–s21f). *Synthetic, 3 seeds.*
  - A fibre-trained projector and label-free certificates of its accuracy work on known answers (s22). *Synthetic.*
  - Stretch denoiser and posterior read-outs (s25–s28): about the same detection as the old residual. The owner
    dropped the statistical read-outs on 11 Nov ("far too complicated").
  - A learned set does not penalise new-but-healthy windows, while NN does (s30 test 1). The plain residual does this;
    the tangent adds nothing. *Synthetic, one seed.*
  - Volcano v03 and GNSS e02: data pipelines verified; few events; mixed.
- **Owner, 12 Nov.** A cross-domain paper, "learned tangent geometry under healthy novelty". The same-day audit found
  that every tangent claim rested on synthetic data.

### Phase 7. "Rare is not abnormal": Sound_AD and SOTA_test (12 – 23 Nov)
- **Found.**
  - **Built-in level and amplitude symmetry cuts false alarms on drifting series.** Mean false-alarm share on 13
    drifting series: 0.57 for a control trained alike, 0.32 for the equivariant network. The difference is −0.26
    [−0.42, −0.10], with no resolved loss of anomalies, over 3 seeds (s31 step 3). *Real, development; draft.*
  - The learned tangent holds a small time shift on 11 of 48 series (s32). At matched size it has no advantage over
    local PCA (s32b, s32f). Cutting training to a short stretch empties it; the stretch's position does not matter
    (s32e audited, s32g). *Real, development.*
  - Against NN on normalised windows, the learned set's advantage remains for a new period but not for a new
    amplitude (s34). *Synthetic.*
  - CDC-FM with the metric network's noise on 19 real series: no detection change (s35).
  - DCASE machine sound:
    - log-mel clip features are high-dimensional (25–60) and nearly Gaussian (d01);
    - the tangent share does not separate healthy new-condition clips from faulty ones on real data (d03 stage 1,
      audited);
    - adding about 30 new-condition clips helps the learned denoiser more than NN, +0.072 [+0.040, +0.110]
      (d03, d07; 3 seeds; cause untested);
    - on a synthetic machine, the learned tangent beats the true direction and local PCA (d04).
  - Against published state of the art, official protocols (SOTA_test): DCASE about 60.7 against 78.09; PTB-XL ECG
    AUC 0.768 against 0.860. On both, the orthogonal residual is below the plain residual.
- **20 Nov.** A new branch: a spacetime metric and a geodesic network (s37 running on a GPU since 23 Nov; s38 draft).

---

## 3. Assumptions that steered the work

*How to read it.* One row per assumption that changed where the time went. "Tested" says whether, and when, it was
checked. The last column is the outcome. Rows marked *reading* are my judgement, not a logged finding.

| # | assumption | entered | tested? | outcome |
|---|---|---|---|---|
| A1 | TSB-AD-U is a good place to show learned geometry | Week 4 (15 Jul), "a harder baseline" | late: s18 (4 Nov), s32e and s32g (16–17 Nov) | **False for the learned tangent.** One short healthy stretch per series covers too little of the healthy behaviour. About 17 of 21 weeks were spent there. |
| A2 | Success means a higher average VUS-PR | Week 4 to 30 Oct | dropped 30 Oct and 3 Nov | Averages hid where methods work (27 Oct audit, P6). VUS-PR rewards scores that are flat inside anomalies (Wavelet r01). It led to the leaderboard chase and the 12-view track. |
| A3 | The geometric correction (tangent, fibre, curvature) is where the gain is | Phase 0 onwards | yes, repeatedly | Corrections were worth 0–0.02; representation and scale about 0.1 (27 Oct audit, P1). Still true in November. |
| A4 | A known-answer pass on synthetic data predicts a gain on real data | throughout | yes | Repeatedly false: 27 Oct audit P3; s21 to s35; s28 phase 1 to phase 2; s30 to d03 stage 1. |
| A5 | Healthy windows lie on a clean, low-dimensional set at the working scale | Phases 0–3 | after building (28 Oct; d01) | Partly. About 4 dimensions at coarse scale on Tuning, noise-dominated at fine scale. DCASE log-mel: 25–60 dimensions, nearly Gaussian. |
| A6 | The tangent has to be learned | DG_AD, SG_AD | partly (s31 step 3, s34) | The clearest real-data gain came from a **known** symmetry built into the network, not a learned tangent. |
| A7 | More or shared data fixes the data limit | s07 | yes | Sharing across unrelated series did not help. Pooling related units looked better (GNSS e02) but is confounded. |
| A8 | A graph-estimated CDC tangent differs from plain NN | Phases 1–2 | yes | No difference (Hankel_CDC_AD). |
| A9 | Week 11's benchmark figure was state of the art | Week 11 | Week 12 | Protocol bug; withdrawn. |
| A10 | A learned dimension near 1 means the network failed | s12 Part B | not tested | *Reading:* with about 1,900 windows, a one-dimensional model may be the right choice; a model-selection argument predicts it (DIRECTIONS §2). |
| A11 | The MVTec gain was real | Week 3 | never re-checked | *Reading:* probably tuned on test labels; at ceiling. |

---

## 4. Too complicated, or too simple?

*My assessment.*

**Too complicated:**
- **Choosing $(L, d)$** (weeks 8–11). The owner simplified it in week 12.
- **Statistical read-outs on top of the residual:** fitted nulls, posterior priors, calibrated maxima (o01, s25,
  s27b). All dropped.
- **Architectures designed before the basic component worked on real data.** Seven architectures across two design
  notes on 10–11 Nov. The spacetime metric and geodesic network (20 Nov) opened while the tangent still had no
  real-data gain.
- **The process.**
  - Eleven repositories in five months, with 262 KB of rules (14–30 KB each, mostly duplicated).
  - A 1 MB progress log in SG_AD alone, after 24 days.
  - Three report forms plus audits, highlights, a presentation site, paper plans, and audits of paper plans.

**Too simple, or too late:**
- **Baselines.** DG_AD used single-view NN. s30 used NN on raw windows; s34 fixed that a week later.
  - No mixture of factor analysers, and no local PCA with a principled choice of dimension, has been run.
  - Yet that is the classical "simplest local structure" model, and the obvious baseline for the narrative (12 Nov
    audit, §3.3).
- **Checks on the data.** Done after each method was built (27 Oct audit, P2).
- **Seeds.** One seed for most results until mid-November.
- **The dataset.** Never screened against what the method needs (DIRECTIONS §3).

The pattern in one line: effort went into the scoring machinery, while choosing the data and the baselines got
little.

---

## 5. What holds today

*How to read it.* One row per claim that is worth carrying forward, positive or negative. The grade is the strongest
evidence behind it. Draft results have not been independently checked. This table is the seed for a claims ledger
(`FINDINGS.md`; see the proposal).

| # | claim | grade | source |
|---|---|---|---|
| F1 | A convolutional denoiser's residual is slightly above single-view NN on TSB-AD-U: +0.026 [+0.007, +0.045] | real, held-out, 5 seeds | DG_AD; 12 Nov audit, claim 8 |
| F2 | A closed-form tangent removal adds +0.024 [+0.014, +0.035] over its residual; the learned tangent's +0.008 is unresolved | real, held-out | 12 Nov audit, claim 2 |
| F3 | Locality beats one global subspace on multi-regime data (about 10×); a CDC tangent adds nothing over NN | real, one family | Hankel_CDC_AD summary |
| F4 | A built-in level and amplitude symmetry cuts false alarms on drifting series, with no resolved loss of anomalies | real, development, 3 seeds; draft | s31 step 3 |
| F5 | On real series the learned tangent is thin, adds no detection, and has no edge over local PCA at matched size | real, development | s12B, s17, s32b, s32f, s35, x02 |
| F6 | The tangent is thin because the training data span little of the healthy behaviour, not because of where they sit | real, development; s32e audited | s32e, s32g, s28 phase 2 |
| F7 | At benchmark sizes the learned dimension measures coverage, not the true dimension | synthetic, one seed | s18, s18b |
| F8 | A learned set does not penalise a new healthy period, while NN does even after normalising; for a new amplitude, normalised NN does as well | synthetic, one seed | s30, s34 |
| F9 | Noise along the learned tangent makes a denoiser a projection; random directions do not | synthetic, 3 seeds; no real-data effect | s21–s21f, s35 |
| F10 | The healthy residual and idempotence rank projectors by their true error, without labels | synthetic | s22 |
| F11 | A CNN, not an MLP, gives accurate learned geometry | synthetic, plus Tuning (MLP −0.088) | s09, s11, s13, s23 |
| F12 | On DCASE the tangent share does not separate healthy new-condition clips from faults; a few new-condition clips help the learned denoiser more than NN | real; d03 audited, d07 draft | Sound_AD |
| F13 | Far below published state of the art on DCASE (61 vs 78) and PTB-XL (0.77 vs 0.86); the orthogonal residual is below the plain residual | real, official protocols; draft | SOTA_test x01–x03 |
| F14 | The 12 views (no geometry) reach 0.639 Tuning and 0.675 Eva | real, held-out | DG_AD, Wavelet_AD |

**What these say together** (my reading):
1. The binding problem has been the data, not the method. Learned geometry needs coverage, and the chosen benchmark
   gives one short stretch per series.
2. Every real-data gain so far came from a simple structure: locality, a convolutional prior, a known symmetry.
   - Each is a "simplest structure" in the narrative's sense.
   - The learned tangent, the narrative's surrogate, has not yet helped on real data.
3. That fits the narrative's caveat, and suggests an order:
   - build in known structure first;
   - learn structure where the data cover it;
   - use a tangent only where the data support one;
   - use a principled rule (description length; DIRECTIONS §2) to decide between them.

---

## 6. What is unfinished (23 Nov)

From `SG_AD/docs/reports/INDEX.md` and the STATUS files:
- **Running:** s37 (spacetime metric against RMM, GPU, launched 23 Nov), s33c (dimension by region at Tuning size), and
  SOTA_test x06 (why the orthogonal residual loses on PTB-XL, launched 20 Nov).
- **Draft reports, not audited:** s21, s29a, s30, s31, s31 step 3, s32, s32f, s32g, s35, s38. Sound_AD d04, d05 and
  d07 are also drafts. Most SG_AD experiments before s20 have no report at all.
- **Planned, not run:** s22 phase B, s36 (known symmetries plus a learned tangent for the rest), a capped survey of
  domains, ESA-ADB stage 0, d06, d08, and the third Eva look.
- **Never started:** Tsunami_AD.
