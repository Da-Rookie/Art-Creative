# DedDrop — Agent Transition & Repository Cleanup Handoff

**Last updated:** 31 December 2026  
**Repository:** `Da-Rookie/Art-Creative` (private)  
**Current execution branch (this assistant):** `codex`  
**Final integration / next-agent starting branch:** `main`  
**Purpose:** Record the work performed on `codex`, then hand the completed and reviewed result to the next agent through `main`.

> This file is the current transition instruction. Where older documents still name `feat/engine-foundation` as the active branch or contain older stage descriptions, treat those statements as historical until reconciled in a documented audit. Do not infer that production gates passed from this handoff.

## 1. Confirmed Git state

At the time of this handoff, GitHub reported:

| Branch | HEAD |
|---|---|
| `main` | `85aa5a03ae353ae816b78e59a158a68b61d2b78a` |
| `feat/engine-foundation` | `9e2124f8f621bf6e8562ec35249d6819be5b8b44` |
| `codex` | `85aa5a03ae353ae816b78e59a158a68b61d2b78a` |

The owner authorized using the existing `codex` branch as a temporary working branch for the current assistant to perform the repository audit, cleanup and documentation refactor. It was behind `main` and had no unique commits ahead of `main`; it was therefore advanced by a **fast-forward** to the exact `main` SHA. No force update was used. `main` was not modified. The current assistant is expected to finish the work on `codex`, validate it, and prepare a reviewable PR into `main`. The next agent is expected to continue from `main` after the owner-approved integration—not from `codex`.

**Next agent must re-fetch branch HEADs before any write.** The hashes above are a checkpoint, not a permanent assumption. Do not reset, force-push, delete or merge branches without checking current refs and obtaining the required authorization.

## 2. Product identity and immutable direction

Art Creative is the parent project. DedDrop is its underground headquarters and the destination of a playable, browser-native third-person 3D experience.

Required journey: bounded street → classic warm vintage bookstore → discover the concealed book/shelf → physically traversable opening → real stairwell → underground DedDrop HQ directly beneath the bookstore → reverse traversal back to the street.

Preserve:
- Original DedDrop logo file byte-for-byte: `public/assets/brand/deddrop/deddrop-logo-original.jpeg`.
- Locked SHA-256: `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`.
- One continuous physical world; do not replace the stairs or passage with teleport/scene switching.
- Bookstore V3 → Stair V3 → HQ V2 spatial source and accepted mobile fixes.
- No cyberpunk visual direction. Aim for believable, warm, grounded, high-fidelity environments; Tropical Daylight is the default and golden-hour is a cinematic variant.
- Desktop and mobile controls.
- HQ's 16 zones and original layout intent.
- No unapproved combat, multiplayer, large open city, account backend or unrelated scope expansion.

## 3. Current source-of-truth hierarchy

Read these files before changing code, assets or documents:

1. `AGENTS.md` — protected invariants and operating rules.
2. **This file** — current branch transition and next-agent handoff.
3. `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` — active geometry and authoring source map.
4. `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` — Blender source-authority and production workflow; its old branch wording must be interpreted as superseded by this handoff.
5. `docs/DECISION_REGISTER.md` — owner decisions and their exact limits, especially DEC-020 through DEC-024.
6. `docs/DOCUMENTATION_AUDIT.md` — known contradictions and corrections.
7. `src/world/layout.ts` and active machine-readable room manifests — live runtime geometry.
8. `production/M5_RUNTIME_GLB_ADOPTION_STATUS.md` — runtime GLB adoption and verification boundaries.
9. Relevant source code, tests, asset manifests and evidence.

When statements conflict, latest explicit owner decisions and live code/evidence govern. Preserve uncertainty; do not silently convert proposals into approvals.

## 4. Runtime and asset status

The repository contains a React + Vite + TypeScript application using Three.js, React Three Fiber, Drei, Rapier and Zustand. Exact dependency versions are pinned in `package.json` and `package-lock.json`.

The current M5 GLB review candidate uses 15 runtime GLB assets:
- Bookstore: Low / Medium / High
- Facade: Low / Medium / High
- HQ: Low / Medium / High
- Secret shelf: Low / Medium / High
- Stairs: Low / Medium / High

Runtime GLBs are under `public/assets/deddrop/runtime/`; review-source GLBs and production evidence are under `production/generated/m4-production/review/`. The runtime visual geometry and Rapier collider/layout authority are separate. Do not remove or replace either without tracing all runtime references and preserving the intended physical route.

The M5 status document records build and asset-integrity evidence for specific earlier commits, but also explicitly records unrun checks. A previous successful preview build is not proof that the current branch HEAD has passed all tests or that the current scene has been visually validated.

## 5. Gate and verification truth

Do not mark any gate passed just to clear pending flags.

