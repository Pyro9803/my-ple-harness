# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`pleh` is a harness (WebSocket server) entered in the Kaggle / ple-bench competition "Physical Engineering's Last
Exam". The evaluator connects once per task. The harness then drives `google-cloud/gemini-3.8-flash` through the
task, using `exec`/`read_file`/`write_file` requests that run inside the task container. The goal is the highest
score on the 56 **hidden** test tasks. The 29 public dev tasks are only a measuring stick: never tune for one of them.

The kit, the dev-set runner and the docs live in the sibling checkout `../ple` (`docs/rules.md`, `docs/protocol.md`,
`kit/README.md`).

## Commands

```bash
# tests (no network; needs the pinned requirements importable); .github/workflows/tests.yml runs it on push and PR
uv run --with pytest --with-requirements requirements.txt python -m pytest -q tests
# one test
uv run --with pytest --with-requirements requirements.txt python -m pytest -q tests/test_core.py::test_verdict

# full entry check: builds the bundle, tests the model, runs a smoke task and an MCP task (needs Docker + the proxy)
cd ../ple && set -a && . ./local.env && set +a && uv run python -m kit check ../my-ple-harness

# a 3-task dev round on code-graded tasks (seismic-diaphragm-shear, data-hall-device-takeoff,
# heat-rejection-life-cycle-cost); one attempt, no export to artifacts/; appends rows to EXPERIMENTS.md
scripts/dev3.sh "<label>"          # TASKS=id,id overrides the set; PLE_DIR overrides ../ple
python3 scripts/summarize.py ../ple/runs/<run> <label>   # re-summarise an existing run
python3 scripts/calibrate.py [../ple/runs]   # every trial's audits against its grader: was a verifier PASS right?
python3 scripts/trace_events.py [../ple/runs]   # the trace of every trial, as agent/events.jsonl (dev3.sh runs it)
uv run --with duckdb python scripts/trace_events.py --sql "select phase, sum(seconds) from calls group by all"
scripts/view_all.sh [port]         # one Harbor viewer (default :8090) over every run, via symlinks in ../ple/runs/_all
python3 scripts/dashboard.py       # :8091 table of every trial, newest first: status, last phase, score, cost
                                   # (live calls from the egress proxy log; live spend and tokens from
                                   # /tmp/pleh-usage.json, which agent.run rewrites after every call in its
                                   # serve container; the evaluator itself stores logs only at the end)
                                   # click a task: /trial lists captured deliverables (zip members too) and renders
                                   # DXF/IFC/STL/OBJ/GLB with three.js (scripts/viewer.html, libraries from CDN)
                                   # --h2 ../harness2 (the default) adds its ple rollouts, OpenCode with no pleh
                                   # (scripts/h2_trials.py): rel h2/<run id>, live from opencode_session.jsonl
```

Evidence for other agents lives on the orphan branch `evidence` (a git worktree at `$EVIDENCE_DIR`, default
`../my-ple-harness-evidence`): `INDEX.md` has one row per trial, `runs/<run-id>/run.json` the run's label, sha, env
and outcomes, and `runs/<run-id>/<task>.md` a clipped digest (outcome, grader, harness timeline, last verifier
report, notes, deliverables, final message, local source paths). Without a checkout: `git fetch origin evidence &&
git show origin/evidence:INDEX.md`. `scripts/dev3.sh` runs `scripts/evidence.py --push <run>` after each round:
it commits, merges what other machines pushed (run folders never overlap; `INDEX.md` is rebuilt) and pushes.
`scripts/evidence.py --all --push` rebuilds every local run (byte-identical on the same inputs, secrets redacted).
Read the evidence before changing the harness, and diagnose mechanisms, never one task.

The model proxy (`MODEL_PROXY_URL=http://localhost:4000`, from `../ple/local.env`) must be up. Local runs bill the
user's GCP project.

## Architecture

`serve.py` puts the repo root on `sys.path` and calls `taskbridge.run(pleh.phases.orchestrator.solve)`. `taskbridge.py`
is the kit's protocol library, copied verbatim: do not edit it.

`pleh/` is grouped by what each part does around the model; each package's `__init__.py` says what belongs in it:
`context/` what enters the context (prompt files, state-file paths), `tools/` what the model can call (toolbox, document
extraction, helper scripts for the task container), `loop/` what runs around every model call (agent loop, budget,
events, live telemetry, symptoms), `phases/` when a fresh conversation starts and with which role (orchestrator,
verdict).

