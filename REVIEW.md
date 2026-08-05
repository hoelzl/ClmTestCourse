# Maintainer review — before this repo goes public

Staged 2026-08-05 for hoelzl/clm#682. Nothing is published; this directory is
a local git repo with no remote. Review, then decide.

## What survives from the course material (the review surface)

1. **Code cells are verbatim** (minus full-line comments). That includes
   string literals and inline comment tails. The complete list of
   **non-ASCII** survivors is in `REVIEW-FLAGS.txt` (11 lines) — all German
   string literals in teaching code:
   - chat-bot demo prompts ("Erzähl mir einen kurzen Witz.", "Wie heiße ich?")
     in `topic_110_companion_subdir`;
   - string-literal demos ("Benachbarte Stringliterale …") in
     `topic_110_idless_localized`;
   - a π/unicode print in `topic_110_code_heavy`;
   - **one distinctive line**: the Caesar-cipher deck's BBC/Operation-Overlord
     example string (`topic_130_project_pool`, line 128). Worth replacing if
     you want zero course flavor; it is also the deck's charm.
   ASCII English strings also survive (swept: only alphabet constants and
   generic one-liners — no prose paragraphs).
2. **`slide_id` values are preserved** (they are the structural identity the
   corpus exists to test) and carry generic teaching vocabulary
   (`what-is-the-decorator-pattern`, …). Same for **deck file stems**
   (`slides_np_computation_old.de.py`, …). Renaming stems is possible but
   changes nothing the gates measure; say the word if you want neutral stems.
3. **j2 header titles** were replaced with filler (`header_de("Wert Thema …")`)
   — grep `{{ header_` to eyeball them.
4. **Inline comment tails** inside code lines are kept (only full-line
   comments were replaced). Spot-checks found no prose there, but it was not
   exhaustively enumerated.

## Decisions (recorded 2026-08-05, maintainer review)

- **License**: CC BY-NC-SA 4.0 (maintainer chose a non-commercial,
  attribution, share-alike variant; the `LICENSE` file carries the legal
  code).
- **Repo name**: `ClmTestCourse`, as staged.
- **BBC/Overlord string**: KEPT (the deck's charm).
- **Deck stems and slide ids**: KEPT as-is.
- **Course specs**: added (`course-specs/`, one per prog-lang) so the corpus
  works with every spec-driven CLM surface; executing builds need the usual
  course runtime and are not a CI concern.

## What happens after your approval

Per the plan on hoelzl/clm#682: publish this repo, retarget CLM's corpus
gates at it (pinned fetch, CI-runnable), keep the private full-corpus run as
a local option via `CLM_SYNC_CORPUS_DIR`, and move the course-side hygiene
gate into PythonCourses with a pinned clm.
