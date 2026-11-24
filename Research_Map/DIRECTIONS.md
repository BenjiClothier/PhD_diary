# Directions: what may have been missed, where the work could perform well, and the papers

*Written 23 Nov 2026 for the owner and supervisors. It builds on [MAP.md](MAP.md): F1–F14 are its claims, A1–A11 its
assumptions. Everything here is a proposal. Nothing in it has been run, and every literature point comes from a quick
web search on 23 Nov; none of the papers has been read in full yet.*

---

## 1. The narrative, restated so it can be tested

> Data are structured. We want to learn the simplest structure of the data. Data that lie on this structure are
> normal. The simplest structure is not always learnable, so we use a learned tangent space as a surrogate.

Three questions follow from it. Every future experiment should name the one it serves:
- **Q1. Can it be learned?** When can the structure be learned from the data at hand, and how can we tell without
  labels? This covers coverage, memorisation, dimension and label-free certificates.
- **Q2. Known or learned?** Where part of the structure is known (a symmetry such as level, amplitude, time shift or
  speed), does building it in beat learning it? And does a learned tangent add anything on top?
- **Q3. Which structure is simplest?** Does choosing the structure by description length (section 2) give a better
  score, a better dimension or a better weighting than the hand-made choices so far?

---

## 2. What may have been missed: simplicity as a principle (Occam, MDL, Kolmogorov)

**The gap.** The narrative says "simplest structure", but no experiment has defined "simplest" or used it to choose
anything. Dimensions, read-out levels, the weighting of tangent against orthogonal residual, and the network's size
were all chosen by hand or by labelled results.

**The principle.** Minimum description length (MDL) gives "simplest" a precise meaning:
- describe the data with a model plus the data given the model;
- prefer the model that makes the total shortest.

