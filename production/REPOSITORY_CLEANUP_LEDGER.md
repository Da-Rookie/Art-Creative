# DedDrop Repository Cleanup Ledger — Initial Audit

**Audit baseline:** `main` commit `85aa5a03ae353ae816b78e59a158a68b61d2b78a` (the synchronized starting point for `codex`)  
**Working branch:** `codex`  
**Date:** 31 December 2026  
**Status:** Inventory and evidence-based classification only. No production assets or historical evidence deleted.

## 1. Inventory snapshot

Recursive Git tree query completed without truncation: **468 entries**.

| Area | Entries |
|---|---:|
| production | 328 |
| src | 29 |
| public | 23 |
| tests | 20 |
| docs | 16 |
| scripts | 36 |
| .github | 4 |
| Root files/configuration | 12 |

Largest content families include 140 PNG files, 101 JSON files, 36 Markdown files, 33 Python scripts, 31 GLB files and 6 Blender files. The repository contains current runtime assets, editable production scenes, historical checkpoints, manifests, evidence, and source code. File extension or folder name alone is not a valid basis for deletion.

## 2. Confirmed exact-duplicate groups

The Git tree contains **26 groups of paths with identical Git blob SHA**. This proves byte identity, not that the paths are semantically interchangeable or safe to remove.

### 2.1 Runtime/review GLB mirrors — preserve both for now

There are **15 exact GLB mirror pairs**:
- Bookstore: low, medium, high
- Facade: low, medium, high
- HQ: low, medium, high
- Shelf: low, medium, high
- Stairs: low, medium, high

Each pair has one copy under `production/generated/m4-production/review/glb/` and one under `public/assets/deddrop/runtime/`. The Git blob hashes and sizes match exactly. The public copies are runtime assets; the review copies are part of the production/review package. Do not remove either until the review package's archival/provenance purpose and every manifest/reference are checked.

### 2.2 Other identical groups — candidates only, not approved deletions

| Group | Paths | Initial classification |
|---|---|---|
| Authoring receipt | `production/generated/m4-production/authoring-receipt.json`, `production/generated/m4-production/review/authoring-receipt.json` | Evidence mirror; preserve pending provenance/reference audit |
| Bookstore bookcase PNG | Six coordinate-named files under `production/rooms/bookshop/images/` | Identical visual bytes, but coordinate-named anchors may be referenced independently; preserve |
| Bookstore table PNG | `shop.table.11.5.png`, `shop.table.6.5.png` | Distinct anchor names; preserve pending reference audit |
| Bookstore/HQ/stair mask PNGs | Several OP-EXT/OP-SEC/OP-HQ coordinate/room copies | Identical raster bytes do not prove identical semantic role; preserve |
| Secret opening JSON/preview | `production/rooms/bookshop/masks/OP-SEC-01.*`, `production/rooms/passage/masks/OP-SEC-01.*` | Cross-room duplicate; preserve pending authority and reference audit |
| HQ opening JSON/preview | `production/rooms/deddrop-hq/masks/OP-HQ-01.*`, `production/rooms/passage/masks/OP-HQ-01.*` | Cross-room duplicate; preserve pending authority and reference audit |
| HQ desk PNG | Six coordinate-named files under `production/rooms/deddrop-hq/images/` | Identical visual bytes, distinct anchors possible; preserve |
| HQ server PNG | Four coordinate-named files under `production/rooms/deddrop-hq/images/` | Identical visual bytes, distinct anchors possible; preserve |

## 3. Initial source-of-truth and documentation findings

1. `AGENT_HANDOFF.md` now states that this assistant performs the audit and cleanup on `codex`, prepares a reviewable PR into `main`, and that the next agent should start from `main` after owner-approved integration.
2. `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` now identifies `codex` as the current working branch. This is a temporary execution-branch value; before PR completion it must be reconciled with the final `main` handoff policy.
3. `docs/IMPLEMENTATION_HANDOFF.md` and `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` still contain historical statements naming `feat/engine-foundation` as the only/current working branch. These are stale as present-tense instructions and should be amended with clear supersession notes, not silently rewritten as if they were historically accurate.
4. `docs/README.md` and `docs/DOCUMENTATION_AUDIT.md` contain old documentation publication/approval statuses. They require a line-by-line current-state reconciliation before editing.
5. `production/M4_EXECUTION_STATUS.md`, `production/M4_M6_EXECUTION.md` and `production/M5_RUNTIME_GLB_ADOPTION_STATUS.md` are dated checkpoint/journal records. They should retain historical observations; add a current status index or supersession note rather than overwriting the recorded facts.
6. `production/M5_RUNTIME_GLB_ADOPTION_STATUS.md` records both successful earlier build/integrity evidence and explicit unrun tests/browser/device checks. Those boundaries must remain visible.
7. `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` and `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` identify active source files and explicitly prohibit using historical room-layout snapshots and the retired standalone Blender CLI as current production authority.

