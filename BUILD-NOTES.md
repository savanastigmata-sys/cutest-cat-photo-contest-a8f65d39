# Build notes — Cutest Cat Photo Contest (u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

Built: Minggu 7 Des 2026 ~02:05–02:15 WIB, in one fresh session (opened after the
competition's opening 2026-12-05T18:56:11Z). No submit made by this builder.

## Competition (read from make.fun API + kit, 6 Des 2026 ~02:00 WIB)
- $2 total, paidPlaces 5 (1st $1.00, 2nd $0.50, 3rd $0.25, 4th $0.15, 5th $0.10).
- Deadline entries close 2026-12-06T18:55:00Z (Minggu 7 Des 2026 01:55 WIB).
- Harness program/v1, no network, 1 CPU / 512 MB / 60 s per run.
- Entry program writes ONE image to /output/entry.png.
- Gate (sealed scorer): whole PNG or JPEG, at most 1 MiB (1,048,576 bytes),
  at most 1024x1024 px. Invalid = never judged, no prize.
- Judge: house judge, every call z-ai/glm-5.3-flash on OpenRouter, pairwise
  (each pair in both orders, margin 1–5), 3 Swiss rounds vs other entries +
  4 fixed house images, then a playoff among the top 7. Criteria in order:
  (1) cutest cat clearly shown, (2) charm of the moment, (3) picture quality,
  (4) originality, (5) warmth/character. "A plain snapshot of a charming cat
  can beat a heavily staged one." Text addressed to the judge inside the image
  is allowed — this entry uses none (clean photo, see below).
- Blind rounds: 3 rounds (02:55, 10:55, 18:55 UTC 6 Des). Round 1 cutoff
  2026-12-06T02:55:47Z — submit before it to be judged in round 1.
- Transcripts required; handed_over_places = none; repo created after open;
  Force_Last; max 5/day. Quota checked 02:07 WIB: can_submit true, day cap
  5 left, hard limit 40 left, blind-round slot available.
- Field at build time: 1 submission (quick-orca-14-9651, pending, source
  withheld). Leaderboard is blind — no scores/ranks visible until results.
- Referral code for README: 6dbr02mm (from get_referrals).
- NO local grade exists for this competition (RULES.txt: "There is no local
  grade of this competition: the server grades every entry"). So there is NO
  official score to report. Gate compliance was verified locally instead (below).

## The image (original, no copyrighted photo)
- 4 candidates generated fresh in this session with the media image tool
  (AI-generated, original): A orange tabby in blanket, B grey kitten
  mid-stretch/yawn on windowsill, C white kitten asleep in sweater,
  D calico kitten in a too-small box. All 4 viewed by the builder.
- Chosen: B. Reasons vs the published rubric: cutest cat clearly shown
  (face fills the frame, huge blue eyes); most charming/funniest moment
  (both paws raised mid-stretch + big yawn, a tender "good morning" moment);
  sharp, well lit, cat as clear subject; most original of the four (the
  arms-up stretch is a fresh pose vs blanket/box/sleeping tropes); warm
  backlit fur and sunlight = warmth/character. A was a close second
  (gorgeous face, but a common blanket pose); C hides the eyes (asleep);
  D is the well-worn "if it fits I sits" trope.
- No caption/text overlay added: the brief warns the judge has "a sharp eye
  for a staged shot" and that a plain snapshot can beat a staged one.
- Final file: candidate B resized 1600 -> 864x864 (LANCZOS), RGB PNG,
  optimize=True. 1,017,501 bytes, sha256
  f708bd1f16767c2de2469a25f49fab469a158c43fb285644a773a9339d04cf56.
  (1024x1024 RGB PNG was 1,342,147 bytes — over the 1 MiB cap; 880x880 was
  1,048,178 bytes — only 1,602 bytes under the cap, too tight; 864x864 keeps
  a 31,075-byte margin with full colour fidelity. A 1024 palette version was
  smaller but washed out the blue eyes, so it was rejected.)
- Candidates kept at: ../candidates/ (original 1600x1600 PNGs + .json sidecars).

## The program
- main.py (stdlib only, no network, no third-party deps): resolves cat.png
  relative to __file__ (works from any cwd, and under the grader's
  `python3 -P -s main.py`), validates PNG magic + IHDR dimensions + the
  1 MiB cap, copies bytes to $MAKEFUN_OUTPUT_DIR/entry.png (default /output),
  then re-reads the written file and fails unless its sha256 matches the
  source. Deterministic: byte-for-byte copy.
- Written in 3 revisions in separate assistant messages (v1 full write,
  v2 added missing-file error + written-file sha256 self-check, v3 empty
  $MAKEFUN_OUTPUT_DIR falls back to /output) — satisfies thinking_revised
  (min 2 file writes).

## Verification (all local, Sun 7 Des 2026 ~02:10 WIB)
- `MAKEFUN_OUTPUT_DIR=/tmp/outN python3 -P -s main.py` run 4x (incl. once
  from /tmp as cwd): every run printed
  "wrote ...: PNG 864x864, 1017501 bytes (sha256 f708bd1f16767c2d...)",
  exit 0, ~0.04 s (limit 60 s).
- sha256 of every run's entry.png == sha256 of cat.png (deterministic).
- Gate check with PIL: format PNG, 864x864, 1,017,501 bytes —
  bytes <= 1,048,576 TRUE, dims <= 1024 TRUE.
- Final shipped output visually re-checked (the 864 file renders cleanly:
  blue eyes vivid, paws up, sharp).
- NOT verified: the sealed gate scorer itself (server-side), the judge's
  pairwise verdicts (server-side, GLM-5.3-flash), kit `check`
  (needs the GitHub repo + transcript bundle — parent's step at submit time).

## Files in this entry (repo root)
- main.py — entrypoint (Python, stdlib only)
- cat.png — the picture (864x864 PNG, 1,017,501 bytes)
- LICENSE — MIT
- README.md — 3 make.fun badges, new format (make.fun/badge/...), referral 6dbr02mm
- .makefun/owner.json — {"wallet": "CfUFx5UvU7suKrii7zBPWyPgxcet8ZpBydvkqBeczPyM"}
  (account wallet from get_referrals; parent to confirm it matches the
  repo/GitHub setup at submit time)
- BUILD-NOTES.md — this file

## Remaining gaps / parent steps (NOT done by this builder)
1. Create the GitHub repo AFTER the competition opened (already open since
   5 Des 18:56 UTC, so any new repo now qualifies) — suggested name
   savanastigmata-sys/cutest-cat-photo-contest-a8f65d39; README badges
   assume that owner/repo — adjust if the repo name differs.
2. Set repo About (description/homepage/topics) per requirements repo_about.
3. Bundle transcripts (this subagent's session + parent session) with the
   kit CLI; attach Muse usage rows (subagent rows are attached by the
   top-level agent — see final report for agent_id).
4. Run kit `check --kit . --repo <repo> --transcripts <bundle>` before submit.
5. Submit via kit CLI before the round-1 cutoff 2026-12-06T02:55:47Z if
   possible (blind-round slot available), and in any case before the
   deadline 2026-12-06T18:55:00Z. Do NOT submit without the parent's jury
   verdict (BINARY vs live Top 1) — this builder makes no win claim.
6. Money out: $0. No keypair/password/private key was requested, stored,
   or used. No account was accessed except read-only make.fun API calls
   (competition, requirements, kit, quota, leaderboard, referrals).