Three precedents match our narrative closely:
- **Rissanen, "MDL denoising"** (IEEE Trans. Inf. Theory 46(7), 2000). Noise is *defined* as the incompressible part of
  the data, and the signal as the compressible part. Our clean estimate and residual are the same split.
  [abstract via secondary sources](https://arxiv.org/abs/cs/0609138)
- **Kolmogorov's structure function** (Vereshchagin & Vitányi, IEEE Trans. Inf. Theory, 2004). This is the theory of
  "the simplest model that explains the data"; a good model identifies which bits of an object are noise.
  [arXiv cs/0204037](https://arxiv.org/abs/cs/0204037)
- **MDL as an anomaly score:** "The Odd One Out" (Smets & Vreeken, SDM 2011) scores a point by its code length under
  a model of the normal data, on binary data. [paper](https://vreeken.groups.cispa.de/pubs/2011/occc-smets,vreeken.pdf)
  For time series, compression-based dissimilarity (Keogh, Lonardi & Ratanamahatana, KDD 2004) is a parameter-free
  version. [paper](https://www.cs.ucr.edu/~eamonn/SIGKDD_2004_long.pdf)

**What it would change for us.** All of the following are untested readings.

1. **One score with a principled weighting.** Locally, model healthy windows as a point on the structure plus noise.
   - The tangent (dimension $d$) has spread $\sigma_t$; the other directions have noise level $\sigma_n$.
   - The code length of the residual $r$ is then, up to constants,
     $$L(x) \approx \frac{\lVert Pr\rVert^2}{2\sigma_t^2} + \frac{\lVert (I-P)r\rVert^2}{2\sigma_n^2} + \tfrac{d}{2}\log \sigma_t^2 + \tfrac{W-d}{2}\log\sigma_n^2 .$$
   - This is a local Gaussian (probabilistic PCA) likelihood. Its first two terms are close to s28's whitened
     in-filling score, which gave mixed results on Tuning. So the data term is not new to the project.
   - **What MDL adds is the model term**, in points 2 to 4.
   - It would also replace the hand weighting of tangent against orthogonal residual, and the uncapped `proj`, with
     one rule.
2. **A principled dimension.** Choose $d$ where one more direction saves fewer bits than it costs to describe
   (Minka, "Automatic choice of dimensionality for PCA", NIPS 2000, does this by Bayesian evidence).
   [paper](https://proceedings.nips.cc/paper_files/paper/2000/file/7503cfacd12053d309b6bed5c89de212-Paper.pdf)
   - This recasts A10. A learned dimension near 1 at Tuning sizes may be the right answer for about 1,900 windows,
     not a failure.
   - It is testable on the tori, where the true dimension and the coverage are known: does the MDL choice track the
     learned count as $N$ grows (F7)?
3. **Known symmetries cost almost nothing.** A level, amplitude or time-shift change takes one or two numbers to
   describe, whatever the data size.
   - This is one candidate explanation of F4: the built-in symmetry helps where the learned tangent fails, because
     known structure needs no coverage.
   - It gives the narrative's caveat a precise form: build in what is known, learn what the data can pay for, and use
     the tangent only where it is affordable (Q2).
4. **Memorisation is a model-cost problem.** A network that copies its training windows has a long description.
   - Today, memorisation is diagnosed after the fact (the memorisation ratio; the held-out-to-training residual
     ratio).
   - A prequential code length (code each held-out window with the model trained on the windows before it) would be
     a selection criterion instead. Untested.
5. **A known trap and a ready baseline.** The likelihoods of deep generative models are dominated by how complex an
   input is.
   - Serrà et al. (ICLR 2020) correct the likelihood by a standard compressor's code length.
     [arXiv 1909.11480](https://arxiv.org/abs/1909.11480)
   - Goodier & Campbell (2023) do the same for diffusion models. [arXiv 2310.17432](https://arxiv.org/abs/2310.17432)
   - Our denoiser is a diffusion-model quantity, so this correction applies and is a fair baseline.

**Risk.** MDL could turn out to be a re-description of what is already done. It earns its place only if it changes a
decision (the dimension, the weighting or the score), and each of those can be tested on the existing synthetic
testbeds in a day or two.

**Prior art to check before claiming novelty:**
- MDL and Bayesian PCA;
- mixtures of factor analysers, the classical "simplest local structure" model, which should be a baseline in every
  domain anyway (12 Nov audit, §3.3);
- MDL-based outlier detection (Smets & Vreeken and its follow-ups, e.g. COMPREX);
- complexity-corrected likelihoods.

---

## 3. Where the work could perform well: choosing a dataset

**Why the choice matters more than the method.** MAP F5–F7 and A1 say the learned tangent needs data that cover the
healthy behaviour. F4 says known symmetries help where data are thin. So a dataset should be chosen for what the
method needs, and checked *before* any method is built on it (27 Oct audit, rule 1).

**What a good dataset has.** Each property is tied to the project's own evidence:
1. **Coverage.** Many healthy samples spanning the healthy behaviour: pooled units, or long records (F6, F7; GNSS e02).
2. **A known healthy transformation**, to show Q2: amplitude, level, time warp, speed (F4, F8).
3. **Identifiable healthy novelty** (new unit, condition or patient), for "rare is not abnormal" (F8, F12).
4. **Low intrinsic dimension relative to the sample count.** DCASE log-mel fails this (25–60 dimensions, nearly
   Gaussian; F12).
5. **A published state of the art under an official protocol** (SOTA_test).

**Candidates.** *How to read it.* One row per candidate dataset, one column per property above. Facts marked (m) are
from memory and must be verified. "In hand" means downloaded and checked in one of the projects.

| candidate | coverage | known transformation | healthy novelty | our evidence so far | main risk |
|---|---|---|---|---|---|
| **ECG beats** (MIT-BIH arrhythmia (m), PTB-XL in hand) | many beats per record, many patients | heart-rate time warp, baseline wander, amplitude | new patient | the learned tangent held the time shift on smooth cycle series incl. MITDB (s32); PTB-XL record-level residual 0.768 vs 0.860 published (x02) | record-level labels in PTB-XL; beat segmentation needed; orthogonal residual below residual (x02) |
| **DCASE 2022 Task 2** (in hand) | about 1,000 clips per section (m) | machine speed, though not a pure shift in log-mel (d05) | new operating condition, labelled | denoiser above NN and Mahalanobis on clip vectors; 61 vs 78 published; tangent share fails on real data (F12) | high dimension; top systems use section labels |
| **Image features** (MVTec AD, VisA, MVTec AD 2 (m)) | dense: many patches per image | small translations | weak (LOCO's logical anomalies (m)) | Phase 0: small gain on a saturated benchmark | crowded field; MVTec AD at its ceiling |
| **Multi-unit sensors** (SMD's 28 machines (m); ESA-ADB) | pooling across units | level and amplitude per unit | ESA-ADB is the only dataset found with labelled rare-but-healthy events | none run; ESA-ADB access not verified | size; multivariate pipeline |
| TSB-AD-U | one short stretch per series | level, amplitude, time shift | not labelled | F1, F4, F5 | coverage too small for a learned tangent; keep as the development bench |
| Volcano tremor, GNSS slow slip (in hand) | few stations, decades of data | uniform band rise lies along the set | unlabelled | few events; mixed (v03, e02) | too few labelled events for a methods paper; park for an application paper |

**Screening protocol (proposal; about one to two days per candidate, no new methods).** Run the existing code on each
candidate and report:
- (a) the learned dimension against training size: does it settle?
- (b) the share of a known-transformation step inside the learned tangent, against local PCA at matched size (the s32f
  code);
- (c) the memorisation ratio $d_1/d_2$ of the clean estimates beside the inputs' own;
- (d) residual, NN, Mahalanobis and a mixture of factor analysers, as reference scores.

**Choose the dataset where (a)–(c) show a structure that can be learned,** not the one where (d) is highest.

**My first choice to screen: ECG beats.**
- They match all five properties on the project's own evidence.
- PTB-XL is already in hand, and a beat-level representation is a small step from x02.

The open question is whether x02's result (orthogonal residual below the plain residual) holds at beat level; x06 is
already asking why.

---

## 4. Papers: two or three, with what each still needs

*How to read it.* One paper per row block; "exists" lists results already logged (MAP §5); "missing" lists what a
referee would ask for. Status is my assessment.

### Paper A. Build in what is known, learn the rest (Q2)
- **Claim.** Known healthy transformations, built in as exact symmetries, remove false alarms that a learned structure
  cannot. A learned tangent is useful only for what remains.
- **Exists.**
  - F4 (real, development, 3 seeds, cause isolated by a control).
  - F8: the learned advantage is real for a new period, but for a new amplitude a closed form matches it.
  - F2: a small resolved closed-form tangent gain on held-out data.
- **Missing.**
  - s36 (known symmetries plus a learned tangent for the rest).
  - An instance-normalisation baseline (e.g. RevIN (m)), because the 12 Nov audit flagged the mechanism as common.
  - A second domain with a time warp: ECG beats.
  - One disclosed held-out run (the third Eva look).
- **Status.** The core result exists on the development split. **Closest to a paper.**

### Paper B. When can the healthy structure be learned? (Q1)
- **Claim.** At realistic sizes, what a network learns about the healthy structure is limited by coverage, not by
  sample count. This can be diagnosed without labels, and it explains when learned-geometry detectors fail.
- **Exists.**
  - F6, F7 (s18, s18b, s32e audited, s32g, s28 phase 2).
  - F10: label-free certificates (s22).
  - F11: CNN against MLP (s09, s13, s23).
  - s33a: telling regimes apart by dimension.
  - The memorisation ratio.
- **Missing.**
  - Seeds on s18b and s22.
  - One real dataset with pooling, where coverage can be varied.
  - The MDL dimension test of section 2, point 2, which would give the paper a principle as well as observations.
- **Status.** Mostly synthetic. It can be written as an analysis paper largely from existing results.

### Paper C. Anomaly as excess description length (Q3)
- **Claim.** Score a window by how much it costs to describe given the simplest healthy structure.
  - The structure has three parts: known symmetries at no cost, a learned structure, and a tangent dimension chosen
    by MDL.
  - This unifies the residual, tangent and orthogonal residual, and known-symmetry scores, and fixes their weighting
    and dimension by one rule.
- **Exists.** Pieces only: F2, F4, s28 (whitened score), the certificates.
- **Missing.** All of it, tested on the dataset chosen by screening.
- **Status.** An idea. **The most original of the three, and the most speculative.**

**Not proposed now:** a volcano or GNSS application paper (too few labelled events; better after A or C exists), and
the 12 Nov "learned tangent geometry under healthy novelty" headline (F5, F12 do not support it on real data yet;
parts of it live on in A and C).
