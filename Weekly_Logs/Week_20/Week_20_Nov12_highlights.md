# Weekly Log: [5 Nov – 18 Nov]: highlights (positive progress)

*For this week's supervisor meeting. Written 17 Nov 2026; updated 18 Nov with the follow-up runs of 17–18 Nov and the
repositioning of the paper, as shown on the presentation site (`SG_AD/site_present/`, "Shape of Healthy"). The new
material is in **section 6**; the headlines (section 1) and next steps were updated to match, with the 17 Nov wording
kept where it changed.*
- *It covers two weeks: the Week 19 log (5–11 Nov) was planned but its results were never filled in.*
- *What is in it: the positive results, and the negative results that point the work in a clear direction. The main
  negative results are listed in one line each at the end (section 5), so the selection can be seen.*
- *Every result says what kind of evidence it rests on (synthetic or real data, seeds, number of series), and its
  **status**:*
  - ***audited***: a full report exists, and an independent checking pass tried to break its verdicts;
  - ***draft***: a full report exists, not yet checked;
  - ***logged only***: the result is in the project log (`docs/PROGRESS.md`); there is no report yet.
- *Sources: `SG_AD/docs/PROGRESS.md`, `Sound_AD/docs/PROGRESS.md`, `Volcano_AD/docs/PROGRESS.md`,
  `Earthquake_AD/docs/PROGRESS.md`, the reports under `*/docs/reports/`, and the audit of the paper's claims
  (`SG_AD/docs/audit_paper_claims_2026-11-12.md`). Each number below is quoted from the source named beside it.*

---

## 🎯 Focus of the fortnight