```mermaid
flowchart TD
    E[Evaluator] -- task over WebSocket --> S[serve.py / taskbridge]
    S --> O[orchestrator.Run.solve]
    O --> OR[ORIENT<br/>until 90% time left]
    OR --> B[BUILD<br/>until 80% left<br/>or 35% of a money cap]
    B --> M{deliverables<br/>missing?}
    M -- yes --> B2[BUILD again<br/>missing files first]
    M -- no --> V
    B2 --> V[VERIFY<br/>independent recompute]
    V --> SN[snapshot deliverables when this audit ranks<br/>best so far, PASS or not: tar to /tmp/harness/best]
    SN -- "VERDICT: FAIL" --> F[FIX step]
    SN -- "VERDICT: PASS" --> OP[OPTIMIZE step<br/>max 3 rounds]
    F --> V
    OP --> V
    V -. "10% time left, no room for a full verify,<br/>money soft cap, or 8 rounds" .-> FC{unchecked work<br/>after a snapshot?}
    FC -- yes --> FV[final VERIFY]
    FV -- worse than the snapshot --> RS[restore snapshot]
    FV -- as good or better --> MS
    FC -- no --> MS
    RS --> MS{deliverables<br/>still missing?}
    MS -- yes --> RE[RESCUE builder<br/>past the money soft cap]
    RE --> R[REPORT<br/>writes final_message]
    MS -- no --> R
    R --> E
```

Each role is a **fresh conversation**: system prompt from `pleh/context/roles/<role>.md` (after `common.md`) plus
the task; mid-step messages are `pleh/context/followups/*.md`. `pleh/context/prompts.py` reads them and fills in the
state-file paths (`{HARD_FILE}`, from `paths.py`); lowercase fields (`{workdir}`, `{report}`) are filled where sent. State moves between
roles only through files in the task container. Keep scratch work out of the deliverable folders, because some tasks
grade whole output directories.

- `/tmp/harness/notes.md`: written by ORIENT. Sections: Deliverables, Grading, Requirements (R1..., HARD flags),
  Method, Objective, Plan and Status. Builders update Status. The verifier never sees the notes: it gets the task,
  the deliverable paths and the HARD list, and the file is moved aside during its audit, so it reads the documents
  itself instead of repeating a misreading.
  A matrix line, and a register row built from it, is one requirement from one source: one document, the one clause,
  table, note or key, and the value stated there; values taken from data files, drawing notes, schedules and
  as-built records count as requirements. Graders match a row on document, clause and value: in
  `pleh-20261207-212409` the row `DAP-2 | 2, 3, 4, 5, 6 | protocol applied` matched none of three DAP-2
  requirements, and of 18 missing requirements only 1 was a sentence `normative.py` lists.
- `/tmp/harness/handover.md`: a builder's state when it hands over. `Run.notes()` appends it to the notes, which
  builders only edit in `## Status` (a handover once overwrote 21 KB of requirements with 6 KB of status). Past
  `NOTES_CHARS` (200k, head and tail kept) it logs `SYMPTOM notes_clipped`: the cut middle holds the Requirements.
- `/tmp/harness/deliverables.txt`: one final file path per line. Used for the missing-file check, the snapshot and
  the restore (the snapshot also holds the notes, the handover, `hard.txt` and the scripts under `build/`, so a restored version
  comes back with the notes and the build that describe it). Every harness command that reads it goes through `orchestrator.on_list`, which strips CRLF line
  ends in place first (a `\r` in every path made files on disk count as missing).
- `/tmp/harness/hard.txt` (`prompts.HARD_FILE`): the authoritative HARD list, one `R<n> | quantity | limit with
  units` line per HARD requirement. ORIENT writes it with the Requirements matrix; a builder that finds another HARD
  requirement adds it to both. Free-form notes kept losing the HARD flag (no `HARD` word, HARD on a continuation line).
  A wrap-up allows no tool call, so an orient cut short with no `R<n>` line there gets one more turn in the same
  conversation (`prompts.HARD_LIST`, at most `HARD_LIST_LEN` of the time) that only writes it: three audits of
  `pleh-20261208-072547` ran with an empty list, the HARD flags sitting under `## Grading` with the task's own ids.
- `/tmp/harness/bin/`: the harness's helper scripts (`pleh/tools/helpers/`), copied in at the start. `normative.py` lists
  every sentence in the documents that requires, limits or forbids something, with document, page and clause, short
  documents first (orient reads it into the Requirements matrix, the verifier into its own list); it misses
  requirements stated without such wording. `conform.py` compares the deliverables with the templates the task
  supplied (sheets and header rows, JSON keys with `<placeholder>` keys as wildcards, DXF layers, Markdown headings
  matched by section number, CSV headers, an archive wrapped in one folder); `Run.verify` runs it and hands the
  output to the verifier. Both need only python3, openpyxl, ezdxf and pdftotext, which the task images have.
