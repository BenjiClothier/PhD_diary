# Proposal: a lighter way to run the project

*Written 23 Nov 2026 for the owner. Nothing here has been changed in any repository yet: each step in section 6 waits
for the owner's go.*

## 1. The problem, in numbers
- **Eleven repositories in five months.** Hankel_AD, Hankel_CDC_AD, DG_AD, NP_AD, Wavelet_AD, SG_AD, Volcano_AD,
  Earthquake_AD, Tsunami_AD (never started), Sound_AD, SOTA_test.
- **Rules.** Each repository has its own CLAUDE.md of 14–30 KB, 262 KB in all, mostly duplicated. Each session and
  each subagent loads one: roughly 7,000 tokens before any work starts.
- **Logs.** SG_AD's progress log reached 1 MB in 24 days.
- **Results are spread over eight kinds of document:** PROGRESS entries, full reports, short-form reports, one-page
  summaries, audits, STATUS files, weekly highlights and a presentation site. On top of these sit paper plans, a paper
  skeleton and an audit of the paper plan.
- **No single place says where we came from or why** the direction changed. The weekly logs come closest.
- **The result for the owner:** reports that are either too dense or too compressed to follow, and a path that cannot
  be recalled.

## 2. One home
- **Keep SG_AD as the one active repository.** Its code (`sg_ad/`) is what every application uses.
  - Start a fresh log there.
  - Freeze the old one as `docs/PROGRESS_to_2026-11-23.md`, read-only.
- **Fold the application projects in as folders,** `domains/<name>/` (sound, ecg, volcano, gnss, sota). Each folder
  holds its data pipeline and a README, and shares the one rules file.
- **Archive the rest.**
  - Each archived repository gets a 10-line `ARCHIVE.md`: what it was for, its three main findings (from MAP §2),
    where its code is.
  - Sessions stop opening there; VS Code currently opens in DG_AD, an archive.
  - Tsunami_AD is marked "never started".
- **PhD-Research-Log keeps** the weekly logs and this research map.

## 3. Four files, each with one job

*How to read it.* One row per file. The size limit is what keeps each one readable.

| file | its one job | size limit | updated when |
|---|---|---|---|
| `COMPASS.md` | where we stand, the open questions, next steps, parking lot, decision log | one page | at each change of direction, and weekly |
| `FINDINGS.md` | the claims ledger: one row per claim, its evidence grade and its source | about 40 rows | only when a result changes a claim |
| `LOG.md` | dated entries, at most 15 lines each: which question, what was run, the result, the verdict, what it changes | — | each experiment |
| `results/<id>/card.md` | the result card (below), with `fig/` and `data/` beside it | one page | each experiment |

- **Full reports and audits remain, but only for results that go into a paper.** The report-writer and report-auditor
  agents are kept for that.
- **The weekly supervisor log** is built from the week's decision-log rows, changes to FINDINGS and cards, not written
  from scratch.

## 4. The result card (replaces short-form reports and summaries for routine work)

```markdown
# <id>: <the question in one sentence>                    serves Q1 | Q2 | Q3
<date> · draft | checked · command or script that produced it

**Why.** One line: the earlier result or question that prompted it.
**Setup.** Data and split; the arms, named in words; seeds; what is compared with what. At most five lines.
**Figure.** One figure, every unit as a dot. How to read it: what a dot is, the unit, which way is good,
the value of doing nothing and of a perfect method.
**Findings.** At most three, in plain words, each with one number (with its interval) and the table it comes from.
**Verdict.** Positive / negative / needs further research. Grade: synthetic or real; seeds; units; split.
**What would overturn it.** One line.
**What it changes.** The row of FINDINGS.md or line of COMPASS.md it changes, or "nothing".
```

The card is written from the runner's saved tables, as now: no number typed by hand.

## 5. Rules: one short file

A draft for SG_AD's CLAUDE.md, about 3 KB, replacing the 30 KB one.
- The GPU guide, the full report protocol, the vocabulary details and the presentation rules move to
  `docs/reference/`, read only when needed.