1. Answer the questions from the 4 Nov meeting (the five items of Week 19).
2. Find where **learned geometry** does something that a memory of training samples cannot.
3. Move to **several domains** for the paper (owner's decision, 12 Nov): machine sound (DCASE) first, beside volcano and
   earthquake monitoring.
4. Make results harder to over-read (new experiment-report method, 16 Nov).

---

## How to read this

**The objects.**
- **Window:** $W$ consecutive samples of a series (a delay vector). The **healthy set** is the surface that clean
  healthy windows lie on.
- **Denoiser $D$:** a network trained on healthy windows with noise added. $D(x)$, the **clean estimate**, is roughly
  the nearest healthy window. The **residual** $r = x - D(x)$ is the anomaly evidence.
- **Metric network (RMM, Riemannian metric matching):** a second network that learns, at each window, the directions in
  which healthy windows can vary. These directions are the **learned tangent**; $P$ is the projector onto them.
- **Tangent share:** $\lVert Pr\rVert^2 / \lVert r\rVert^2$, the part of a deviation that lies in the learned tangent
  (between 0 and 1). The theory says healthy novelty should have a high tangent share and an anomaly a low one.
- **CDC-FM (carré du champ flow matching;** Bamberger et al., arXiv:2510.05930, the paper that started this
  project's idea): a network trained with noise stretched in the healthy set's tangent directions, so it learns to
  return points to the set. In our version the directions come from **our own metric network**.

**The data.**
- **Synthetic testbeds,** where the true healthy set is known: tori (sums of $d$ tones), a five-parameter waveform
  family with "holes" left out of training, and a simulated rotating machine.
- **TSB-AD Tuning:** the 48 development series of the time-series benchmark, 144 labelled anomalies. The 350 held-out
  series (Eva) were not used.
- **DCASE 2022 Task 2:** machine sounds; each section has familiar operating conditions and a **new condition**
  (another speed, load or noise) with healthy and faulty clips.
- **GeoNet volcanic tremor** (Ruapehu, Tongariro, Taupō, with Whakaari only inside a multi-volcano model) and **GeoNet
  GNSS** with the published catalogue of 92 Hikurangi slow-slip events.

**Measures.**
- **Novelty penalty:** the AUC of new-but-healthy against familiar healthy data. 0.5 means the new healthy data are
  fully excused; higher means they look anomalous.
- **Seen:** an anomaly's peak score is above the 99th percentile of healthy stretches of the same length.
- **False-alarm share:** the share of healthy test samples above a limit set on held-out healthy data. Lower is better.
- **Verdicts:** positive (helps the task), negative (does not help), or needs further research.

---

## 1. Headlines

| # | finding | verdict | evidence | status |
|---|---|---|---|---|
| 1 | Training noise placed in **our metric network's** tangent directions makes the network a projection onto the healthy set; the same amount of noise in random directions does not (s21c–s21f) | positive | synthetic tori; 4 replicates (3 seeds, 2 stretches); 3 of 4 settings | logged only |
| 2 | A **learned** healthy set excuses new-but-healthy windows as the true set does; nearest neighbour penalises them, and more so as data grow (s30 test 1). *18 Nov:* nearest neighbour on level- and amplitude-normalised windows matches it for a new amplitude, not for a new period (s34, §6.2) | positive, for the period hole only | synthetic testbed; one seed; plain residual, not the tangent | draft (s30 report) |
| 3 | The **tangent share** separates healthy novelty from anomalies, on two different synthetic systems (s30 test 1; d03 stage 0). *18 Nov:* the learned tangent does this better than the true one-direction tangent and local PCA (d04, §6.3) | positive, with limits | synthetic only, 3 seeds (d04); not seen on DCASE | d03 stage 0 audited; d04 draft |
| 4 | Building **level and amplitude symmetry** into the network cuts false alarms on drifting Tuning series (s31). *17 Nov:* the cause is the symmetry: a control with the same training settings and no equivariance keeps the false alarms (s31 step 3, §6.1) | positive (cause isolated) | real; 13 drifting series; 3 seeds per arm; development split | draft |
| 5 | **Why the learned tangent is empty on real series:** cutting training data to a short stretch removes it; spreading training windows removes memorisation (s32e; s28 phase 2). *17 Nov:* not the position of the stretch: start, middle and end fail alike (s32g, §6.4) | positive (a cause found, partly) | real; 10 and 9 series | s32e audited; s32g draft |
| 6 | On real machine sound, adding about **30 clips of the new condition** helps the learned networks more than nearest neighbour (d03 stage 1). *18 Nov:* stable over 3 seeds (d07, §6.6) | positive, with limits | real DCASE; 21 sections; 3 seeds (d07) | d03 audited; d07 draft |

---

## 2. Positive results

### 2.1 Noise in the learned tangent turns the network into a projection (s21c–s21f, 12 Nov)

**Question.** Can our metric network help train a better denoiser, the "two networks improve each other" idea (owner,
9 Nov)? The test case is the hard one: training data from **one stretch** of a signal, which covers little of the
healthy set, and test windows from everywhere on it.

**What was done.** Synthetic tori ($d$ = 4 or 8 tones, windows of 64 samples), one stretch of 2,048 or 16,384 windows.
Arms, named in words:
- the **ordinary denoiser** (today's network);
- **CDC-FM with noise in our metric network's tangent** (the method);
- two **controls**, each with one ingredient removed: the same network with round (isotropic) noise, and CDC-FM with
  the same noise sizes in random directions;
- **references:** CDC-FM with the paper's neighbour estimate (given the true $d$), with the true tangent (oracle), and
  an ordinary denoiser trained on windows drawn from the whole torus (full coverage: a ceiling, not a method).

Measured: the error of the clean estimate against the true clean window, on 2,000 unseen healthy windows.

![CDC-FM against its controls and references](s21_cdcfm_clean_error.png)

*How to read it.* One panel per setting; one row per arm; one dot per replicate; black tick = mean. Left is better.
"Returns its input" is the error of doing nothing. "Ideal projector" is the best possible. Figure made by
`make_s21_figure.py` (this folder) from `SG_AD/out/s21/clean_target.json`.

**Results.**
- With noise in the **learned** directions, the error falls below "doing nothing" and close to the full-coverage
  ceiling in three of four settings. For example, at $d=8$ with 2,048 windows: 0.102–0.112, against 0.282–0.292 for
  the ordinary denoiser and 0.098 for full coverage (`SG_AD/docs/PROGRESS.md`, "Result s21e and s21f").
- With the **same noise sizes in random directions**, the network returns about its input (0.142–0.151 against 0.139),
  and spike detection falls to chance (AUC 0.50–0.51). So the **direction** of the noise does the work, not its amount.
- With our metric network as the source of directions, it matches or beats the paper's own neighbour estimate at
  16,384 windows, although the paper's estimate was given the true dimension.
- Stable: in the figure, the replicates of each arm lie within 0.015 of each other. In every panel the method's dots
  are clear of the ordinary denoiser's (s21d, s21f).

**Why it matters.** It is the first result in this project where the **learned tangent does a job that a control without it cannot
do**, with the control run. It answers item 1 of the 12 Nov audit's "what has to be shown" list.

**Limits.**
- Synthetic tori only; not yet run on real data.
- At $d=4$ with 2,048 windows, every learned arm is **worse than doing nothing**: the metric network finds too few
  directions there, and noise cannot supply the missing ones (section 3.2).
- The network's Jacobian, read as a tangent estimate, gets worse (soft dimension 13–18 against a true 8).
- An earlier description of the "fit" measure was wrong (it compared with the noisy window); it was corrected on
  12 Nov, and the figure uses the corrected measure.

### 2.2 A learned healthy set excuses healthy novelty; a memory of samples does not (s30 test 1, 11 Nov)

**Question.** The paper's central claim: geometry, unlike a detector built on stored samples, should not flag healthy
windows just because they are new.

**What was done.** The synthetic testbed (windows of a five-parameter waveform family). Two ranges of amplitude and
period are left out of training, so test windows from those "holes" are **new but healthy** by construction. The
denoiser's residual is compared with nearest neighbour, at three training sizes. The true healthy set gives the
reference.

![Novelty penalty against training size](s30_novelty_penalty.png)

*How to read it.* Novelty penalty against training size; 0.5 = new healthy windows fully excused. The black dashed
flat line is the **true** healthy set (0.55). The blue line is the learned residual. In the legend, "off-tangent
residual" is the orthogonal residual (old key, kept as saved).

**Results** (`SG_AD/docs/PROGRESS.md`, "Result s30 test 1").
- With 2,048 or more training windows, the learned residual's novelty penalty is 0.53–0.57, the same as the true set's
  0.55. It still separates every anomaly kind (AUC 1.000).
- Nearest neighbour penalises novelty, and more as data grow (0.72 → 0.83).
- At a coarse read-out level the same network penalises novelty (0.76–0.81). This fits the theory: fine levels read
  distance to the set, coarse levels read density on it.

**Limits** (from the 12 Nov audit of the paper's claims).
- It is the **plain residual** that does this, not the tangent.
- Nearest neighbour was run on raw windows. On amplitude-normalised windows the amplitude hole might vanish (not
  tested, under an hour on CPU).
- One seed. On real data there is no label-free rule yet for choosing the read-out level.

### 2.3 The direction of a deviation tells healthy novelty from an anomaly, on two synthetic systems

**Testbed (s30 test 1).** The median tangent share is 0.82 for familiar healthy windows and 0.83–0.87 for new healthy
ones, against 0.11–0.64 for the five anomaly kinds. *Limit:* windows outside the healthy range (in a healthy
direction) also score high, 0.87–0.93: this read-out cannot flag an anomaly that stays on the healthy set.

**Synthetic machine (d03 stage 0, audited, 16 Nov).** A simulated rotating machine is trained on two speed ranges; the
speeds between them are left out. The tangent share of the residual separates healthy clips at the unseen speeds from
faulty clips:
- at the read-out level chosen after seeing the results: AUC 0.97 (inharmonic tone), 0.88–0.93 (missing harmonic),
  0.99 (noise burst);
- at the level fixed in advance: weaker, 0.84–0.92, 0.56–0.73 and 0.74–0.96 (`Sound_AD/docs/PROGRESS.md`, "Audit of
  Result d03 stage 0").

![Tangent share by group on the synthetic machine](d03_stage0_tangent_share.png)

*How to read it.* One dot per clip; black tick = median. Green (healthy, unseen speed) should lie right of orange
(faults). The right panel shows the share falling with distance into the hole.

**Why it matters.** The **size** of the residual could not excuse the unseen speeds. Every method, learned or not,
flagged them (novelty penalty about 1.0). Its **direction** could. The audit's reading: a denoiser returns a point
beyond the edge of the data to the edge, so only the direction of the residual, or a symmetry built into the network,
can excuse such novelty (theory, not tested by a run). This points to reporting **two numbers per point: size and
tangent share**.

**Limits.** Synthetic only. It was not compared with the true tangent or with local PCA. In mean log-mel the healthy
set is curved: a flat tangent describes it only over a small speed step (about 0.5 Hz). On real DCASE sound this
separation did **not** appear (section 4).

### 2.4 A network built to ignore level and amplitude drift has fewer false alarms (s31, 11 Nov; s30 test 2)

**Step 1 (s30 test 2, real, logged only).** On Tuning, excusing level, amplitude and time-shift changes against the
nearest training window cuts the mean false-alarm share from 0.37 to 0.16, and on drifting series from 0.89 to 0.38.
The share of anomalies seen hardly moves (0.75 → 0.73). So **Tuning's healthy drift lies mostly in these known
symmetry directions.** *But* it loses anomalies that are themselves level or amplitude changes: 33–64-sample anomalies
fall from 1.00 to 0.25 seen.

**Step 2 (s31, real, draft report).** The symmetry is built into the network instead: a stretch denoiser that is
**equivariant** to its context's level and amplitude (shift or rescale the surroundings, and the prediction shifts or
rescales with them).

![False alarms and anomalies seen, per series](s31_equivariant_false_alarms.png)

*How to read it.* One dot per series, equivariant minus plain network. Left = fewer false alarms; above the line = more
anomalies seen. Blue = the 13 series where the plain network had many false alarms.

**Results** (`SG_AD/docs/reports/s31/summary.md`).
- Fewer false alarms on **12 of the 13** drifting series. The other 32 series hardly move.
- Unlike step 1, the 65–128-sample anomalies are kept (0.61 → 0.63 seen).

**Limits.**
- "Anomalies kept" is a net change of zero made of two series that cancel (161_Stock +7, 235_SED −6).
- The 13 series were picked by the plain network's own false alarms, so part of the fall may be regression to the mean.
- The equivariant network also differs in three training settings. A control trained alike, without equivariance,
  would isolate the cause (about 48 trainings).
- One seed.

### 2.5 Why the learned tangent is empty on real series: a cause, partly found

This was the main open problem from the 4 Nov meeting: on a typical Tuning series the learned tangent had about one
direction, or none.

- **The dimension count is limited by data (s18, s18b; synthetic and Tuning; logged only).** At the Tuning median
  (about 1,900 windows) the learned count reads about 1 whatever the true dimension; with 16,000 windows it reads
  about the truth. At a fixed number of windows, windows from **many separate stretches** recover the true dimension
  and windows from **one stretch** fall short. So what limits it is how much of the healthy set the data cover.
- **The same effect inside real series (s28 phase 2, part C2; 9 long Tuning series; logged only, audited in the log).**
  With the number of training windows fixed, training on **one consecutive block** makes the networks memorise: their
  held-out-to-training residual ratio reaches about 960. **Spreading** the same number of windows evenly over the
  training stretch keeps it between 1.0 and 54, close to the network trained on 8 to 39 times more windows on 7 of 9
  series. *Limit:* spread windows also contain more distinct samples, so coverage and the amount of distinct data are
  not separated.
- **A causal test (s32e, 10 series, audited).** On series where the learned tangent works, retraining on only the
  **first short stretch** lowers the tangent's share of a small healthy step in 8 of 10 series, to zero on two.

![Step share under three training sets](s32e_cut_data_step_share.png)

*How to read it.* One row per series; right = more of a small healthy step lies in the learned tangent. Grey = all
data; purple = a short stretch only; blue = fewer windows, but still every sample.

*Limit (from the audit):* the short stretch is also far in time from the windows it is tested on. "Too little data"
and "far from the training data" are therefore mixed. A clean follow-up is designed: short stretches from the start,
middle and end of each series (about 1.5 GPU-hours).

**Why it matters.** It turns "the tangent does not work on real data" into "the tangent needs coverage". This supports
two choices already made: spread training windows, and **pooling units** (machines, stations, sections) across domains
for the paper.

### 2.6 First label-free check of the learned tangent on real series (s32, 12 Nov, draft)

**Question.** On real series nobody knows the true tangent. One direction is known on every series: sliding the window
by a few samples. Does the learned tangent contain it?

**Result** (`SG_AD/docs/reports/s32/summary.md`). On **11 of 48** Tuning series, more than half of a 4-sample healthy
step lies in the learned tangent; a random subspace of the same size gives about 0. On the median series it holds
little, and it is empty on 8 series.

**Limit.** Not separated from a local-PCA tangent, which also inherited the learned tangent's size; a fair re-run is
under an hour on CPU. One seed.

### 2.7 Real machine sound: a few clips of the new condition help the learned networks most (d03 stage 1, verdict 8a, audited)

DCASE, 21 sections, mean log-mel spectrum per clip. When the 29–30 healthy training clips of the new condition are
added, the learned denoiser's fault-detection AUC in the new condition rises more than nearest neighbour's: by +0.072
[+0.040, +0.110] more, in 16 of 21 sections. Against Mahalanobis distance the extra rise is +0.049 [+0.014, +0.085]
(`Sound_AD/docs/reports/d03_stage1/report.md`, Section 7).

**Why it matters.** Learning from a few examples of a new condition is one of the benefits of the tangent space listed
on 12 Nov (`SG_AD/docs/note_tangent_space_value_2026-11-12.md`).

**Limits.** One training seed for this setting. The learned networks also improve on the familiar conditions (+0.03),
so the cause is untested. Whether training and test clips of the new condition share recording sessions is not checked.

### 2.8 Tools and known answers that now work

- **Label-free checks of a projector's accuracy (s22, synthetic tori, logged only).** Answers the 4 Nov question "what
  is the measure of accuracy for the manifold?". On 36 trained maps, two label-free quantities rank the maps' true
  projection error well: the healthy residual (Spearman +0.97 [+0.91, +0.99]) and idempotence, i.e. how much
  denoising a clean estimate again moves it (+0.92). *Limit:* the pooled correlation partly reflects which dataset a
  map came from; within one dataset the intervals are wide.
- **A network trained to return to the nearest point of the set (s22, synthetic, logged only).** Taught with anchors
  that lie on the true set, its error falls from 0.33 to 0.043, against 1.60 for today's clean estimate (tori,
  $d = 4$, one stretch). Most of the earlier error came from the anchors, not from the method.
- **A learned metric helps detection on synthetic data (s28 phase 1, logged only).** On a Gaussian process with exact
  answers, measuring the in-filling residual in the learned metric lifts one-sample spike detection from AUC 0.48 to
  0.97 (fast-drift process, 2,048 windows). On real Tuning (phase 2) the gain is a trade-off: fewer false alarms but fewer short anomalies
  seen; the long (64-sample) stretches gain (seen 0.45 → 0.53 without one failed series; audit of 16 Nov).

### 2.9 Applications: data pipelines verified, first held-out results

- **Volcano_AD.**
  - The feature code reproduces the published 10-minute tremor features exactly (median ratio 1.0000). It also found
    that the published "8–16 Hz" band actually covers about 8–12.5 Hz.
  - On held-out data (2016 onward, scored once from a frozen method): at Ruapehu 2022, per-station scores respond
    within 3 days of the alert-level change. The simple RSAM threshold rule responds earlier.
  - The geometry saw an **unlabelled change at KRVZ in 2015–16** for months: a change in how two features relate,
    which the RSAM rule barely saw. What the change is remains unknown.
  - *Limits:* five episodes; the held-out false-alarm rate ran above target (up to 2.7 per year against 1). The
    tangent and orthogonal parts of these scores used a weighting that is not a true projector (bug logged 16 Nov),
    so those parts await re-scoring.
- **Earthquake_AD.**
  - GNSS series for 53 stations, checked: offsets measured from our series follow the slow-slip catalogue (Spearman
    0.78 over 465 station picks).
  - One model shared by all stations does not memorise; per-station models do. *Limit:* the shared model also sees
    neighbouring stations, so pooling and extra inputs are confounded.
- **Sound_AD** (started 12 Nov).
  - DCASE 2022 Task 2 downloaded and verified (25,199 files, md5).
  - Six experiments run in five days, with three full reports (two audited, one draft).

---

## 3. Negative results that point the way

| what failed | what it tells us | where it leads |
|---|---|---|
| **3.1** At Tuning sizes, neither the nearest-neighbour estimate nor the learned count measures the true dimension; "about 4" depends on the estimator (s18) | Answers "4d seems small". The learned count is limited by coverage (section 2.5), not by the data being low-dimensional | Judge the tangent on data that cover the set: pooled units, spread windows |
| **3.2** A denoiser trained directly on carré du champ noise is worse than returning its input (s21); with too few learned directions every learned arm is (s21f, $d=4$, 2,048 windows) | The paper's method needs the flow-matching path, not a noise trick. The noise can only use directions the metric network has found | CDC-FM (section 2.1) is the formulation to keep; the tangent has to be learned first |
| **3.3** Eigenvalues above 1 do not mark regime shifts as such (s19, "island hopping") | In theory they mark an ambiguous nearest healthy window. On Tuning the very large ones come with windows far outside the training range | Read large eigenvalues as a "far from the data" flag, not as regime switches |
| **3.4** A dense network started as an exact copy of a trained CNN drifts away from its geometry; a copy that keeps the CNN's local band does not (s23, synthetic, two seeds) | Locality, not only weight sharing, is linked with good learned geometry (an association, not proven) | Keep local convolutional structure in the projector network |
| **3.5** A flat tangent plane at the nearest training sample does not excuse novelty, even the **true** one (s30 test 1); the synthetic machine's healthy set is curved beyond about 0.5 Hz (d03 stage 0) | The excuse comes from the learned set as a whole, not from a local linear plane | Learned global geometry over local PCA; a representation where an operating change becomes a shift (e.g. log-frequency) with an equivariant network, as s31 did for level and amplitude |
| **3.6** On real DCASE sound, healthy new-condition clips are no more in the learned tangent than faulty ones (d03 stage 1, audited); d02's "condition changes lie in the tangent" vanished once step length was matched (d02b, draft) | Either DCASE in this form has no low-dimensional healthy set, or our network cannot show its dimension: no known-answer check exists yet | A known-answer test on synthetic data of known dimension decides which (d03k, running since 17 Nov) |
| **3.7** In volcanic tremor, a uniform rise of all bands lies in the healthy set's dominant direction (93% of variance at KRVZ); a slow-slip event changes a GNSS window about as much as healthy variation does (scale checks, 9 Nov) | The residual misses these **by design**: they stay on the healthy set | This is the anomaly class the tangent read-out is meant for; a template (ramp) score gathers evidence over time |
| **3.8** Statistical read-outs on top of the residual (posterior priors, fitted nulls; s25, s27b) added nothing | Owner's decision, 11 Nov: back to geometric read-outs only | Scores are geometric quantities read directly, per scale |
| **3.9** One anomaly band "nothing sees" (65–128 samples) is mostly one series, 217_LTDB, whose abnormal beat is in its own training stretch (11 Nov) | A label and training-data problem, not a scale problem | Excluded from method diagnosis; noted for the paper |

---

## 4. Process and planning progress

- **Experiment reports (16 Nov).** Every experiment now gets a report with every unit shown as a dot, tables written
  by code, a "how to read" line, and an independent audit before its verdicts are used. It has already corrected this
  project's own readings:
  - four of seven verdicts written on the morning of 16 Nov were wrong or overstated;
  - the audit of d03 stage 0 withdrew a wrong explanation and **found** the positive in section 2.3;
  - d02b reversed d02's claim by matching step length.
- **Paper plan (12 Nov):** cross-domain, "learned tangent geometry under healthy novelty". An audit of its claims on the
  same day listed what had to be shown, in order. Of that list, these were run this fortnight:
  - item 1, the random-direction control: done, positive (section 2.1);
  - item 4, coverage and the learned metric on real series: done, mixed (sections 2.5 and 2.8);
  - item 5, DCASE: run on one representation; negative for the tangent (section 3.6).
- **Design notes (10–11 Nov):** a projector network, a multi-scale network, the nuisance bundle (level and amplitude as
  symmetry directions), tangent novelty. Plus an interactive guide to the stretch denoiser, and a note on the
  **value of the tangent space**: 14 benefits and how to show each (12 Nov).
- **Literature reviews** for volcano and earthquake precursors (5 Nov), read with the owner on 6 Nov. Both conclude
  that the onset of unrest, or of the event, is the supported target; pre-event anomalies are not.

### The 4 Nov meeting's questions

- [x] **"4d seems small for real data."** At Tuning sizes neither estimate measures the true dimension; the nearest-
  neighbour estimate reads high dimensions low and is inflated by noise (s18; section 3.1).
- [x] **Island hopping: are large eigenvalues regime shifts?** Not as such: they mark ambiguity, or windows far from
  the data (s19; section 3.3).
- [~] **A measure of accuracy for the manifold view.** On synthetic tori, the healthy residual and idempotence track
  the true error (s22). On real series, the time-shift step share is a first check (s32; section 2.6).
- [x] **Make the MLP act as a CNN** by copying the kernels into its weights: the copy computes the same function but
  drifts away from the CNN's geometry in training (s23; section 3.4).
- [x] **Which geometry lens for volcano and earthquake data?** Both projects started, with surveys, literature
  reviews and a first experiment each (section 2.9).
- [ ] Carried over: paper title (the plan now has an angle, not a title); Exp and Log maps from the learned tangent;
  when to spend the third Eva look.

---

## 5. Not in the highlights (main negative results, one line each)

- On real data the learned tangent has **not yet added a resolved detection gain** over the plain residual (s12 Part B,
  s17, s30 test 2, DG_AD; 12 Nov audit, Claim 2).
- DCASE: the learned healthy set does **not** excuse new operating conditions more than nearest neighbour or
  Mahalanobis distance (d03 stage 1, verdict 5, audited). CDC-FM made no difference there (dense coverage).
- The stretch denoiser's in-filling sees about as many Tuning anomalies as the old residual (s27). Its four ways of
  measuring the fill mostly repeat each other (s29 part A, draft). The learned metric loses short anomalies (s28
  phase 2).
- The posterior divergence between consecutive windows is not a timing-anomaly detector (s20, synthetic).
- Volcano: Ruapehu 2016 and 2020–21 and the Taupō onset are not seen. Earthquake: our scores show 1–55% of slow-slip
  events, the published wavelet stack 56%.
- A scoring bug: the tangent and orthogonal scores of s17, s17a and Volcano v03 used an uncapped weighting, not a
  projector. Logged 16 Nov. *18 Nov:* Volcano v03 re-scored with a true projector (v03b, §6.6); s17 and s17a not yet.

---

## 6. Update 18 Nov: follow-up runs and the repositioned paper

*Source: the presentation site `SG_AD/site_present/index.html` (served on cuda16, port 8010), which quotes each number
from the report named beside it. Most of these reports are **draft, short form**: not checked by an independent pass,
so their readings may change.*

### 6.0 Repositioning: "rare is not abnormal"

Until now the work was judged on one benchmark (TSB-AD) by one number, the average detection score. The paper is now
framed around a different question: **where does learned geometry tell new-and-healthy from faulty, and why?**
- **Domains** are chosen because they contain identifiable healthy novelty (a new speed, site or hospital), or many
  units with little data each. TSB-AD stays as the development bench.
- **Seven claimed advantages (A–G)**, each with the experiments that test it:
  - **A** distance to the healthy set, not to the training samples (s30, s34);
  - **B** the direction of a deviation separates new-healthy from faulty (d03 stage 0, d04, s30, v03b);
  - **C** exact invariance to known healthy transformations (s30 test 2, s31, s31 step 3);
  - **D** noise in the learned tangent turns the denoiser into a projection (s21, s35);
  - **E** a few clips of a new condition help the learned networks most (d03 stage 1, d07);
  - **F** label-free checks of a projection (s22, s32, s32f, s33);
  - **G** an empty tangent space can be diagnosed (s32e, s32g, s28).
- **Candidate datasets.** In hand: DCASE 2022 Task 2, GeoNet tremor and GNSS. Chosen in the paper plan: ESA-ADB
  (satellite telemetry, the only dataset found with labelled "rare but healthy" events). Candidates whose facts are
  **from memory and unverified**: MVTec AD 2 / VisA / LOCO, Camelyon16/17, BMAD and brain MRI, PTB-XL, wind turbines
  (CARE to Compare) and bridges (Z24, KW51). The survey that would check them has not run.
- **Vocabulary** (owner, 16–18 Nov): residual, tangent residual, orthogonal residual, tangent share; "known healthy
  transformation" (a symmetry of the healthy set) replaces "nuisance direction".

### 6.1 The fall in false alarms is caused by the symmetry (s31 step 3, 17 Nov, draft)

**Question.** Section 2.4's equivariant network also differed from the plain one in three training settings. Is it the
level-and-amplitude symmetry that cuts the false alarms?

**What was done.** A **control**: the same network, loss and training settings as the equivariant one, with only the
equivariant wrapper switched off. Three seeds of each (240 trainings), on all 48 Tuning series, beside the original
plain network (s27). The 13 drifting series are the same ones as before, picked before this run.

![False alarms on the 13 drifting series](s31_step3_drifting.png)

*How to read it.* One row per drifting series; each marker is one network (seeds averaged). Left is better; the dotted
line is the 1% the limit allows; the bottom row is the mean over the 13 series.

**Results** (`SG_AD/docs/reports/s31_step3/report.md`).
- Mean false-alarm share on the drifting series: 0.62 plain, 0.57 control, 0.32 equivariant.
- Equivariant minus control: −0.26, 95% interval [−0.42, −0.10]; lower on 11 of 13 series. The seeds of each arm lie
  within about 0.01 of each other. Two series (003_NAB, 146_MSL) are worse with the wrapper.
- On the other 32 series: no difference (+0.001 [−0.009, 0.014]).
- Anomalies seen: 0.750 equivariant, 0.738 control; paired difference +0.012 [−0.046, 0.072], so no loss is resolved.

**Limits.** The control is not the plain network re-seeded, so regression to the mean is ruled out only indirectly.
Drifting series still have many false alarms (0.32, against the 0.01 the limit allows). Development split; not audited.

### 6.2 A fairer nearest neighbour: the learned advantage holds for a new period, not a new amplitude (s34, draft)

**Question.** Section 2.2 compared the learned residual with nearest neighbour on *raw* windows. If nearest neighbour
failed only because of that, normalising each window should close the gap.

**What was done.** The s30 testbed and holes; nearest neighbour on raw windows, with level removed, and with level and
amplitude removed, beside the denoiser's residual and the true distance, per hole.

![Novelty penalty by hole](s34_by_hole_site.png)

*How to read it.* Novelty penalty (0.5 = new healthy windows fully excused) against training size. Left: a new
amplitude; right: a new period. Dark grey: nearest neighbour on normalised windows.

**Results** (`SG_AD/docs/reports/s30/report.md`, verdict 6).
- **Amplitude hole:** normalised nearest neighbour excuses it too; the learned network has no advantage there.
- **Period hole** (and both holes at once): normalised nearest neighbour still penalises the new windows, more as data
  grow; the learned residual stays near the true set.

**What it changes.** Headline 2 now holds only where the new healthy behaviour is not a simple transformation of the
old (here, a new period). For amplitude, a closed-form fix matches it. One seed, synthetic.

### 6.3 The learned tangent beats the true one-direction tangent and local PCA on the synthetic machine (d04, draft)

**Question.** In d03 stage 0 (section 2.3), is the *learned* tangent needed, or would the true speed direction, or a
local PCA of nearby training clips, separate unseen-speed clips from faults as well?

**What was done.** The same synthetic machine, 3 seeds. Tangent share computed five ways: the learned tangent as a true
projector and as a soft weighting; the true speed direction from the generator (one direction); local PCA of the 32
nearest training clips with one direction and with the learned number of directions.

![AUC of the tangent share by source of the tangent](d04_auc_site.png)

*How to read it.* One row per way of getting the tangent; one marker per seed and fault kind (9 per row); black bar =
median. 1 = every new-healthy clip has a higher tangent share than every faulty clip; 0.5 = no separation.

**Results** (`Sound_AD/docs/reports/d04/report.md`).
- Both learned arms separate best, then the true one-direction tangent, then local PCA; the order is the same at the
  coarser read-out level.
- The learned subspace is close to the true speed direction on healthy clips at seen speeds, and further from it on
  unseen-speed and faulty clips.

**Why it matters.** It is the one place so far where a learned subspace clearly beats local linear estimates.

**Limits.** Why the true direction does worse is untested (curvature of the mean log-mel representation is one
reading). Synthetic only; not audited.

### 6.4 Too little data, or too far away? Not the position (s32g, 17 Nov, draft)

**Question.** The audit of s32e (section 2.5) found "too little data" and "too far in time from the test windows"
mixed. Which does a user have to fix?

**What was done.** The same 10 Tuning series. Short stretches of 245 windows from the start, middle and end of each
series, with the input scale fixed.

![Step share by stretch position](s32g_rows_site.png)

*How to read it.* One row per series. Open diamond: all data. Purple: 245 windows from the start (square), middle
(triangle) or end (circle). Right = more of a small healthy time shift lies in the learned tangent.

**Results** (`SG_AD/docs/reports/s32g/report.md`).
- No position recovers the all-data step share, on any of the 10 series. Fixing the scale does not either.
- The end stretch, next to the test windows, is not clearly better than the start. No arm memorises.

**Reading.** Together with s32e (the same 245 windows keep the tangent when spread over the stretch) and s28 phase 2:
what matters is **how much of the healthy behaviour the training data span**, not their number or their position.
*Limit:* "amount of data" is the more likely reading, not shown directly, since the all-data networks differ in more
than size; time span and amount of distinct data are still not separated.

### 6.5 Label-free checks on real and synthetic series (s32f draft; s33a audited)

- **s32f: learned tangent against local PCA at fixed sizes** (48 Tuning series). Both hold far more of a 4-sample
  time-shift step than a random subspace, on 45–47 of 48 series. At equal size (2 directions) and the coarser read-out
  they hold about the same share (more than half: learned 13 series, local PCA 11). At the finer read-out local PCA
  holds more at sizes 2 and 4. So section 2.6's check works, but **with no advantage over local PCA** on real series.
- **s33a: telling regimes of different dimension apart** (synthetic, one seed, audited 17 Nov). Series alternate
  between regimes of known dimension (1 tone / 2-torus / 4-torus). At 16,384 windows the learned soft dimension and the
  local-PCA eigenvalue gap separate the regimes with AUC 0.95–1.00 in three designs. *But* on a control with no change
  of dimension the learned read-out gives 0.64 (0.5 is right), and at 2,048 windows series with no change reach 0.80.
  The false signal is unexplained; real series not tested.

### 6.6 Repeats on real data (d07, v03b, s35; drafts)

- **d07 (DCASE, 3 seeds):** the extra gain of the learned denoiser from about 30 clips of the new condition (section
  2.7) is stable over seeds 0–2, and larger than references fitted per domain. CDC-FM gains the same as the ordinary
  denoiser. The cause (the networks also improve on familiar conditions) is still untested; the few-shot curve has not
  run.
- **v03b (Volcano, re-scored with a true projector):** the tangent response to an injected ×4 rise in DSAR survives at
  all 3 stations; the response to real earthquake bursts largely disappears, so that part of v03 came from the
  uncapped weighting.

  ![Volcano response ratios](v03b_ratio_site.png)

  *How to read it.* One dot per model; peak score with the event over peak without it (1 = no response, log scale).
  Blue: tangent score with a true projector; light grey: the uncapped weighting v03 used; dark grey: plain residual.
- **s35 (CDC-FM on 19 real Tuning series):** the tori result was reproduced first (to 1e-4). On 11 series where the
  learned tangent contains the time shift and 8 where it is empty, noise along the learned tangent and round noise
  split about evenly on every measure. Idempotence is lower with tangent noise (weak); no arm memorises; **detection
  does not differ**. No real-data benefit of advantage D shown yet.

### 6.7 New negative or open results (17–18 Nov)

| what was seen | evidence | what it points to |
|---|---|---|
| At DCASE's size, the metric network shows a gap at the true dimension **only for dimension 2** (d03k) | synthetic known-answer test; draft | The DCASE tangent results (section 3.6) cannot be read yet; d06 and d08 wait on its audit |
| In log-frequency a machine-speed change is **not a pure shift**; a shift quotient does not excuse unseen speeds (d05 step 1) | synthetic; draft | Cause (analysis-window sampling) untested; the sound version of advantage C needs another representation; step 2 waits |
| CDC-FM with tangent noise gives no detection change on real series (s35) | real; 19 series; draft | Consistent with a thin learned tangent on real series (advantage G) |
| The learned dimension read-out gives a false regime signal on a no-change control (s33a) | synthetic; audited | Unexplained; needed before using it on real series |

---

## ⏭️ Next steps (planned 17 Nov; status updated 18 Nov)

*Done since 17 Nov (drafts unless marked): d03k, s33a (audited), s34, s32f, v03b, s32g, s35, s31 step 3, d04, d05
step 1, d07 part 1; reports for s21 and s30 test 1. Still to do: audits of the drafts; ESA-ADB stage 0 (do rare
nominal events lie along the healthy set, or jump off it?); verifying the candidate datasets; s36; d05 step 2; the
d07 few-shot curve; d06 and d08 after d03k's audit; the single Eva run on a frozen method. The 17 Nov plan follows
unchanged.*

*Overview: `SG_AD/docs/planning/plan_positive_directions_2026-11-17.md`. Full plans in each project's `docs/PROGRESS.md`
(17 Nov).*

**The thread.** Every positive result needs a tangent the network has actually learned. On real series the learned
tangent is thin because one training stretch covers little of the healthy set. Exact symmetry directions (level,
amplitude, time shift, and machine speed as a shift in log-frequency) need no coverage. So the plan works in three
layers:
1. make the learned tangent learnable and checkable on real data;
2. use it where it exists;
3. build the known symmetries in where it is thin.

**Running today** (started this morning):
- Sound_AD **d03k**: can the metric network show a known dimension at DCASE's size? It decides how to read every DCASE
  tangent result.
- SG_AD **s33a/s33b**: does dimension differ between regions of one series?

**Order 0: protect what we have** (CPU or short):
- **s34:** nearest neighbour on level- and amplitude-normalised windows, a fair reference for headline 2.
- **s32f:** the learned tangent against local PCA at fixed sizes.
- **v03b:** re-score the volcano tangent and orthogonal results with a true projector.
- Reports and audits for **s21** and **s30 test 1**.

**Order 1: can the tangent be learned on real series, and when it can, does CDC-FM use it?** Both use the same 11
Tuning series.
- **s32g:** short stretches from the start, middle and end, with a fixed input scale: too little data, too far from
  the data, or scaling?
- **s35:** CDC-FM with our metric network's noise on Tuning series where the tangent works, and where it is empty as a
  contrast. A tori reproduction comes first.

**Order 2: s31 step 3.** A control network with the same training settings but no equivariance, three seeds. It
isolates what cut the false alarms.

**Order 3: take the tangent and the symmetry idea to sound.**
- **d04:** the learned tangent share against the true tangent and local PCA, on the synthetic machine.
- **d05:** a log-frequency representation where a speed change is a shift, read with a shift-equivariant network.

**Order 4: DCASE at scale.**
- **d07:** new-condition clips: replicates, domain-wise references, then the few-shot curve.
- **d06:** CDC-FM with 30–300 clips per machine type.
- **d08:** per-section against pooled networks.
- d06 and d08 wait for d03k.

**Later.** s36 combines the symmetry directions, built in exactly, with a learned tangent for what is left.