## 4. Preservation list — do not delete in cleanup pass

- `public/assets/brand/deddrop/deddrop-logo-original.jpeg` and its locked SHA-256 provenance.
- All 15 runtime GLBs under `public/assets/deddrop/runtime/`.
- Matching review GLBs until review/archive retention is formally resolved.
- Native Blender files, including the recovery scene and named checkpoints.
- `authoring-receipt.json`, source-preflight and other hash/geometry receipts.
- Owner approvals and decision records.
- Active geometry manifests, dressing/microdetail manifests and current source code.
- Existing M4/M5 evidence, renders and dated execution journals.
- Package manifests, lockfile, test suites and workflow definitions.

## 5. Next audit tasks

- [ ] Search all 26 duplicate groups across source, manifests, scripts, docs, workflows and external path conventions.
- [ ] Build a complete reference graph for all 31 GLBs and 6 Blender files.
- [ ] Check Git LFS pointers and binary provenance (none should be assumed absent based on filename alone).
- [ ] Reconcile all stale branch names and present-tense instructions.
- [ ] Reconcile current gate status against exact latest commit evidence; do not infer PASS from old checkpoints.
- [ ] Audit every script for active callers, CI use, documented command use and retired CLI behavior.
- [ ] Audit all docs for conflicting product direction, duplicate instructions and outdated statuses.
- [ ] Propose moves/deletions only with a path-by-path justification and replacement mapping.
- [ ] Run typecheck, lint, tests, production build and browser E2E on the final candidate when an execution environment is available.

## 6. Deletion authorization rule

This ledger is not permission to delete anything. A candidate becomes eligible only after all references and unique provenance are accounted for, a deterministic replacement or archive destination is identified, and the resulting diff can be validated. No gate, approval, receipt, or historical finding may be changed merely to make the project appear complete.


## Follow-up audit — 31 December 2026

### Blender native lineage: six tracked files

The recursive tree at the audited `codex` HEAD contains exactly six `.blend` files:

| File | Current classification | Evidence / limitation |
|---|---|---|
| `production/generated/m2-pair/deddrop-M2-V3-CONNECTED-BLOCKOUT.blend` | Historical connected blockout baseline | Separate M2-era source; not the detailed M4 candidate. |
| `production/generated/m4-production/checkpoints/4894bca-original.blend` | Immutable recovery checkpoint | Historical source snapshot referenced by the execution journal. |
| `production/generated/m4-production/checkpoints/ab97b2c-command.blend` | Immutable recovery checkpoint | Historical continuation checkpoint; preserve pending exact receipt mapping. |
| `production/generated/m4-production/deddrop-M4-high-fidelity-review.blend` | M4 baseline/corrected candidate | The 17 Nov refined manifest records SHA-256 `90ba7675…219dced2` for the baseline file. |
| `production/generated/m4-production/deddrop-M4-high-fidelity-review-refined-20261117.blend` | Refined immutable working candidate | Manifest records SHA-256 `4158c2d5…79d14b14`; scoped native audit and 15 GLB exports cite this hash. |
| `production/generated/m4-production/recovery/a12af55-native.blend` | Raw recovery checkpoint | Manifest and recovery receipt record SHA-256 `a12af55f…96da70a8`; not the refined export source. |

The refined candidate is the strongest documented source for the existing 15 M4 review GLBs because the GLB receipt records its exact native SHA-256. This is provenance evidence, **not proof that the candidate currently passes Form Gate**. The raw recovery file is a separate checkpoint and must not be substituted without rebasing dependencies and producing a new receipt.

### Runtime GLB lineage

The tree contains 31 GLBs: 15 M4 review exports, 15 public runtime copies, and one earlier M2 connected-blockout review export. The 15 review/runtime tier pairs have matching Git blobs in the initial duplicate audit. The runtime manifest identifies the review file as each public asset's source and records the native source hash. Preserve both locations for now: review provenance and public serving are distinct roles.