- The owner's standing rules are kept. They are compressed, not dropped.

```markdown
# CLAUDE.md: geometric anomaly detection (SG_AD)

Read COMPASS.md first (one page). Every experiment names the open question (Q1–Q3) it serves. If it fits none,
propose a decision-log row in COMPASS.md and wait for the owner.

## Standards
- Report what the evidence shows, plainly, including negative results. No hyperbole.
- Keep three kinds of claim apart: run here; quoted from a paper; untested reading. Never present the last two as the first.
- State the protocol behind every number: data, split, metric, seeds.
- No numeric predictions or pass/fail thresholds. Before a run: question, measure, baseline. After: effect sizes with
  intervals, where it works and where it does not.
- Before building anything, run one cheap check of its assumption on real development data.
- When a result disappoints, ablate before replacing. Two fixes fail in a row: stop and restate the problem in one sentence.
- Synthetic data test correctness; real data decide value. Baselines are references, never gates.
- The held-out split is used once, on a frozen method, and disclosed.

## Writing
- Chat: plain ASCII maths; define each term at first use; one or two numbers in prose; one verdict per finding
  (positive / negative / needs further research); name arms in words.
- Docs: LaTeX maths. Residual r = x - D(x); tangent residual Pr; orthogonal residual (I-P)r; tangent share
  |Pr|^2/|r|^2; say whether P is a true projector. "Known healthy transformation", not "nuisance direction".
  Memorisation ratio = d1/d2 (nearest over second-nearest training point). Delay vector, not "Hankel window".
  Fibre = what the projection sends to one point.
- Each experiment: one LOG.md entry (at most 15 lines) and one result card. Full report and audit only for paper
  results (docs/reference/reports.md). FINDINGS.md changes only when a claim changes.
- Paper reviews in docs/papers/, named by title; cite file:line or section, not memory.

## Compute and agents
- Jobs run in detached tmux with a FINISHED marker and one background watcher; never a blocking run.
- GPU hosts: key-based only, ssh -o BatchMode=yes. Never use, copy or echo the sshpass password in ~/.zshrc.
  Hosts and commands: docs/reference/gpu.md.
- Agents: at most two at once, with a full brief; experiment-runner defaults to haiku (sonnet for hard code); no
  forks; no reading fan-outs; surveys only overnight.

## Data
- Whakaari only together with other volcanoes, never alone.
```

**Saving:** about 27 KB less per session start and per subagent, roughly 6,500 tokens each time. Several memory notes
(vocabulary, report protocol, verdict wording) would then duplicate the rules file and can be merged into it.

## 6. Guarding against drift
- **One active branch and at most one side quest at a time.** COMPASS names both.
- **Every experiment names its question.** A new idea that fits none of Q1–Q3 goes to the parking lot, unless the owner
  adds a question. A decision-log row then says what is parked because of it.
- **Look back at each weekly log.** Did this week's work follow from last week's results? If not, add a decision-log
  row saying why.
- **Before a new design, write the one-sentence problem it solves,** and name the failing component of the last
  design. This is the 27 Oct audit's rule, applied to designs as well as to fixes.

## 7. Migration, step by step (each needs the owner's go)
1. The owner reads MAP, DIRECTIONS and COMPASS, and edits Q1–Q3 and the paper list, with the supervisors if possible.
2. In SG_AD:
   - freeze `docs/PROGRESS.md`;
   - start `LOG.md`;
   - replace CLAUDE.md with the draft above;
   - move the long sections into `docs/reference/`.
3. Seed `FINDINGS.md` from MAP §5 (F1–F14).
4. Write `ARCHIVE.md` in Hankel_AD, Hankel_CDC_AD, DG_AD, NP_AD, Wavelet_AD and Tsunami_AD.
   - Then fold Sound_AD, SOTA_test, Volcano_AD and Earthquake_AD into `SG_AD/domains/`, or archive them likewise.
   - Open VS Code on SG_AD.
5. Leave existing draft reports as they are. A draft is audited only if a paper needs it.
6. Trim the memory index to what the new rules file does not already say.