- `/tmp/harness/build/`: the builder's single build script, which regenerates every deliverable from one run.
- `/tmp/harness/verify/`: the verifier's own scripts and unpacked copies.

These files vanish with the container, so `Run.trace` logs the notes, the handover, the deliverable list with sizes and
a listing of the scratch files before the report (or on a crash), and every verifier report is logged whole. Read them
in the trial's `agent/my-ple-harness.txt` (`=== notes (1/2) ===` sections).

Each step starts with a `phase <name>: <spend, tokens, elapsed>` line. Known signs of trouble are logged as
`SYMPTOM <code> [<phase>]: <detail>` (codes and meanings in `pleh/loop/symptoms.py`), with a `symptoms:` summary before
`done:`; `scripts/summarize.py` adds the codes to the EXPERIMENTS.md status cell and the dashboard shows them as red
pills. Start a diagnosis with `grep -E 'phase|SYMPTOM'` on the log. With `STOP_ON_SYMPTOMS=1` (dev only, remove
before the artifacts run) a stop symptom (`nothing_built`, `model_broken`) ends the task at once: the 4B local run
spent 60 more minutes after its build steps had produced nothing.

```mermaid
sequenceDiagram
    participant O as orchestrator
    participant A as agent.run
    participant L as model (Chat Completions)
    participant T as Toolbox
    participant C as task container
    O->>A: messages, until (seconds-left threshold)
    loop until the model answers without tools
        A->>L: chat.completions.create (effort high)
        L-->>A: reply + usage
        A->>A: Budget.add (cost); session.usage
        A->>T: tool calls
        T->>C: exec / read_file / write_file / MCP
        C-->>T: output (clipped to 20k chars)
        T-->>A: tool results (+ minutes / $ left)
    end
    Note over A: time < until or $ >= 85% cap: WRAP_UP (tool_choice none)<br/>prompt > HANDOVER_TOKENS (builders only): save state to handover.md, reason "handover"
    A-->>O: (text, reason)
```

Things that span files:

- **Time.** `Budget.at(share)` turns a share of the total time into a seconds-left threshold. `orchestrator.step_until`
  caps each verify step at 10% and each fix/optimize step at 12% of the total, never past `STOP_WORK` (10%).
  `time_for` refuses a step that would get under `MIN_STEP_SEC`; `verify_room` refuses a verify that would get under
  half a verify step, because a verify cut short always counts as FAIL. A fix or optimize step ends by
  `fix_until`, with a full verify step and the report still ahead, and does not start when that leaves it under
  `MIN_STEP_SEC`: unaudited work is never handed in (pleh-20261208-145929 began fix 7 with 1754 s left; its final
  check got 561 s, was cut short, and the fix was discarded).
- **Stalls.** Each model call gives up after `CALL_TIMEOUT_SEC` (600 s, 1200 s at max effort) and `agent.run` retries
  it after a `model call timed out after <n> s; again` line (in a wrap-up it returns instead); v2 lost 30-90 min per task to calls that hung 30 min with no byte.
- **Effort.** `Ctx.effort` starts at `EFFORT`. A reply cut at the output cap with no text and no tool call (it spent
  the cap on reasoning) lowers it one step for the rest of the task (`LOWER_EFFORT`: max or xhigh to high, then
  medium, then low) and gets `LOST` instead of "continue where it stopped", since nothing of it was kept. Thirteen
  such replies at max effort left every builder step of one task with nothing on disk.
- **Money.** `COST_CAP_USD` comes from `submission.yaml` `env:`. `eval/run.py --env-file` does not reach the serve
  container. Prices are in `pleh/loop/budget.py`; an unknown model is priced at the pro tier. **Remove `COST_CAP_USD`
  before the final dev-set run that produces `artifacts/`**: the contest's models are sponsored and only the 6-hour
  limit applies there. `tests/test_submission.py` fails while a local-model setting (`STOP_ON_SYMPTOMS`,
  `REASONING_EFFORT`, `MAX_OUTPUT_TOKENS`, `HANDOVER_TOKENS`, `CALL_TIMEOUT_SEC`, `TIME_LIMIT_SEC`) is in `env:` and
  `model_api` is not a free `openai-compatible/` one.
