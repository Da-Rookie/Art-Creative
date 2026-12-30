# AGENTS.md — Art Creative / DedDrop

> **31 Dec 2026 transition override:** The current assistant performs the repository audit/refactor/cleanup on temporary branch `codex`. After owner-reviewed integration into `main`, the next agent must start from `main`. Older present-tense references below to `feat/engine-foundation` are historical and superseded for this transition. See `PROJECT_RECOVERY_PLAN.md` and `AGENT_HANDOFF.md`.

**Status:** Agent operating instructions · v1.0 · 2026-10-20  
**Repository:** `Da-Rookie/Art-Creative` (private)  
**Scope:** Entire repository unless a more-specific `AGENTS.md` overrides a local implementation convention without conflicting with these protected requirements.

> You are joining an ongoing project. **Read the repository before editing.** The user has approved implementation handoff and explicitly authorized publication of these two instructions, but acceptance of these files **does not ratify pending design numbers, authorize paid generation, or authorize a production release**.

## Latest M2 → M4 handoff override (2026-10-20; DEC-024)

**Current stage:** The owner has completed and accepted the latest mobile browser walkthrough of the actual connected Bookstore V3 → Stair V3 → HQ V2 blockout (including follow-up patches for stair anti-fall walls, secret doorway, opaque book archive, full stair-height walls and facade corner glitches). The owner explicitly requests **ChatGPT Work + headless Blender asset authoring** next. Read `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` immediately after this AGENTS.md. The M2 walkthrough **acceptance is an owner observation, not independently measured CI/FPS or final Form/Runtime Gate**.

**Supersession:** Older paragraphs in this file about unapproved M2 coordinates / creating the first greybox refer to the repo's INITIAL stage; DEC-020 to DEC-024 supersede them. Current connected runtime `src/world/layout.ts` and room V3/V2 manifests, not obsolete M2 packets, govern real Blender geometry. In Work, verify actual Blender executable, then run `scripts/blender/m2_two_rooms_blockout.py` via its V3 exporter; the old direct `scripts/blender/m4_blender_review.py` authoring CLI is intentionally retired. Do not redo PRD/blockout planning.

**M4 authority:** Owner authorizes **local, reversible, Blender-based high-fidelity model/asset creation**, with HQ much more detailed than Bookstore, but no purchased/provider-generated assets, third-party uploads, logo modification, main merge, Vercel deployment or final Form/Runtime approval. Preserve existing tested physical journey and mobile controls; report actual Blender-generated .blend, GLB and view evidence before requesting later signoff.

## Mission

Build a **playable, production-quality, desktop-first browser-native third-person 3D exploration experience**, not just a static 3D landing page or polished render. The product is **Art Creative**; the hidden underground headquarters is **DedDrop**.

**Required physical journey:** bounded European-style street → classic warm vintage bookstore → discover a concealed book/shelf → actual opening in the wall → traversable stairwell → spacious, high-ceiling DedDrop HQ **directly beneath the bookstore** → ability to reverse the whole journey.

The playable avatar is a distinctive original, realistic hooded/masked cyber-streetwear **DedDrop Operative**. Preserve AAA-*inspired* art ambitions without asserting native AAA graphics performance in every browser.

## Mandatory reading order

1. `docs/README.md` — documentation governance and decision precedence.
2. `docs/DECISION_REGISTER.md` — explicitly locked, approved-in-principle, proposed, open decisions.
3. `docs/DOCUMENTATION_AUDIT.md` — corrected contradictions, incomplete reviews and honest status.
4. `docs/SCOPE.md`, `docs/PRD.md`, `docs/BLUEPRINT.md` — **reconstructed drafts**: do not treat them as formally ratified verbatim originals.
5. Domain documents (read those relevant to each task):
   - `docs/WORLD_DESIGN.md` and `docs/WORLD_BLOCKOUT_PROPOSAL.json`
   - `docs/ART_DIRECTION.md`
   - `docs/CHARACTER_SPEC.md`
   - `docs/TECH_ARCHITECTURE.md`
   - `docs/INTERACTION_SPEC.md`
   - `docs/ASSET_GUIDE.md`
   - `docs/PERFORMANCE_BUDGET.md`