- **M2 connected blockout:** owner accepted for progression after mobile walkthrough and fixes. This is not a blanket Form or Runtime approval.
- **M4 Form:** not established as passed by this handoff. Check the latest evidence matrix and current native asset receipts.
- **M5 Runtime:** GLB adoption exists, but live browser/WebGL visual inspection, route verification and target-device profiling must be checked against the exact current commit.
- **M6 QA/release:** do not claim complete without current tests, genuine desktop/mobile round-trip evidence, integrity checks, rights review and explicit owner approval.
- **Rights and provenance:** preserve records and confirm rights before release.
- **Performance:** no FPS or production-performance claims without representative hardware measurements.

Useful package commands:
```sh
npm ci
npm run verify:m4-source
npm run verify:brand
npm run verify:runtime-assets
npm run typecheck
npm run lint
npm test
npm run build
npm run test:production
npx playwright install chromium
npm run test:e2e
```
Run commands in a real checkout with supported Node/npm versions. Record exact commit, environment, command and observed output. Do not state tests passed if they were not executed.

## 6. Repository inventory and cleanup policy

A recursive tree audit at the synchronized checkpoint found **468 entries**:
- `production/`: 328
- `scripts/`: 36
- `public/`: 23
- `tests/`: 20
- `src/`: 29
- `docs/`: 16
- plus root configuration and governance files.

The tree contains, among other things:
- Current runtime source and public GLB tiers.
- Editable Blender source/checkpoints and recovery scenes.
- M4 review GLBs, renders, manifests, hash receipts and owner-review evidence.
- Older M2/M4 snapshots, historic execution journals and retired workflow references.
- Blender authoring scripts, runtime verification scripts and tests.

**Do not mass-delete `production/generated`, `production/evidence`, old Blender scenes, GLBs, images, JSON receipts or scripts.** Generated does not mean disposable. Some files are the only preserved source, provenance, recovery checkpoint or evidence for previous work.

Classify every candidate before changing it:

| Classification | Meaning | Action |
|---|---|---|
| ACTIVE | Used by current runtime, authoring, tests, or source-of-truth workflow | Preserve; update references only with a validated replacement |
| AUTHORITATIVE EVIDENCE | Hash, review, owner decision, gate, recovery or provenance record | Preserve; never rewrite history |
| HISTORICAL | Superseded but useful to explain prior decisions or failures | Keep in an archive/history location or mark clearly; do not delete by default |
| DUPLICATE | Byte-identical or semantically redundant copy with proven replacement and no unique metadata | Candidate for consolidation only after reference and provenance checks |
| UNUSED CANDIDATE | No active references found | Requires search across code, scripts, docs, workflows and external manifests before removal |
| GENERATED/REPRODUCIBLE | Can be regenerated deterministically | Verify exact reproduction, inputs, tooling and recovery value before considering removal |

For each proposed move/delete, record path, classification, reason, reference search, replacement path, hash/size where applicable, and validation. Prefer moving genuinely obsolete documentation to a clearly named archive over deleting evidence. Keep binary assets intact until their references and recovery role are proven.

## 7. Required cleanup sequence on `codex` (current assistant's responsibility)

1. Re-fetch current branch heads and confirm `codex` is still based on current `main`. If it diverged, stop and report the divergence before rewriting anything.
2. Build a complete recursive file inventory with path, type, size and Git blob SHA. Identify LFS pointers separately.
3. Inspect all root docs, `docs/`, `production/`, `scripts/`, `src/`, `public/`, `tests/` and workflow files. Search references before classifying assets as unused.
4. Produce a cleanup ledger first. No irreversible deletion in the initial audit pass.
5. Reconcile stale branch names, dates, stage labels and contradictions in top-level navigation/agent instructions. Preserve historical records, adding supersession notices rather than rewriting historical evidence.
6. Establish a concise canonical documentation entry point and maintain domain-specific source docs. Add/maintain the transition handoff.
7. Apply only proven-safe moves/deletions in small commits. Preserve original logo, runtime GLBs, Blender source/checkpoints, manifests, owner evidence and decision records.
8. Run available static checks, tests and build; if the environment cannot execute them, state that clearly and leave the relevant gate pending.
9. Review the complete diff and prepare a PR from `codex` to `main`. Do not merge or deploy without explicit owner permission. Once merged with owner approval, `main` becomes the source branch for the next agent.

## 8. Next-agent handoff deliverables (after current work is integrated into `main`)

The next agent should provide:
- Exact current branch HEADs and whether `codex` remains aligned with `main`.
- Complete inventory and cleanup ledger.
- A dependency/reference map for every candidate deletion or move.
- A concise documentation map with one obvious starting point.
- List of contradictions corrected and historical records retained.
- Exact files changed, commit hashes and PR URL.
- Commands actually executed and raw pass/fail/blocked outcomes.
- Separate status for M2, M4 Form, M5 Runtime and M6 QA.
- Remaining owner decisions and blockers.

**Do not claim the repository is clean, the handoff is complete, or DedDrop is production-ready until those deliverables are supported by evidence.**