- **Metered.** A model behind a local URL counts as free; its name never does (a `name:tag` model is priced like any
  other). `MODEL_METERED=1` (submission.yaml `env:` only, like
  `COST_CAP_USD`) prices it anyway, for a metered remote model behind a local proxy. `Budget` and the dashboard both
  read it from there. `scripts/opencode_go_proxy.py` is such a proxy (dev only): it adds the `x-opencode-session`
  header OpenCode Go needs, reads `OPENCODE_API_KEY`, and binds the docker bridge, `172.17.0.1:11435`.
- **Trace.** `ctx.event(name, **fields)` (`pleh/loop/events.py`) logs one `EVENT {json}` line with `seq`, `t` (seconds
  since the task started) and `phase`: `run_start`, `phase_start`, `call` (one per model reply: seconds, tokens,
  tools called, the first 800 characters it said), `call_failed`, `step_end`, `orient_end`, `audit_start` (HARD ids,
  `hard.txt`, a checksum per deliverable), `audit` (verdict, what the verifier said, broken lines, gaps, rank),
  `snapshot`, `restore`, `symptom`, `run_end`. They ride in the log because that is all the evaluator keeps of a
  run. `scripts/trace_events.py` writes them to `agent/events.jsonl` per trial and queries them with DuckDB (table
  `events`; views `calls`, `phases`, `audits`, `symptoms`); `dev3.sh` runs it with `--require`, which fails on a
  trial that logged none. An event never raises and never exceeds the 20k log cut. Runs before this have no events.
- **Live telemetry.** `orchestrator` wraps the session in `pleh/loop/live.LiveSession`, which appends one JSON line per
  log, usage, exec, read and write to `LIVE_FILE` (`/tmp/pleh-live.jsonl` in the serve container) for the dashboard.
  It must never raise: a failed write is ignored and a bad argument still reaches taskbridge, which returns the error.
- **Rescue.** A missing deliverable scores zero (v3 lost two tasks this way at the $2 cap). Before the report,
  missing files get one builder step that may spend the money between the soft and the hard cap.
- **Dev time limit.** `TIME_LIMIT_SEC` (submission.yaml `env:`, dev only) shortens the run; phase shares stay.
- **Handover.** `agent.run` returns `reason="handover"` once the prompt grows past 250k tokens. `Run.work` then
  restarts the builder with `CONTINUE` + the notes.
- **Context full.** A reply cut by a full window, or a call refused with a context-length error (400, 413 or 422),
  first cuts old tool results (`shorten`). With nothing left to cut it logs `SYMPTOM context_full` and the step hands
  over (a builder past its first prompt) or wraps up, never `model_broken`: that STOP code once ended tasks whose
  only problem was a long conversation.
- **Verdict.** Only an explicit last `VERDICT: PASS|FAIL` line counts (`pleh/phases/verdict.py`). An empty or unclear
  report is FAIL. The harness then overrides a PASS to FAIL when a
  deliverable is missing, or when the verifier's `## HARD checks` lines (`R<n> | quantity | value | limit |
  utilization | registered | script`) show a utilization above 1 or above `verdict.HARD_MARGIN` (0.95: a grader's
  re-analysis differs by a few percent, and builders are told to keep that margin; except 1.00 on a limit that
  starts with `exact`; only the number the cell starts
  with counts, or `not met` anywhere, or `broken` / `fail` / `exceed` at the start: digits in prose such as `met (25
  of 25)` broke eight met lines of `pleh-20261208-190743`; a cell that starts with neither a number nor `met` is a
  gap), a value with fewer members holding than checked (`12 of 17 hold`, whatever the utilization says), an unregistered requirement (`registered` starts with the word `no` or `not`;
  `none` and `n/a` pass), or an incomplete
  audit: a HARD id with no line, a requirement on each member of a set (`each`, `every` or `all` in its quantity)
  whose value gives no member count (`k of N`, `N checked, k hold`, `N checked ... 0 mismatches`; a total passed "a
  strut across each opening" with one opening bare), a line with members left unchecked (`unresolved`, `could not be
  resolved`, `not verified`, `spot check`; the gap names how many, from the number next to those words), no
  `## Reported values` section, or no fresh script of the verifier's own under `verify/` (one that
  reads `build/` does not count). The HARD ids come from `hard.txt`; with no `R<n>` line there,
  `verdict.hard_ids` falls back to the notes' Requirements section (any heading level, subheadings included; `hard`
  in any case, not `non-hard`, `not hard` or `soft`; a continuation line counts for the R item above it; a hard
  subheading or label line such as `Hard ones:` flags the R items under it; `## Status` never counts). The verifier
  gets the ids under `## HARD requirements the audit must cover`. An incomplete audit first gets one `AUDIT_GAPS` follow-up in the same
  conversation. A round's snapshot rank is (deliverable missing, issues, verdict != PASS), where issues sums `verdict.weight`
  over the broken and gap lines: one per line, except the unchecked-members gap, which counts each unchecked
  member: in `pleh-20261208-190743` verify 6 left 10 of 17 counts unchecked,
  ranked best on 3 lines and was restored over fix 7, which had fixed two real defects. A `## Reported values` line (`quantity | where | reported | own value | difference % |
  tolerance %`, read by `verdict.reported_issues`; every line, subheadings included; a line that restates the same reported
  value replaces the earlier one) whose difference is above its tolerance (the task's, 5% when
  it states none) also overrides a PASS and counts as a broken HARD limit in the snapshot rank: both graders of
  `pleh-20261208-012349` failed hard families on reported values that a PASS round had not compared. v2's verifier passed a limit it never recomputed (wind: 0.549 in reported, 0.594 graded). The
  verifier is read-only: `Run.verify` compares sha256 sums of the listed deliverables and `build/` before and after
  it and logs a change as `SYMPTOM verifier_edited` (its verdict stands: a verifier that re-runs the build rewrites
  zips with new timestamps, and a forced FAIL would block every PASS).
