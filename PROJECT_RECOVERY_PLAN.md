# DedDrop — Project Recovery & Continuation Plan

**Date:** 31 December 2026  
**Execution model:** standalone local IDE workspace  
**Status:** repository audit and documentation consolidation in progress; no production asset deletion authorized or performed.

## 1. Why the project feels difficult to continue

The project combines early documentation drafts, a playable engineering foundation, connected M2 world geometry, Blender M4 scenes and recovery checkpoints, runtime GLBs, production evidence, and historical execution notes. Some older documents describe earlier branches or workflows as if they were current.

The solution is not to restart, choose the newest-looking file, delete folders named `generated`, or retrieve a different remote version. The opened local project folder must become self-contained and understandable.

## 2. Local workspace is the source of work

The project must open and operate directly from its folder in an IDE or coding agent. No hosted repository, account, remote, branch, PR, or network synchronization is part of the required workflow.

Use `LOCAL_WORKSPACE.md` for the hard operating contract. The agent should inspect local files, preserve local modifications, use the existing package lockfile, and run only locally available tools. Local Git is optional and never a synchronization requirement.

## 3. Reliable project facts

- Product: Art Creative; DedDrop is the underground HQ identity.
- Required route: street → bookstore → concealed shelf → stairs → HQ → reverse traversal.
- Original logo must remain byte-identical at `public/assets/brand/deddrop/deddrop-logo-original.jpeg`.
- Accepted spatial baseline: Bookstore V3 → Stair V3 → HQ V2. Consult the active geometry authority and live `src/world/layout.ts`.
- Runtime GLBs cover Bookstore, facade, HQ, shelf and stairs in Low/Medium/High tiers.
- Runtime visual geometry and Rapier collider/layout authority are separate.
- M2 owner acceptance does not equal Form Gate, Runtime Gate or release approval.
- Historical test results apply only to their recorded source and environment.

## 4. What is not safe to claim

Do not claim without fresh evidence from the opened local workspace:
- M4 Form Gate passed;
- Blender source is a final approved production package;
- GLBs visually align with live runtime geometry;
- current Bookstore, shelf, stairs and HQ route passed a fresh browser walkthrough;
- desktop/mobile performance meets production targets;
- M6 QA/release is complete.

## 5. Continuation sequence

1. Stabilize local instructions and navigation.
2. Reconcile active code, asset manifests, Blender sources and evidence.
3. Identify the exact native Blender source and its dependencies.
4. Reproduce and validate scenes/GLBs locally where tooling is available.
5. Fix only demonstrated defects; preserve accepted route and brand.
6. Complete missing Form and Runtime evidence.
7. Run regression and release checks locally.
8. Hand off the project folder with a concise file map and truthful status.

The next production milestone is a reproducible, visually reviewable Form package whose GLBs match current runtime geometry and whose source provenance is traceable.

## 6. Cleanup policy

- No deletion by filename, age, extension, folder name or lack of direct runtime import alone.
- Preserve all native Blender files, GLBs, manifests, receipts, review renders, owner decisions and historical journals until their references and unique roles are mapped.
- Exact byte duplicates are candidates, not automatic deletions.
- For every deletion, record path, reference search, superseded role, replacement/archive path and validation.
- Prefer clear local documentation and archive labels over erasing evidence.

See `production/REPOSITORY_CLEANUP_LEDGER.md` for the detailed audit record.

## 7. Completion criteria

The cleanup is ready for the next IDE agent when:
- one obvious local entry point exists;
- no active instructions require a hosted repository, remote, branch or PR;
- source-of-truth files and historical records are clearly distinguished;
- script and asset references have been traced;
- any removed files have documented evidence and replacement mapping;
- locally available checks have been run and reported honestly;
- pending gates remain pending until their actual evidence exists.