The GLB receipt describes the exports as `FORM_REVIEW_ONLY_NOT_RUNTIME_REPLACEMENT`; the later public runtime manifest describes the same source assets as `OWNER_APPROVED_FOR_RUNTIME_VISUAL_REVIEW`. These statements are not necessarily contradictory: one describes the export's original M4 purpose, the other its later owner-authorized use for runtime visual review. Neither means final Form or Runtime Gate approval.

### Active authority conflict

`production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` now correctly records the temporary execution branch `codex`, but its `workFirstRun` commands still instruct a checkout of `feat/engine-foundation`. The M4 handoff also says that branch is the only working branch. Those are stale operational instructions for this transition and must be corrected or clearly marked historical before the next agent handoff. The geometry authority itself remains `src/world/layout.ts` plus the listed V3/V2 manifests; do not change geometry based on this branch-name cleanup.

### Cleanup decision

**No Blender or GLB files are approved for deletion.** Current evidence supports provenance roles for the refined native, raw recovery checkpoint, review GLBs and runtime GLBs. The remaining checkpoints and M2 export require exact reference/receipt mapping before any deletion or relocation can be considered.

## Follow-up clarification — cleanup intent and runtime honesty (31 December 2026)

The cleanup objective is a smaller, clearer repository and an honest runtime presentation, not visual completion at any cost.

### Runtime presentation rule
- Render the currently admitted GLB assets and the already-defined structural shell as they are; do not invent missing Blender geometry or add decorative/cover meshes to hide absent details.
- If an asset is absent or incomplete, preserve that visible/in-game limitation for owner review and record the gap.
- Keep collision authority separate from visual geometry. `World.tsx` creates Rapier colliders from `worldBoxes`; `StructuralShell.tsx` renders the visible shell selected from the same layout. This is an intentional split in the current code, not evidence by itself that the Bookstore floor is correct or incorrect.
- Bookstore floor is currently defined in `src/world/layout.ts` as `shop.floor`, with top at Y=0 and thickness 0.2 m. The Bookstore GLB is explicitly classified as detail-only in `public/assets/deddrop/runtime/manifest.json`. Any change to this arrangement requires a demonstrated mismatch, not a speculative patch.

### File cleanup rule
- Remove files only when the audit proves they are unused, redundant in function, and have no unique production/provenance/evidence value.
- Exact byte duplicates are candidates, not automatic deletions. A path may be referenced by scripts, manifests, Blender authoring receipts, owner-review packages, historical evidence, or external workflows.
- Preserve active runtime assets and their source/provenance records. For duplicate review/runtime GLBs, preserve both copies until the review package's archival role is formally retired and the manifests/scripts are updated consistently.
- For each deletion, record: exact path, evidence of no references, why its role is superseded, replacement path (if any), and validation performed after deletion.
- Do not delete native Blender checkpoints, review renders, gate evidence, receipts, or historical journals merely because they are old or not imported by the web runtime.

### Current status
No file deletion has yet been made in this cleanup pass. The repository contains candidates requiring reference-graph verification; deleting them before that check would risk removing the only editable source, audit trail, or recovery point. The next pass is to classify files path-by-path, then remove only proven dead files and validate the resulting tree.


## Follow-up execution — transition documentation consolidation (31 December 2026)

### Confirmed changes on `codex`

- Added `PROJECT_STATUS.md` as a concise current-state index for branch state, product invariants, asset authority, gate truth, cleanup status and next actions.
- Updated the root `README.md` so the current status index is the first navigation item.
- Updated `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` so its `workFirstRun` sequence explicitly checks out and fast-forwards the current temporary `codex` workspace before running source checks. The next agent remains directed to `main` after reviewed integration.
- Updated the top-level transition notice in `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md`; removed the inaccurate repository visibility label and clarified that historical branch commands later in that document are not current checkout instructions.

### Cleanup decisions from this pass

- No binary asset or source file was deleted. The duplicate groups remain unapproved for deletion because path-level references and provenance roles have not all been resolved.
- No production gate status was changed. M4 Form, M5 Runtime and M6 QA remain pending based on the evidence currently available.
- No local checkout or project execution environment was available in this pass. Therefore `npm ci`, typecheck, lint, unit tests, build, Playwright/browser E2E and Blender execution were **not run** against the resulting HEAD. Do not infer their status from earlier commits.

### Remaining cleanup work

1. Reconcile the remaining current-instruction conflicts in `AGENTS.md`, `docs/README.md`, and other operational handoffs without rewriting historical records.
2. Trace all scripts against package scripts, source imports, CI workflows, documentation commands and production receipts before classifying any as unused.
3. Complete path-level reference mapping for all GLB/Blend files and duplicate groups.
4. Only then remove genuinely dead text/config/script files in small, reviewable batches. No current binary deletion is justified.
5. Validate the final candidate in a real checkout and prepare a PR to `main`; no merge has been performed.


