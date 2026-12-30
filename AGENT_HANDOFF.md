# DedDrop — Local IDE Agent Handoff

**Updated:** 31 December 2026  
**Working context:** the opened local Art Creative project folder  
**Purpose:** enable the next agent to continue from files alone, without hosted repository, account, branch, remote, or PR context.

> **Operating rule:** Read `LOCAL_WORKSPACE.md` first. This file supersedes historical branch/remote instructions elsewhere. Historical commit IDs, branch names, and publication notes remain evidence only; they are not instructions to synchronize or retrieve anything.

## 1. Start from the files

Read in this order:

1. `LOCAL_WORKSPACE.md` — local-only operating contract.
2. `README.md` — project entry point.
3. `AGENTS.md` — protected product and engineering rules.
4. `PROJECT_STATUS.md` — current status snapshot and pending gates.
5. `PROJECT_RECOVERY_PLAN.md` — recovery rationale and continuation sequence.
6. `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` — active geometry/source map.
7. `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` — Blender production constraints.
8. `docs/DECISION_REGISTER.md` and relevant domain specifications.
9. `production/REPOSITORY_CLEANUP_LEDGER.md` — audit findings and preservation decisions.

If any listed file is absent from the opened folder, report the missing path. Do not fetch it from a hosted service.

## 2. Product identity and immutable direction

Art Creative is the parent project. DedDrop is its underground headquarters and the destination of a playable, browser-native third-person 3D experience.

Required journey: bounded street → classic warm vintage bookstore → concealed bookshelf passage → physically traversable stairwell → underground DedDrop HQ directly beneath the bookstore → reverse traversal.

Preserve:
- Original logo at `public/assets/brand/deddrop/deddrop-logo-original.jpeg`, byte-for-byte.
- Locked SHA-256: `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`.
- One continuous physical world; no teleport/scene-switch substitute for the stairs.
- Bookstore V3 → Stair V3 → HQ V2 source geometry and accepted mobile fixes.
- Grounded, warm, realistic visual direction; no cyberpunk reinterpretation.
- Desktop and mobile controls, HQ 16-zone intent, and reverse traversal.
- No unapproved combat, multiplayer, large open city, account backend, or unrelated scope expansion.

## 3. Current source-of-truth hierarchy

1. Latest explicit Product Owner decisions in local project records.
2. Active source and manifests named in `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`.
3. `PROJECT_STATUS.md`, `AGENTS.md`, and `LOCAL_WORKSPACE.md`.
4. Decision register and relevant domain specifications under `docs/`.
5. Historical execution journals and evidence, retained as records rather than current commands.

Resolve conflicts by authority and date. Never turn a proposal into an approval or erase a historical result.

## 4. Runtime and asset status

The project uses React, Vite, TypeScript, Three.js, React Three Fiber, Drei, Rapier and Zustand. Exact versions are recorded in `package.json` and `package-lock.json`.

The runtime asset family includes 15 GLBs across Bookstore, facade, HQ, secret shelf and stairs, each with Low/Medium/High tiers. Runtime copies and review-source copies have distinct serving and provenance roles. Preserve them until all references and evidence roles are traced.

Runtime visual geometry and Rapier collider/layout authority are separate. A model loading successfully does not prove alignment, collision correctness, or traversability.

## 5. Gate and verification truth

- **M2 connected blockout:** owner accepted for progression after mobile walkthrough and fixes; this is not blanket Form or Runtime approval.
- **M4 Form:** pending unless current native asset, topology/material/UV, provenance and owner-review evidence proves otherwise.
- **M5 Runtime:** pending unless current local browser/WebGL visual review, complete forward/reverse route and device checks prove otherwise.
- **M6 QA/release:** pending unless regression, rights/provenance, device evidence and owner approval are established.
- **Performance:** no FPS or production-performance claims without representative hardware measurements.

Useful local commands (run only when the toolchain is present and package installation is authorized):

```sh
npm run verify:m4-source
npm run verify:brand
npm run verify:runtime-assets
npm run typecheck
npm run lint
npm test
npm run build
npm run test:production
npm run test:e2e
```

Record exact command, environment, output and local file state. Do not state tests passed if they were not executed.

## 6. Cleanup and evidence preservation

Do not mass-delete `production/generated`, `production/evidence`, Blender scenes, GLBs, images, JSON receipts, manifests, scripts, tests or historical journals.

Classify every candidate as ACTIVE, AUTHORITATIVE EVIDENCE, HISTORICAL, DUPLICATE, UNUSED CANDIDATE, or GENERATED/REPRODUCIBLE. A deletion requires:
- exact local path;
- complete reference search across source, scripts, manifests, docs and workflows;
- proof that no unique provenance, recovery or evidence role remains;
- replacement/archive path where applicable;
- validation after the change.

Prefer a clear archive or supersession note over deleting records. Preserve original logo, runtime GLBs, Blender source/checkpoints, receipts, owner decisions and gate evidence.

## 7. Required next work

1. Finish path-level reference mapping for scripts, assets, manifests, tests and workflows.
2. Reconcile active documentation and label old remote/branch instructions as historical.
3. Identify genuinely dead files only after reference and provenance checks.
4. Make small, reversible local file changes; retain a change log.
5. Run available local checks and report unavailable tooling honestly.
6. Prepare the folder for an IDE agent to open and continue without remote setup.

## 8. Handoff report

Report:
- exact local paths changed, added, moved or removed;
- evidence preserved and candidates deliberately retained;
- commands actually run and observed outcomes;
- M2, M4 Form, M5 Runtime and M6 QA status separately;
- unresolved local dependencies, toolchain gaps and owner decisions.

**The handoff is complete only when the folder itself is understandable and executable as far as the available local environment allows. No remote repository or branch is required.**