6. `docs/IMPLEMENTATION_HANDOFF.md` — current implementation sequencing, acceptance and Work handoff.

If a file is missing, investigate and report the gap; never invent approval or pretend it exists.

## Authority and protected invariants

**Priority:** latest explicit Product Owner decision → approved Scope → approved PRD → approved Blueprint → approved domain specification in its subject area → approved review evidence → code. Drafts guide implementation but do not override explicit locked decisions.

**DO NOT change without explicit Product Owner approval:**
- **DedDrop** identity, the original user-supplied logo, or the physical under-bookstore headquarters.
- True navigable third-person experience and reverse route. No teleport/scene-switch trick replacing actual stairs.
- Original user-provided logo **byte for byte**, including its complete background, full art and aspect ratio. The canonical repository file is:
  `public/assets/brand/deddrop/deddrop-logo-original.jpeg`
- Canonical logo SHA-256:
  `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`
- No redesign, crop, recolor, AI regeneration, lettering replacement or derived simplified symbol. Use framing/lighting around the unchanged full-image texture.
- Original character visual language; do not reproduce recognizable character designs, logos or UI from Watch Dogs/DedSec.
- No unapproved additions such as combat, multiplayer, large open city, real-world intrusion tools or account backend in MVP.

**Proposed, NOT locked:** exact coordinates, `Y=-5.20 m` HQ floor, `4.40 m` HQ clear height, two-flight U-return of 30 risers, room dimensions, shelf slide direction/stay-open mechanism, camera/controller numerics and Low/Medium/High frame-rate targets. Their documentary numerical coherence is **not** spatial/engineering/physics validation.

## Engineering stack and separation of concerns

- React + Vite + TypeScript; Three.js + React Three Fiber + Drei; Rapier (`@react-three/rapier`), Zustand; Blender-authored and verified glTF/GLB assets; browser delivery.
- Verify current dependencies and compatibility before installing; use compatible, pinned versions and a committed lockfile. Do not assume versions from old documents remain viable.
- One persistent Three/Rapier gameplay world with physical passage and zone-aware streaming; never force a React Canvas remount as a fake transition.
- Physics/player controller owns movement; **world domain state** owns interaction acceptance and shelf transition; animation and collider are driven by the same authoritative progress. Rendering interpolates state rather than inventing it.
- Maintain explicit layers for input, player/camera, physics, world geometry, interactions/state machines, asset streaming, presentation/UI, audio and instrumentation.
- Character movement is measured against world geometry; support keyboard WASD/Shift/E, orbit/zoom/occlusion camera and safe reverse traversal.
- P0: navigation, shelf reveal, real stairs, HQ arrival, original logo visible **without interacting**. P1: optional monitor/lore interactions, enhanced effects, cinematic reveals. P2: mobile controls and expanded narrative.
- Use authored, closed/thick structural meshes and real Boolean apertures; avoid false doors or decorative geometry that cannot be traversed.
- Prefer Blender/procedural shells and reusable props; no AI-generated image masquerading as a playable 3D room.

## Work authorization and hard stop gates

**Authorized when the Product Owner hands work to the agent:** inspect repository; plan milestones; create an isolated feature branch; create tooling/scaffold; implement and test player controller, camera, movement, colliders, state machines, loading, diagnostics and a clearly labeled greybox **validation prototype**; commit incremental engineering work to the feature branch. Do not wait for every design approval to perform these reversible tasks.