## CI branch-alignment correction — 31 December 2026

- Updated `.github/workflows/validate.yml` push triggers from the retired `feat/engine-foundation` branch to `main` and the temporary cleanup branch `codex`.
- Preserved the existing validation job commands and workflow-dispatch trigger; no test logic or gate criteria were changed.
- The workflow file was fetched again after the commit and verified to contain both intended branch names.
- This edit does not prove CI passed. A workflow run must execute against the new HEAD before reporting any validation result.


## Local IDE handoff consolidation — 31 December 2026

### Owner requirement

The project must be usable by an agent opening the project folder directly in an IDE. The local files are the working context. Current instructions must not direct an agent to a hosted repository, account, remote, branch, pull request, or synchronization command. Local Git is optional and must not be used for synchronization.

### Files updated for the local-first workflow

- Added `LOCAL_WORKSPACE.md` as the mandatory local operating contract.
- Updated root `README.md` to make the local workspace guide the first navigation item.
- Updated `AGENTS.md` to remove active branch/PR workflow and make the opened folder the working context.
- Replaced `AGENT_HANDOFF.md` with a file-first handoff contract.
- Rewrote `PROJECT_RECOVERY_PLAN.md` around local IDE continuation.
- Rewrote `PROJECT_STATUS.md` without active branch/PR state.
- Updated `docs/README.md` governance metadata and current override; older publication details remain historical context.
- Updated `docs/IMPLEMENTATION_HANDOFF.md` to mark old branch workflow as historical and make local file changes the active workflow.
- Added historical-evidence notices to `docs/DOCUMENTATION_AUDIT.md` and `production/M5_RUNTIME_GLB_ADOPTION_STATUS.md`.
- Removed repository/branch identity and remote synchronization commands from `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`; its first-run sequence now uses local commands.
- Updated `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` to start from the opened local folder.

### Verification performed

- Re-fetched all 12 active entry/handoff/authority files after the edits.
- Confirmed the active geometry authority remains valid JSON.
- Searched the active files for direct remote synchronization commands and hosted repository URLs. Remaining branch/hosted-service mentions are explicit historical notices or prohibitions, not active instructions.
- No production asset, Blender source, GLB, receipt, manifest, gate evidence, or historical journal was deleted.
- No local IDE runtime, Node/npm install, TypeScript/lint/test/build, browser, or Blender execution was performed as part of this documentation-only pass.

### Important transfer limitation

These edits update the current cleanup working copy. They do not automatically alter an already-open local IDE folder. The owner must ensure the updated local-first documentation files are present in the folder handed to the next agent. The next agent must not be instructed to retrieve them from a hosted repository; if the files are not present locally, report the missing paths and wait for the owner to provide the intended local project snapshot.


## Executable-surface audit — 31 December 2026

### Findings and correction

- Inspected the root project tree, package scripts, TypeScript configuration, Vite configuration, Playwright configuration, runtime asset verifier, brand verifier, M4 source-authority verifier, production smoke script and validation workflows.
- Found a stale branch assertion in `scripts/verify-m4-source-authority.mjs`: it required `authority.branch === "feat/engine-foundation"` even though the active authority JSON had intentionally removed branch identity and declared `localWorkspaceOnly: true`.
- Replaced the branch assertion with explicit checks for `localWorkspaceOnly === true` and the local-workspace authority warning. This aligns the executable preflight with the local IDE policy.
- Confirmed `package.json` and the root lockfile package metadata agree on the declared dependency versions and Node engine floor by inspection of their root declarations.
- Confirmed the available package scripts map to existing script entry points in the inspected tree. The E2E and production smoke scripts require a locally available Playwright browser; the smoke script also supports `BROWSER_EXECUTABLE_PATH`.

### Verification boundary

- The verifier source was updated, but it has **not** been executed in a local IDE checkout during this pass.
- No npm install, typecheck, lint, unit test, build, browser E2E, production smoke, Python test, or Blender process was run.
- This is a source-level consistency correction, not a claim that M4 Form, M5 Runtime, or M6 QA passed.
- No production assets, Blender files, GLBs, manifests, receipts, or historical evidence were deleted.
- The connected cleanup working copy is not the user's local IDE folder; these edits still require an explicit transfer into the intended local project snapshot before a local agent can use them.
