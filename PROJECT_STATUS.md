# DedDrop — Current Project Status

**Snapshot date:** 31 December 2026  
**Repository:** `Da-Rookie/Art-Creative`  
**Current cleanup workspace:** `codex`  
**Next-agent target:** `main`, after owner-reviewed PR integration

> This is a current-state index, not a gate approval or production-readiness claim. Re-fetch Git refs and rerun checks before relying on this snapshot.

## 1. Git baseline

- `main` baseline: `85aa5a03ae353ae816b78e59a158a68b61d2b78a`
- `codex` at snapshot:  `93236e7397d5e84f1125d103c5e08fa4294a5be1`
- Compare result: `codex` is 18 commits ahead of `main`, 0 behind.
- `feat/engine-foundation` remains a historical branch; it is not the current cleanup workspace.
- Do not merge or delete branches as part of cleanup without a separately reviewed decision.

## 2. Product and runtime truth

- Product: Art Creative / DedDrop, continuous third-person 3D exploration.
- Required route: street → Bookstore V3 → secret bookshelf passage → Stair V3 → HQ V2 → reverse traversal.
- Visual direction: grounded, warm and realistic; Tropical Daylight default, golden-hour as a variant; no cyberpunk reinterpretation.
- HQ layout intent: 16 zones. Stair V3 source: 208 blockout components.
- Runtime presentation must remain honest: show admitted assets and existing structural shell as implemented. Do not fabricate missing Blender details or hide incomplete assets with ad-hoc meshes.
- The Bookstore GLB is classified as detail-only in the runtime manifest; the structural shell and collision layout are separate authorities. A visible floor is not proof that the native Blender asset is complete.

## 3. Asset authority

Primary live spatial source is `src/world/layout.ts`, coordinated with:
- `production/rooms/bookshop/design/bookstore-v3-layout-proposal.json`
- `production/rooms/passage/design/stair-v3-connected-blockout.json`
- `production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json`
- Bookstore dressing and HQ microdetail manifests referenced by `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`.

The refined 17 November Blender candidate has the strongest recorded provenance relationship to the 15 M4 review GLBs. This does not prove Form Gate approval. Preserve the six Blender sources/checkpoints and 15 review/runtime GLB pairs pending complete reference and provenance verification.

## 4. Gate status

| Area | Current truthful status |
|---|---|
| M2 connected blockout | Owner accepted for progression after the 20 October mobile walkthrough and specific fixes |
| M4 Form | Pending; current Blender scene, topology/material/UV/rig evidence and owner visual approval not established by this snapshot |
| M5 Runtime | Pending; current-HEAD browser visual review, complete forward/reverse traversal, device checks and performance evidence not established |
| M6 QA/release | Pending; regression, rights/provenance and release approval not established |

A historical test/build pass applies only to its recorded commit and environment. Do not carry it forward as a current pass.

## 5. Cleanup state

- Inventory baseline: 468 tracked tree entries at the synchronized starting point.
- Duplicate audit: 26 identical-blob groups, including 15 review/runtime GLB mirror pairs.
- No GLB or Blender source/checkpoint is approved for deletion.
- No deletion is justified by filename, age, extension, or lack of direct runtime import alone.
- Deletion candidates require path-by-path reference search across source, manifests, scripts, docs, workflows and provenance; record replacement and post-delete validation.
- The cleanup ledger remains the detailed evidence record: `production/REPOSITORY_CLEANUP_LEDGER.md`.

## 6. Required next sequence

1. Reconcile current branch references in active agent instructions and production handoffs; retain historical records with explicit supersession notes.
2. Build a reference map for scripts, GLBs, Blender scenes, manifests, tests and workflows.
3. Identify truly dead files; remove only proven-safe candidates in small batches.
4. Validate JSON, TypeScript, lint, unit tests, asset checks and production build in an actual checkout.
5. Run browser/E2E and Blender checks only when the required runtime/toolchain is genuinely available; report blockers without fabricating results.
6. Review the full diff and open a PR from `codex` to `main`. The next agent starts from `main` only after owner-reviewed integration.

## 7. Primary navigation

- [Agent handoff](./AGENT_HANDOFF.md)
- [Recovery plan](./PROJECT_RECOVERY_PLAN.md)
- [Cleanup ledger](./production/REPOSITORY_CLEANUP_LEDGER.md)
- [Active geometry authority](./production/M4_ACTIVE_GEOMETRY_AUTHORITY.json)
- [Blender production handoff](./production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md)
- [Runtime GLB adoption status](./production/M5_RUNTIME_GLB_ADOPTION_STATUS.md)
