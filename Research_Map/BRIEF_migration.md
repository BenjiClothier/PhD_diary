# Brief: lean migration (run in a fresh session)

*Written 23 Nov 2026. Paste this file's path into a new Claude Code session opened in
`/vol/grid-solar/sgeusers/clothibenj/git/myGit/SG_AD`. Budget: about 70–90k tokens. No agents (no subagents, no forks).
Read only the files named below.*

## Context (read these first)
- `/home/clothibenj/Documents/git/PhD-Research-Log/Research_Map/COMPASS.md`: the plan. Q3 and Paper C are **parked**.
- `/home/clothibenj/Documents/git/PhD-Research-Log/Research_Map/PROPOSAL_new_organisation.md`: §3 (four files),
  §4 (result card), §5 (draft rules file).
- `/home/clothibenj/Documents/git/PhD-Research-Log/Research_Map/MAP.md`: §2 (phases; for archive notes) and §5
  (F1–F14; for FINDINGS).

## Constraints
- Touch documents only. Do **not** change `out/`, `experiments/`, `sg_ad/`, `data/`, or move any project folder.
- Do not touch the owner's tmux sessions. Do not delete anything; rename or copy instead.
- Remove Q3 and MDL items from anything you write: no description-length wording in the new rules or FINDINGS.
- Show the owner the new CLAUDE.md before replacing the old one (step 2).

## Steps
1. **Freeze the log.** In SG_AD: `git mv` (or `mv` if not a repo) `docs/PROGRESS.md` →
   `docs/PROGRESS_to_2026-11-23.md`. Create `LOG.md` at the repo root with a header: entries at most 15 lines; each names
   Q1 or Q2; old log path given.
2. **Short rules file.** Read `SG_AD/CLAUDE.md` once. Write the PROPOSAL §5 draft as the new `CLAUDE.md` (≤ 4 KB), with
   two edits: questions are Q1–Q2 only; the first line points to
   `/home/clothibenj/Documents/git/PhD-Research-Log/Research_Map/COMPASS.md` (or copy COMPASS.md into SG_AD and point
   there; ask the owner which). Move the old file's long sections, unchanged, into `docs/reference/`:
   `gpu.md` (GPU cluster guide), `reports.md` (experiment-report protocol), `vocabulary.md` (residual vocabulary,
   memorisation ratio, fibre), `presentations.md`. Keep the old file as `docs/reference/CLAUDE_old_2026-11-23.md`.
   Show the owner the new file and its size; replace only after a yes.
3. **FINDINGS.md** at the SG_AD root: copy MAP §5's table (F1–F14) with columns claim / grade / source / last changed.
   Add a line: "changes only when a result changes a claim".
4. **Result-card template:** write PROPOSAL §4's card to `docs/templates/result_card.md`.
5. **"To look at" in COMPASS.md:** add a section listing unseen or unfinished results, each with its output path:
   - s37 finished 23 Nov 10:18, not analysed (`SG_AD/out/s37/`, logs `run.log`, `run2.log`);
   - s38 finished, draft report not read (`SG_AD/docs/reports/s38/`);
   - SOTA_test x06: log stopped 20 Nov 11:45 with no FINISHED marker, probably died (`SOTA_test/out/x06/x06.log`);
     check with one `tail`, do not relaunch;
   - s33c: no log found; check `SG_AD/out/s33c/` once;
   - draft reports not read by the owner: the rows marked draft in `SG_AD/docs/reports/INDEX.md` (list the ids only).
6. **Archive notes.** In Hankel_AD, Hankel_CDC_AD, DG_AD, NP_AD, Wavelet_AD and Tsunami_AD, write `ARCHIVE.md`
   (≤ 10 lines): what it was for, its dates, its two or three main findings (from MAP §2), where its code is, and
   "archived 23 Nov 2026; active work is in SG_AD". Tsunami_AD: "never started". Do not edit their CLAUDE.md.
7. **Memory.** In `/home/clothibenj/.claude/projects/-vol-grid-solar-sgeusers-clothibenj-git-myGit-DG-AD/memory/`:
   update `active-project-sg-ad.md` (one active repo, COMPASS path, Q3 parked, archives listed); propose to the owner
   which notes now duplicate the new rules file (vocabulary, reports protocol, verdict wording) and delete only those
   the owner approves; update `MEMORY.md` to match.
8. **Website.** Rebuild and republish the research-map site to the same link
   (`https://claude.ai/artifact/L6fAxyhQ6fchsYCwgM3M6v`): the build script is
   `Research_Map/site_build/build_site.py`: make an empty folder `out/` inside `site_build/`, copy `lineage.svg` into it,
   run `python3 build_site.py <path to site_build/out>` (it reads `template.html` from the parent folder). Publish with `url` set to the link above.

## Report back (short)
What was created or renamed (paths), the new CLAUDE.md size, the "To look at" list, and anything skipped.
