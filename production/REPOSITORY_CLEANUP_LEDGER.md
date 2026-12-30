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