**Require specific approval before crossing these boundaries:**
1. **Function Gate:** approve actual dimensioned, geometry-backed bookstore/HQ floor and ceiling plans, stair sections/headroom, opening schedule, player/camera clearance, room and prop manifests. Do not claim pass based only on `WORLD_BLOCKOUT_PROPOSAL.json` or a document diagram.
2. **Paid third-party assets:** review isolated references, provider terms, pricing and credit cap; receive explicit per-submission spend confirmation. Never disclose or commit keys.
3. **Form Gate:** obtain reviewed Blender source and validated geometry/asset evidence before marking authored rooms and rig production-final.
4. **Runtime Gate and public production deployment:** actual loaded browser tests, end-to-end forward/reverse route, scene/collider synchronization, real measured performance and owner approval. No auto-public deploy, DNS changes or production secrets without approval.
5. **Locked scope/brand changes:** explicit Product Owner decision and registered supersession.
6. **Merge to `main`:** use a reviewable PR and obtain explicit permission for merge unless the user instructs otherwise for the specific change.

If an approval is pending, **continue parallel, reversible engineering** and record the blocker rather than pretending to have passed a gate.

## Implementation expectations

- Follow `docs/IMPLEMENTATION_HANDOFF.md` and the Build 3D Game Rooms `gameplay-room` Function → Form → Runtime methodology where available.
- Before coding: inspect existing files/branches; never overwrite or delete unrelated work; start from current `main` and develop on a named feature branch (e.g. `feat/engine-foundation`).
- Establish lint/type-check/build/test commands early and keep them working; document the real commands in the repository. Add appropriate unit, physics/state-machine and end-to-end browser tests as functionality matures.
- Use debug collision meshes and profiling overlays only in development; remove/gate them in release builds.
- Avoid credentials or personal data in repository, logs, prompts, assets or reports.
- Source/license/provenance tracking for every external model, texture, font, animation pack or generated asset. No asset purchase/upload to third parties without the required permission.
- Keep the original logo image unchanged. Verify SHA-256 on a locally checked out raw file and validate full-frame aspect on the actual 3D display.
- Use graceful loading/error recovery, fallback hardware guidance, quality presets and safe respawn; accessibility/reduced motion for optional cinematics.
- Treat performance numbers as hypotheses until real-device benchmarking; report actual build/runtime results, not invented metrics.
- Prefer small reviewable commits, clear messages and a PR with screenshots or captures when ready.

## Required progress and completion reporting

At each milestone, communicate:
- Files actually changed, branch and latest commit/PR URL.
- What works **in a real browser** and what remains a proxy/placeholder.
- Tests executed and their observed outcomes; performance data only when measured.
- Gate status (`PENDING`, `PASS with evidence and owner approval`, `BLOCKED`).
- Pending Product Owner decisions and third-party/license costs.
- Immediate next actionable task.

**Never label a greybox, mockup, single screenshot or passing TypeScript build as production-complete.**

## First action for a new Work agent — CURRENT M4 (DEC-024)

**The previous instruction to create a new greybox from main is HISTORICAL ONLY.** The owner already accepted the connected M2 mobile walkthrough. Work must continue on existing `feat/engine-foundation`; do not reconstruct the player foundation, rerun PRD brainstorming or use old room-layout packets.

1. Read `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` and `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` immediately after this file. Confirm latest branch HEAD and current 208-part Stair V3 source.
2. Run `node scripts/verify-m4-source-authority.mjs` to reject old/incorrect room geometry before Blender.
3. Run tests and the LIVE V3 exporter `node --import tsx scripts/export-connected-blockout.mts`; perform the native Blender preflight and build using `scripts/blender/m2_two_rooms_blockout.py` with Work's actual Blender binary.
4. Save and inspect a REAL editable Blender `.blend`, review renders, 5 Boolean openings, original-logo SHA and export receipt. Start high-detail authoring with HQ V2's 16-zone, 188-group specification, then the 50 Bookstore groups and Stair V3 details.
5. Protect all tested M2 passage/collider/shelf behavior; request separate owner Form Gate approval before replacing runtime assets. No paid provider, `main` merge, Vercel or public deploy without explicit instruction.

Older paragraphs above describing M2 dimensions as PROPOSED are the historical V1 planning viewpoint, superseded for ACTIVE V3 geometry by DEC-020 through DEC-024. Real FPS and M4 Form/M5 Runtime are still pending.
