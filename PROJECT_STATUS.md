# DedDrop — Current Project Status

**Snapshot date:** 31 December 2026  
**Working model:** standalone local IDE workspace  
**Status:** repository cleanup and handoff consolidation in progress

> This is a current-state index, not a gate approval or production-readiness claim. The opened project folder is the source of work. Do not access hosted repositories, remotes, branches, PRs, or perform synchronization.

## 1. Product and runtime truth

- Product: Art Creative / DedDrop, continuous third-person 3D exploration.
- Required route: street → Bookstore V3 → secret bookshelf passage → Stair V3 → HQ V2 → reverse traversal.
- Visual direction: grounded, warm and realistic; Tropical Daylight default, golden-hour as a variant; no cyberpunk reinterpretation.
- HQ layout intent: 16 zones. Stair V3 source: 208 blockout components.
- Runtime presentation must remain honest: show admitted assets and existing structural shell as implemented. Do not fabricate missing Blender details or hide incomplete assets with ad-hoc meshes.
- Bookstore GLB is classified as detail-only in the runtime manifest; structural shell and collision layout are separate authorities.

## 2. Asset authority

Primary live spatial source is `src/world/layout.ts`, coordinated with:
- `production/rooms/bookshop/design/bookstore-v3-layout-proposal.json`
- `production/rooms/passage/design/stair-v3-connected-blockout.json`
- `production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json`
- Bookstore dressing and HQ microdetail manifests referenced by `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`.

The refined 17 November Blender candidate has the strongest recorded provenance relationship to the 15 M4 review GLBs. This does not prove Form Gate approval. Preserve the six Blender sources/checkpoints and 15 review/runtime GLB pairs pending complete reference and provenance verification.

## 3. Gate status

| Area | Current truthful status |
|---|---|
| M2 connected blockout | Owner accepted for progression after the 20 October mobile walkthrough and specific fixes |
| M4 Form | Pending; current Blender scene, topology/material/UV/rig evidence and owner visual approval not established by this snapshot |
| M5 Runtime | Pending; current local browser visual review, complete forward/reverse traversal, device checks and performance evidence not established |
| M6 QA/release | Pending; regression, rights/provenance and release approval not established |

Historical test/build results apply only to their recorded source and environment. Do not carry them forward as current passes.

## 4. Cleanup state

- Inventory baseline: 468 tracked tree entries at the synchronized starting point; later snapshots may differ.
- Duplicate audit: 26 identical-blob groups, including 15 review/runtime GLB mirror pairs.
- No GLB or Blender source/checkpoint is approved for deletion.
- No deletion is justified by filename, age, extension, or lack of direct runtime import alone.
- Deletion candidates require path-by-path reference search across source, manifests, scripts, docs, workflows and provenance; record replacement and post-delete validation.
- Detailed evidence record: `production/REPOSITORY_CLEANUP_LEDGER.md`.

## 5. Local IDE operating rules

1. Open the project folder directly in the IDE.
2. Read `LOCAL_WORKSPACE.md`, `AGENTS.md`, and this file before editing.
3. Treat local files and manifests as the complete working context.
4. Do not access hosted repositories, remotes, branches, PRs, or perform Git synchronization.
5. Preserve user modifications and production evidence.
6. Run checks only with locally available tools and record actual outputs.

## 6. Required next sequence

1. Reconcile remaining active instructions and label old remote/branch wording as historical.
2. Build a reference map for scripts, GLBs, Blender scenes, manifests, tests and workflows.
3. Identify truly dead files; remove only proven-safe candidates in small batches.
4. Validate JSON, TypeScript, lint, unit tests, asset checks and production build in the local workspace.
5. Run browser/E2E and Blender checks only when the required local runtime/toolchain is genuinely available; report blockers without fabricating results.
6. Leave the folder ready for a new IDE agent to open and continue without remote setup.

## 7. Primary file navigation

- [Local IDE Workspace](./LOCAL_WORKSPACE.md)
- [Agent instructions](./AGENTS.md)
- [Agent handoff](./AGENT_HANDOFF.md)
- [Recovery plan](./PROJECT_RECOVERY_PLAN.md)
- [Cleanup ledger](./production/REPOSITORY_CLEANUP_LEDGER.md)
- [Active geometry authority](./production/M4_ACTIVE_GEOMETRY_AUTHORITY.json)
- [Blender production handoff](./production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md)
- [Runtime GLB adoption status](./production/M5_RUNTIME_GLB_ADOPTION_STATUS.md)
