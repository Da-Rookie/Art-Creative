# ART CREATIVE — PRODUCT REQUIREMENTS DOCUMENT (PRD)
## DedDrop Interactive Underground Experience

| Field | Value |
|---|---|
| Document | `docs/PRD.md` |
| Version | **1.1 — Consolidated Reconstruction and Audit Correction** |
| Date | 20 October 2026 |
| Status | **DRAFT — Product Owner approval pending** |
| Source note | Earlier PRD v1.0 existed as a conversation writing block, not an inspected Markdown file. This document reconstructs known requirements and applies approved under-store geometry corrections; it is **not an exact verbatim export**. |
| Parent requirements | Locked user decisions; `SCOPE.md` V2.1 consolidated draft |
| Product | Art Creative; underground DedDrop HQ |

## 1. Product vision

Build an immersive **third-person browser-native 3D exploratory experience** that starts on a small city street outside a vintage bookstore and ends in a secret industrial headquarters, with an actual concealed entrance and stairwell connecting both levels. Create cinematic *AAA-inspired* quality without pretending browser graphics will match every native AAA hardware scenario.

**Emotional promise:** A familiar shop hides an astonishing, functional, mysterious technological underground world.

## 2. Target audience and platforms

Single-player visitors who enjoy immersive exploration, environmental storytelling, cyberpunk/hacker visual culture and interactive 3D environments. **Desktop web** is the first release platform; mobile visual compatibility and future touch controls are secondary. No authentication, multiplayer or back-end accounts in V1.

## 3. Core journey and non-negotiable route

```text
Spawn in street → enter vintage bookshop → discover suspicious back shelf
→ deliberate interaction → opening creates physical traversable passage
→ descend real stairs → reach DedDrop HQ below the bookshop
→ see original DedDrop logo and explore → return upstairs on foot
```

The HQ is **under the actual bookshop**, not merely in an underground annex placed farther along the Z axis. Under-store footprint, lofty clearance, passage continuity and safe player/camera collisions are acceptance constraints. Physical distance and streaming cannot be disguised by a page change/teleport.

## 4. User stories

- **US-01** As a visitor, I can control a third-person operative instead of only watching an animation.
- **US-02** As a visitor, I can recognize the exterior as a realistic vintage bookstore and enter it.
- **US-03** As an explorer, I can discover a concealed rear passage without a complex puzzle.
- **US-04** As an explorer, I can activate a believable shelf mechanism once with understandable feedback.
- **US-05** As an explorer, I can descend actual steps, enter a believable high-ceilinged headquarters underneath the bookshop and return.
- **US-06** As a visitor, I can clearly see the original unmodified DedDrop branding in the HQ.
- **US-07** As a player, I can control camera and character safely in narrow corridors with reliable collisions and recovery.
- **US-08** As a visitor, I can reduce rendering quality on slower devices without breaking interactions or world geometry.

## 5. Functional requirements and priority