- **First build.** It ends at 80% of the time left or once it has spent 35% of a money cap (`BUILD_SPEND`) on top of
  what orient spent, whichever comes first, so a missing deliverable gets its own build step: 4 of 4 first builds in
  v2/v3 ended with none on disk although the prompt asked for an early version. Halfway to either bound, if nothing
  listed is on disk, `agent.run`'s checkpoint adds `WRITE_NOW` to the same conversation, once. A listed file that was
  already on disk when orient ended (`Run.mark_start`: a stub the task supplied) counts as missing until its sha256
  changes, in `missing()` and so in `built()`, the verify, the rescue and `nothing_built`: a supplied one-IfcSite
  `model.ifc` once read as built and was graded as it was.
- **Documents.** `read_file` gives the model the text of a PDF, XLSX or DOCX (`documents.as_text`, with pypdf, openpyxl
  and python-docx installed in the serve container), not its bytes. The 4B local run read garbled XLSX bytes and
  decided the inputs were unreadable, although the task container had openpyxl and pdftotext. `cryptography` is
  installed for AES-encrypted PDFs (published standards often are); without it pypdf raised and the model got bytes.
- **CAD and BIM.** `read_file` on a DXF or IFC (`documents._dxf_text`, `documents._ifc_text`, with ezdxf and ifcopenshell in
  the serve container) gives tables: layers, block inserts per layer with points and attributes (and blocks nested in
  blocks), text, dimensions and geometry; IFC products with storey, position and property sets. In
  pleh-20261208-004656 agents crashed parsing both by hand. `as_text` is cached, since paging a result re-reads it.
- **Images.** `read_file` on a PNG, JPEG or WebP (`documents.image_type`, by magic bytes) queues it on `Toolbox.shown`;
  `agent.run` attaches the turn's images as one user message of `image_url` data URLs after the tool results (a tool
  message must follow its call). Only the newest `MAX_IMAGES` (8) stay in the conversation (`prune_images`); one over
  `MAX_IMAGE_BYTES` (4 MB) gets an error asking for a scaled or cropped copy. A 400 on a request that holds images
  drops them all and sets `Toolbox.images = False`: text only from then on. A TIFF or a PDF page with no text layer
  comes back as an instruction to render it to PNG and read that. Before this the model got PNG bytes as text and
  rebuilt a data hall from pixel statistics: 8 rack rows and 4 CRAH instead of 6 and 22.
- **Gemini quirks.** Assistant turns are sent back exactly as `model_dump(exclude_none=True)` returned them, because
  Gemini rejects tool calls without their thought signature. Gemini refuses `reasoning_effort="max"`. Claude models
  get `cache_control` marks (`agent.marked`).

## Competition rules that constrain code changes

- No task-specific branching and no hard-coded answers. Prompts stay generic across mechanical, civil, electrical
  and structural tasks, and across `checks`, `checks-judge` and `rubric` grading.
- The harness must never read graders, reference files or its own `artifacts/`. Its only network access is the
  model endpoint, through the egress proxy.
- `artifacts/` must come from `eval/run.py` on this exact harness and `model_api`.
- Scoring for checks tasks is `0.4·p + 0.6·G·O'`. `G` is 0 when any hard constraint fails, so feasibility comes
  before optimising. Where a task grades through a register, a met constraint only counts if it is registered.
- The baseline and every dev round are logged in `EXPERIMENTS.md`. Compare score **and** cost before you keep a
  change.
