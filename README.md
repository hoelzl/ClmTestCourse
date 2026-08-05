# ClmTestCourse — the pinned public corpus for CLM's regression gates

A curated, sanitized test course for [CLM](https://github.com/hoelzl/clm)
(hoelzl/clm#682): a **pinned, CI-runnable** corpus for the parse/diff
regression gates, replacing the private moving-target checkout those gates
used to depend on. It is **parse/diff-grade, not build-grade**: only deck
halves and voiceover companions are included (no images, data files, or
cassettes). The buildable HTTP-cassette topic for hoelzl/clm#681 will be
authored separately and added later.

## Course specs

`course-specs/test-course-python.xml` and `test-course-cpp.xml` (one per
`prog-lang`, like the real repos) make every spec-driven CLM surface work
against this corpus — `clm validate SPEC --deep`, `clm course decks`,
`clm export outline`, the sync verbs over a spec'd tree. Deep validation
**intentionally reports findings** in `module_200_refusals` and
`module_130_observations`; that is what those decks exist for (currently
4 errors + 1 warning, all by design). An *executing* `clm build` needs the
same runtime any course does (numpy/openai for the Python decks, a C++
kernel for the cpp module) — CI consumes this corpus parse/diff-grade only.

## License

[CC BY-NC-SA 4.0](LICENSE) — Attribution, NonCommercial, ShareAlike.
Deliberately more restrictive than CLM's MIT: the sanitized decks derive
from the maintainer's course material.

## What is in here

16 DE/EN split-deck pairs chosen by measurement (see the manifest) to cover
the shapes CLM's gates assert on:

| Module | Shape |
|---|---|
| `module_100_pools` | the largest positional pools in the source corpus (170- and 124-member pools — the re-keying blast-radius class) |
| `module_110_shared` | shared-code-heavy deck (241 members — the `record_neutral` population) |
| `module_120_localized` | localized-heavy decks with `voiceover/` subdir companions |
| `module_130_observations` | parse-observation carriers (`one_sided_member`, `shared_divergence`) |
| `module_140_layouts` | sibling companion layout (extinct in the live corpora; synthesized) |
| `module_200_refusals` | one deck per §3.4 refusal code (`idless_localized` from the corpus; `duplicate_id`, `idless_anchor`, `idless_narrative`, `legacy_title_companion` synthesized — those shapes were normalized out of the real repos) |
| `module_300_cpp` | `//`-comment-token decks, incl. a cross-language twin of a Python deck and a 40-member project pool |

## Provenance and sanitization

Eleven decks derive from [PythonCourses] and [CppCourses] via
`scripts/curate_test_course.py` in the CLM repo; five are hand-authored.
Sanitization is **deterministic and structure-preserving**: cell headers
(ids, tags, `lang=`, `for_slide`) are verbatim; markdown prose is replaced by
per-language filler; code lines are kept, full-line comments replaced. The
same input line always maps to the same output line, so every byte-equality
relation between DE/EN halves — what the sync differ measures — is preserved.
Verified per deck: identical member key sequences, langness/layout/kind/role,
observation kinds, refusal codes, and shared-cell byte-parity relations
(16/16 parity-clean at curation time).

Regeneration: `python scripts/curate_test_course.py stage
scripts/test_course_manifest.json <this repo> --src python=<PythonCourses>/slides
--src cpp=<CppCourses>/slides` (then `verify` with the same arguments).

[PythonCourses]: https://github.com/hoelzl/PythonCourses
[CppCourses]: https://github.com/hoelzl/CppCourses