| ID | Priority | Requirement | Acceptance |
|---|---|---|---|
| FR-001 | P0 | Real browser 3D engine/Canvas with consistent units and structural space | Interactive real geometry loaded; no static/fake 2D substitution |
| FR-002 | P0 | Player third-person locomotion (`WASD`, Shift) | Idle, walk, run, turn and stop with collision and stable input |
| FR-003 | P0 | User orbit/zoom third-person camera | Camera collides safely with walls in shop/stairs |
| FR-004 | P0 | Render connected authored street and bookstore | Walk from outside into actual store |
| FR-005 | P0 | Furnished classic bookshop with legible rear clue | Functional route not blocked by art dressing |
| FR-006 | P0 | Discernible concealed entrance and prompt | Player understands how to activate it without full puzzle |
| FR-007 | P0 | Contextual input and guarded world interactions | `E` is idempotent by key press; HUD accessible |
| FR-008 | P0 | Move a secret shelf/door from approved mechanism | Rendered and physical state agree; correct real wall aperture |
| FR-009 | P0 | Walk through service passage and stairs **both directions** | No teleport, head clipping, falling or softlocks |
| FR-010 | P0 | Access HQ **below bookstore**, with high-ceilinged central room | Physical and vertical overlap confirmed in approved model |
| FR-011 | P0 | HQ functional zones and brand wall | Command/workstations/server areas visible; original logo readable |
| FR-012 | P0 | Authentic source DedDrop image displayed whole | Image hash and proportional mapping verified |
| FR-013 | P0 | Recover from blocked/loading/errors and pause safely | No missing floor/collider; recovery anchors work |
| FR-014 | P0 | Low/Medium/High quality settings | Physics/interaction/route identical across presets |
| FR-015 | P0 | Seamless zone transitions and loading | One persistent Canvas and physics state across route |
| FR-016 | P1 | Environment audio and cinematic atmosphere | Browser gesture-aware audio; no mandatory cues |
| FR-017 | P1 | Optional fictional terminal interaction | No access to real systems; stable state/feedback |
| FR-018 | P1 | Optional lore overlay at HQ logo wall | **Not P0:** logo visible even without overlay interaction |
| FR-019 | P1 | Short skippable cinematic camera moment | Regains follow mode, reduced motion supported |
| FR-020 | P1 | Hand reach/secondary character animation | Does not become a requirement for basic door functionality |
| FR-021 | P2 | Mobile touch joystick and polish | Requires separate control acceptance |
| FR-022 | P2 | Expand exploration/fiction with additional rooms/items | Subject to scope approval |

**Feature-priority correction:** Original logo *visibility* is P0. Interactive text about the logo is P1. The proposed side-slide/bookshelf-stays-open details are not inherently P0-locks; **safe physically traversable secret access** is P0.

## 6. Locked brand and art constraints

The complete original DedDrop image supplied by the user must be used **byte-for-byte**; no redraw/recolor/crop/AI variation, removed background, changed font, modified text, stretching or derivative icon. Source SHA-256:

```text
b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f
```

Suggested HQ hero location in revised unapproved blockout: forward/far wall near `Z=-1`, facing player entering from returning staircase at `Z≈18`. Any art arrangement must not hide the source image. Rights to public/commercial use are checked separately before release.

Warm Heritage Green / wood / tungsten store; real metal/concrete/conduit/cyan/magenta HQ; contrast through environmental lighting, not by recoloring the logo. Character is an original masked, hooded cyber-streetwear humanoid.

## 7. World dimensions — proposal, not final scope numbers

| Element | Candidate blockout |
|---|---|
| Bookstore | `X=-6…+6`, `Z=0…18`, finished floor `Y=0` |
| HQ | `X=-11…+11`, `Z=-1…18`, finished floor `Y=-5.20m`, clear height 4.40m |
| HQ ceiling underside | `Y=-0.80m`, leaving 0.80m conceptual slab/service envelope |
| Rear service stair | 30 risers / two 15-riser U-return flights, x≈+1.45…+5.55, z≈18…25.7 |
| Basement HQ entry | Near `Z≈18`, after turning back toward the shop |

The numbers require engineered Blender plans, section cuts, stair/camera safety evaluation and Function-gate approval. User consent is for **HQ truly beneath bookstore while spacious/high**, not for a particular stair construction or numeric geometry.

## 8. Interaction acceptance

- Only focused, valid in-range, line-of-sight targets show an `E` prompt.
- One key-down creates one command; duplicate events during animation cannot reopen or corrupt state.
- World mechanism controller owns both domain door progress and physics/visual projections.
- The open shelf must correspond to a real traversable wall opening with a destination.
- Do not allow the door to auto-close on the player; if closable later, provide a return mechanism and occupancy guards.
- Browser pause/blur/recovery do not desynchronize the collider from the visual.

## 9. Nonfunctional requirements

### Performance and loading

Use visual/physics separation, asset LOD, instancing, compression, baked/static lighting where appropriate, and carefully controlled dynamic illumination. Target Low around 30 FPS, Medium 30–60 FPS and High around 60 FPS on suitable desktop hardware; **these are goals**, not fabricated measured results or approved hard ceilings. Record actual frame-time distributions and memory/asset budgets after a representative runtime exists.

