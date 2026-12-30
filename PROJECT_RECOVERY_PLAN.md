# DedDrop — Project Recovery & Continuation Plan

**Date:** 31 December 2026  
**Execution branch:** `codex` (current assistant's temporary work branch)  
**Integration / next-agent branch:** `main`  
**Status:** Repository audit in progress; no production asset deletion authorized or performed.

## 1. Why the repository feels difficult to continue

The project is not one clean linear implementation history. It is a combination of:
- An early documentation package whose drafts and proposed values are still present.
- A playable engineering foundation and connected M2 world.
- Blender M4 production scenes, recovery checkpoints and execution journals from multiple attempts.
- Fifteen GLB runtime assets plus matching review copies.
- Later runtime wiring and HTTP/build-integrity evidence.
- Historical status documents that sometimes describe earlier branches or earlier stages as if they were current.

This means the repository is not safe to continue by simply choosing the newest-looking file, deleting folders named `generated`, or trusting a document title such as “complete”. The first job is to establish one current map and explicitly label historical evidence.

## 2. What can currently be treated as reliable

The following facts are supported by tracked source, current manifests or recorded owner decisions:

- The product is Art Creative; DedDrop is its underground HQ identity.
- The intended journey is a continuous physical route from street to bookstore, concealed shelf, stairs and HQ, with reverse traversal.
- The original logo must remain byte-identical at `public/assets/brand/deddrop/deddrop-logo-original.jpeg`.
- The accepted spatial baseline is Bookstore V3 → Stair V3 → HQ V2. The active geometry authority and live `src/world/layout.ts` must be consulted before any authoring change.
- The runtime has GLB visual assets for Bookstore, facade, HQ, shelf and stairs in Low/Medium/High tiers. The public runtime copies and review copies are exact Git blob matches in the audited baseline.
- Runtime GLB visual geometry and the Rapier collider/layout authority are separate systems. A model being present or loading over HTTP does not prove alignment, collision correctness or traversability.
- M2 owner acceptance is not Form Gate, Runtime Gate or release approval.
- The M5 status record includes successful earlier asset-integrity/build evidence, but also records tests and browser/device checks that were not run in that checkpoint.

## 3. What is not yet safe to claim

Do not claim any of the following without fresh evidence against the exact current commit:
- M4 Form Gate passed.
- The latest Blender source is a final, complete and approved production package.
- All GLBs visually align with the live runtime geometry.
- The Bookstore floor/facade, shelf transition, stairs and HQ arrival have passed a fresh browser walkthrough.
- Mobile or desktop target-device performance meets a production target.
- M6 QA/release is complete.
- Historical test output applies to the current `codex` HEAD.

## 4. The actual continuation decision

Do **not** restart the project from scratch. Do **not** return to early concept planning. Do **not** blindly continue the oldest Blender checkpoint.

Continue from the existing engineering and runtime foundation, but establish a trustworthy current state first:

1. Stabilize repository instructions and navigation.
2. Reconcile the live code, asset manifests, Blender source and evidence.
3. Identify the exact usable Blender native source and its dependencies.
4. Reproduce and validate the current scene/GLBs from that source where possible.
5. Fix only demonstrated defects, preserving the accepted physical route and brand.
6. Complete the missing Form and Runtime evidence.
7. Run full regression and release checks.
8. Hand over through a reviewed PR to `main`.

The next actual production milestone should be **a reproducible, visually reviewable Form package whose GLBs match the current runtime geometry and whose source provenance is traceable**. Do not start new visual polish batches until the source/native/GLB lineage and known defects are understood.

## 5. Recovery workstreams

### Workstream A — Repository governance and documentation
- Make the root README a short, accurate entry point.
- Keep one current recovery plan and one agent handoff.
- Maintain the decision register as the owner-decision authority.
- Add current status indexes; do not rewrite old journals to make them look current.
- Mark stale branch names and workflows as superseded where they occur.
- Consolidate genuinely duplicate explanatory instructions only after checking unique information.

### Workstream B — Code/runtime truth
- Trace `World.tsx`, `RuntimeGlbAssets.tsx`, `SecretShelf.tsx`, `layout.ts`, manifests and all runtime URL references.
- Verify which asset tiers load, what transforms they use, how collision bodies are authored, and whether the shelf visual and kinematic body share the same state.
- Trace current test coverage and the exact commands available in `package.json`.
- Run checks only in a suitable runtime and record exact commit/environment/output.

### Workstream C — Blender/native asset lineage
- Inventory every `.blend`, GLB, texture, manifest and authoring receipt.
- Determine which native file is the actual continuation source, which are immutable recovery checkpoints, and which receipts apply to which exact file hashes.
- Inspect linked/packed texture dependencies and Blender version compatibility.
- Verify source geometry parity before any destructive native edits.
- Export candidate GLBs from the selected native source, round-trip import them, compare transforms/materials/mesh counts and preserve the existing runtime set until replacements are proven.

### Workstream D — Visual and gameplay validation
Prioritize the actual player journey:
1. Street spawn and facade/bookstore alignment.
2. Bookstore floor contact and player movement.
3. Secret shelf interaction, full opening and clearance.
4. Stair entry, risers, landings, headroom and anti-fall boundaries.
5. HQ arrival and spatial continuity.
6. Reverse traversal to street.
7. Original logo framing and visibility.
8. Desktop and mobile input/control behavior.

A static render or HTTP 200 is not a substitute for browser gameplay validation.

## 6. Cleanup rules

- Preserve all original logo and owner decision files.
- Preserve native Blender recovery files until a verified successor and complete dependency package exist.
- Preserve current runtime GLBs until replacements are validated and the rollback path is documented.
- Preserve review GLBs and receipts until their archival/provenance purpose is resolved.
- Do not delete coordinate-named images merely because their bytes match; they may represent separate spatial anchors.
- Do not remove scripts merely because they are not imported by the app; authoring and verification scripts may be manually invoked or referenced by workflows.
- Do not rewrite historical execution journals. Add an index or supersession note.
- Make cleanup in small, reviewable commits, with a path-by-path ledger and rollback mapping.

## 7. Exit criteria before the next agent starts from main

The current assistant's work is ready for integration only when:
- Root and agent instructions agree on the current branch/handoff flow.
- Current source-of-truth links are unambiguous.
- The repository cleanup ledger has evidence for every deletion/move.
- No active source, asset, test, receipt, provenance or owner decision is orphaned.
- Documentation contradictions that affect the next agent's actions are corrected or explicitly superseded.
- Available checks have been run and recorded; unavailable checks are clearly marked NOT RUN/BLOCKED.
- The final diff is reviewed and a PR from `codex` to `main` is ready.
- The owner reviews and approves integration. The next agent starts from the resulting `main`, not this temporary branch.

## 8. Immediate next tasks

1. Audit the 15 GLB runtime/review pairs and all manifest references.
2. Map the six Blender files to their associated receipts, textures, review renders and source commits.
3. Read and reconcile the M4 execution status and recovery journals into a single factual checkpoint index.
4. Trace all scripts and workflow references to identify active, historical and orphaned tooling.
5. Reconcile stale branch instructions in root and domain documentation.
6. Only then propose any safe consolidation or deletion.