### Reliability and accessibility

- No gameplay-breaking geometry leaks or false doorways.
- Character/camera works in narrow passages and on stair landings.
- Pause/resume/input focus recovery and consistent scene streaming.
- Textual or visual cues complement optional sound.
- Reduced-motion option for significant camera/glitch effects.
- Clearly communicate unsupported rendering environment.

### Security and rights

Do not collect user data unnecessarily, include credentials/secrets in source, or implement real intrusion behavior. Respect rights/licensing of externally sourced 3D models, source logo, animations, sounds and generated third-party assets.

## 10. Technology approach (subject to compatible version selection)

React + Vite + TypeScript; Three.js, React Three Fiber and Drei; Rapier for collision; Zustand (or equivalent) for controlled app/domain state; Blender authored optimized GLB/glTF, PBR materials/lightmaps, LOD/instancing; appropriate static web deployment when release-ready. The web engine is a single persistent world; streaming asset groups does not require changing browser routes.

No paid AI mesh generation until a specific approved image and verified price/spend authorization exist.

## 11. Validation and acceptance criteria

**Ready for vertical-slice feature acceptance only with real browser evidence of:**

1. Player movement and camera through street and bookstore.
2. Clear book/secret activation and moving shelf with matching collider.
3. Actual U-turn stair travel to an HQ geographically *beneath* bookstore.
4. Bidirectional return from HQ to street.
5. Recognizable command/workstation/server spaces and entire source-identical logo.
6. No impossible room overlap, headroom break, physics reset or scene reload.
7. Correct quality-mode parity, recoverable errors and measured representative-browser responsiveness.

**Production review gates:** Build 3D Game Rooms Function (dimensioned plans, opening masks, room/prop metadata) → Form (Blender, mesh/camera/ceiling renders, support and collision) → Runtime (actual browser camera, walkthrough, performance). **All gates pending**. A PRD draft does not itself pass these gates.

## 12. Delivery phases and exclusions

0. Docs reconciliation and owner approval.
1. Function-geometric plan and gameplay greybox foundation.
2. Shop environment and hidden transition.
3. HQ geometry and original brand placement.
4. Visual polish / sound / optional P1 interactions.
5. Runtime performance, licensing, QA, user review and release authorization.

No multiplayer, weapons/combat, wide city exploration, real-world hacks, mandatory mobile control or back-end auth at first milestone.

## 13. Risks and open decisions

| Risk/decision | Status | Exit condition |
|---|---|---|
| Basement high room structure and real staircase headroom | OPEN, high | Approved dimensioned plan/section and collider+camera run |
| User approval of book lever, side-slide, shelf-keeps-open | PROPOSED | Specific interaction/Function sign-off |
| Final outfit, mask and animation licensing | DRAFT | Character turnaround/rig test and rights check |
| Original DedDrop logo publication rights | OPEN | Source/owner permission before public release |
| Device benchmark and numerical asset budget | UNMEASURED | Recorded profiling in representative browser |
| Full PRD V1.1 reconstruction fidelity | OPEN | Compare against original writing block and ratify new text |
| Branch/repo edits, asset purchases and deployment | UNAUTHORIZED | Separate explicit execution instruction |

## 14. Source-of-truth and change history

**Authority:** explicit locked user decisions → approved Scope → approved PRD → approved Blueprint → approved domain specs → approved gate evidence → code. `PRD.md` defines *what/priority/acceptance* and `BLUEPRINT.md` defines *macro design/how*. Conflicts cannot be resolved silently by file modification.

| Date | Version | Change | Approval |
|---|---|---|---|
| Previous conversation | 1.0 | Original PRD drafted in writing block | Formal document approval not confirmed |
| 20 Oct 2026 | **1.1** | Consolidated reconstructed PRD, under-store correction, identity lore P1, normalized authority hierarchy | **Pending full text approval** |
