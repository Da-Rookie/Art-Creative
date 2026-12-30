# ART CREATIVE — DOCUMENTATION GOVERNANCE

 > **31 Dec 2026 local-workspace override:** Open the project folder directly in an IDE and use its local files as the complete working context. Do not access hosted repositories, remotes, branches, PRs, or perform synchronization. Older repository/branch/publication wording in this document is retained as historical documentation context only. Follow `LOCAL_WORKSPACE.md`, `AGENTS.md`, and `PROJECT_STATUS.md` for current operating instructions.
## Master Source of Truth · DedDrop Underground Interactive 3D Experience

## CURRENT GEOMETRY & WORK HANDOFF OVERRIDE — 20 Oct 2026

**This is the CURRENT production instruction above the historic V1.1 governance and proposed-layout tables below.** DEC-024 records owner's successful mobile walkthrough of the latest Bookstore V3 → Stair V3 → HQ V2. M2 accepted for progression to Blender Form authoring; Blender Form and WebGL Runtime gates are separate, still PENDING.

Start Work with `AGENTS.md`, `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`, `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md`, DEC-020..024 in `docs/DECISION_REGISTER.md`, then LIVE `src/world/layout.ts` and current V3/V2 machine-readable manifests.

**Historical, read-only:** old `production/rooms/*/room-layout.json` (mirrored/disconnected layout), `production/M4_HEADLESS_RUNBOOK.md`, `docs/WORLD_BLOCKOUT_PROPOSAL.json` and the standalone `scripts/blender/m4_blender_review.py` CLI. The current Blender driver is `scripts/blender/m2_two_rooms_blockout.py`, fed from `node --import tsx scripts/export-connected-blockout.mts` and guarded by `node scripts/verify-m4-source-authority.mjs`. Preserve the original brand asset and all accepted M2 travel/collider fixes.

---


| Field | Value |
|---|---|
| File | `docs/README.md` |
| Version | `1.1 — Corrected & locally assembled` |
| Document type | Documentation index, governance and change-control policy |
| Status | **REVISED DRAFT — Local documentation bundle; approval and gate status tracked separately** |
| Prepared | 20 October 2026 |
| Working context | Standalone local IDE workspace |
| Local operating context | Opened IDE project folder; no remote branch dependency |
| Project identity | **Art Creative** |
| World / headquarters identity | **DedDrop** |
| Design target | Playable, single-player, browser-native, AAA-inspired third-person 3D world |
| Primary production skill | **Build 3D Game Rooms** — `gameplay-room` adapter |

> **IMPORTANT — DOCUMENTATION DRAFTS PUBLISHED FOR REVIEW.** This index and its companion Markdown files form the V1.1 documentation package, including three **reconstructed** foundational drafts and a decision register. Publishing these files in the repository does **not** mean their technical assumptions have been signed off, the Function/Form/Runtime gates have passed, or the project is released.

---

## 1. Purpose of this document

`docs/README.md` is the **entry point and governance contract** for planning, implementing, validating and maintaining Art Creative.

It defines:

- Which document owns which class of decisions.
- Where project requirements and design specifications live.
- Which decisions are **LOCKED** versus **PROPOSED**.
- How to resolve conflicts between documents or code.
- What approvals are mandatory before modeling, paid generation, implementation, export and deployment.
- How to maintain a coherent audit trail as the world is extended.

**It is not a replacement for the PRD, blueprint, the design specifications, or actual skill manifests.** The documents below own their specific subject matter.

### Golden rule

**Never interpret an unapproved suggestion, a generated file, an old implementation, or a tool result as permission to overwrite an explicitly locked product decision.**

A new, explicit Product Owner decision may amend a previously locked rule. Such an amendment must be recorded before associated specs or code are updated.

---

## 2. Product identity and non-negotiable experience

| Requirement | Status | Meaning |
|---|---|---|
| Project name | **LOCKED** | `Art Creative` is the parent project |
| Underground headquarters name | **LOCKED** | `DedDrop` is the collective/HQ |
| Original DedDrop logo | **LOCKED** | Use the user's **exact uploaded image** without redesign or alteration |
| Product type | **LOCKED** | Actual playable real-time 3D website, not a static graphic or faux 3D interface |
| Player | **LOCKED** | Realistically proportioned, hooded and masked third-person DedDrop Operative |
| Movement | **LOCKED** | Character explores on foot; camera follow/orbit/zoom |
| World narrative | **LOCKED** | City/street → vintage bookstore → secret bookshelf → physical stairs → underground DedDrop HQ |
| Spatial continuity | **LOCKED** | One physically connected, traversable world; no mandatory teleport scene swap |
| Core interaction | **LOCKED in principle** | Player discovers and opens a concealed passage through environmental interaction |
| Visual direction | **LOCKED in principle** | Warm, classic bookstore versus industrial cyan/magenta hacker HQ |
| Delivery priority | **LOCKED** | Playable vertical slice before scope expansion |
| HQ under the bookstore with a spacious, high ceiling | **USER APPROVED — INTENT** | Numeric geometry remains proposed; see World Design V1.1 |
| Exact dimensions, animation timing, numeric technical budgets | **PROPOSED** | Require geometric/playtest/benchmark validation |
| Secret book lever, lateral sliding, shelf remains open | **PROPOSED detail** | Require explicit interaction approval |
| Named public bookstore brand / final facade text | **OPEN** | Must not be fabricated and treated as approved |
| Exact model appearance, mask silhouette and rig details | **PROPOSED detail** | Require model/concept approval |

**Out of V1 core scope:** multiplayer, combat, large open world, complex NPC AI, real network hacking, user accounts, and a full narrative mission system.

---

## 3. Documentation map / ownership matrix

The planned repository documentation structure is:

```text
Art-Creative/
├── README.md                     # Short public/project landing overview
├── docs/
    ├── README.md                 # THIS file: master index, governance and approval rules
    ├── SCOPE.md                  # V2.1 consolidated/reconstructed scope DRAFT
    ├── BLUEPRINT.md              # V1.1 reconstructed blueprint DRAFT
    ├── PRD.md                    # V1.1 reconstructed PRD DRAFT
    ├── WORLD_DESIGN.md           # World/circulation/geometry and architectural openings
    ├── ART_DIRECTION.md          # Environment visual language, materials and lighting
    ├── CHARACTER_SPEC.md         # Player design, rig, locomotion and camera contract
    ├── TECH_ARCHITECTURE.md      # Rendering, physics, update loop and streaming architecture
    ├── INTERACTION_SPEC.md       # Targets, interaction commands and door state machine
    ├── ASSET_GUIDE.md            # Asset pipeline, Blender/GLB/Meshy safeguards and provenance
    ├── PERFORMANCE_BUDGET.md     # FPS targets, memory/draw budgets and browser benchmarks
    ├── DECISION_REGISTER.md      # Explicit locked/proposed/open decision register
    ├── DOCUMENTATION_AUDIT.md    # Updated audit and unresolved blockers
    └── WORLD_BLOCKOUT_PROPOSAL.json # PROPOSED spatial manifest for review
```

**This is the assembled local project layout.** The root `README.md` and this `docs/README.md` are distinct: the root is a short orientation, while `docs/README.md` governs documentation.

### Artifact inventory — revised local bundle as of 20 October 2026

The following entries describe the local documentation bundle as recorded at drafting time; verify each path in the opened workspace before relying on it:

| File | Revised version | Local file type | Approval |
|---|---|---|---|
| `SCOPE.md` | V2.1 | **Reconstructed / consolidated** from known prior discussion, not verbatim original | **Draft**, product intent approved |
| `BLUEPRINT.md` | V1.1 | **Reconstructed / consolidated** from known prior discussion | **Draft** |
| `PRD.md` | V1.1 | **Reconstructed / consolidated** from writing-block history available in summary | **Draft**, formal text comparison needed |
| `WORLD_DESIGN.md` | V1.1 | Corrected spatial geometry, under-store HQ | **Draft**, Function geometry gate pending |
| `ART_DIRECTION.md` | V1.1 | Under-store spatial coordination | **Draft**, visual review pending |
| `CHARACTER_SPEC.md` | V1.1 | Stair/vertical-level references corrected | **Draft**, rig/runtime review pending |
| `TECH_ARCHITECTURE.md` | V1.1 | Physics/visual progress authority corrected | **Draft**, architecture review pending |
| `INTERACTION_SPEC.md` | V1.1 | P0 logo/P1 lore and location corrected | **Draft**, mechanics approval pending |
| `ASSET_GUIDE.md` | V1.1 | Revised room/stair model constraints | **Draft**, asset gate pending |
| `PERFORMANCE_BUDGET.md` | V1.1 | Corrected benchmark route, stacked Y-culling | **Draft**, unbenchmarked |
| `DECISION_REGISTER.md` | V1.1 | Explicit choice and approval ledger | **Draft** |
| `DOCUMENTATION_AUDIT.md` | V1.1 | Cross-artefact correction results and remaining gate blockers | **Report** |
| `WORLD_BLOCKOUT_PROPOSAL.json` | V1.1 | **Planning** JSON, not actual Blender/skill room manifest | **Proposed only** |
| `README.md` (this file) | V1.1 | Master document governance | **Draft** |

**Key limit:** File existence in the bundle does not mean official Source of Truth approval. Never represent a reconstructed foundational file as a complete verbatim copy of a previous writing block.

### File navigation conventions

These companion files are intended to be read through relative paths in the opened local workspace. Verify their presence locally:

- [`SCOPE.md`](./SCOPE.md) — reconstructed draft, pending ratification.
- [`BLUEPRINT.md`](./BLUEPRINT.md) — reconstructed draft, pending ratification.
- [`PRD.md`](./PRD.md) — reconstructed draft, pending ratification.
- [`WORLD_DESIGN.md`](./WORLD_DESIGN.md).
- [`ART_DIRECTION.md`](./ART_DIRECTION.md).
- [`CHARACTER_SPEC.md`](./CHARACTER_SPEC.md).
- [`TECH_ARCHITECTURE.md`](./TECH_ARCHITECTURE.md).
- [`INTERACTION_SPEC.md`](./INTERACTION_SPEC.md).
- [`ASSET_GUIDE.md`](./ASSET_GUIDE.md).
- [`PERFORMANCE_BUDGET.md`](./PERFORMANCE_BUDGET.md).
- [`DECISION_REGISTER.md`](./DECISION_REGISTER.md) — approval ledger.
- [`DOCUMENTATION_AUDIT.md`](./DOCUMENTATION_AUDIT.md) — corrected audit.
- [`WORLD_BLOCKOUT_PROPOSAL.json`](./WORLD_BLOCKOUT_PROPOSAL.json) — numeric **proposal only**.

**Local integrity rule:** Ensure relative links resolve in the opened folder or visibly flag missing planned artifacts. Do not retrieve missing drafts from a hosted repository or pretend unavailable files are present.

---

## 4. Decision authority and hierarchy

### 4.1 Authority tiers

1. **Latest explicit, applicable Product Owner decisions** — especially the immutable logo and agreed product scope; a superseding decision requires clear, specific approval.
2. **Approved SCOPE** — authoritative for *what is in or out of scope*.
3. **Approved PRD** — authoritative for *product requirements, priorities, acceptance* within the approved scope.
4. **Approved BLUEPRINT** — authoritative for *macro experience, world composition and engineering direction*, only within the product requirements.
5. **Approved domain specifications** — authoritative for their specific domains and subject to the above:
   - `WORLD_DESIGN.md`: spatial relationships, floor plans, passage geometry.
   - `ART_DIRECTION.md`: visual style, material vocabulary, lighting.
   - `CHARACTER_SPEC.md`: character appearance/rig/locomotion/camera behavior.
   - `TECH_ARCHITECTURE.md`: system design, runtime interfaces and technical constraints.
   - `INTERACTION_SPEC.md`: command guards, target logic and state machines.
   - `ASSET_GUIDE.md`: Blender/GLB/export/asset-generation pipeline and provenance.
   - `PERFORMANCE_BUDGET.md`: measurable runtime performance budgets and method.
6. **Approved skill gate artifacts, plans and manifests** — room/prop layouts, opening schedules, collision/animation manifests, benchmarks and reviews, insofar as consistent with governing documents.
7. **Implementation details** — code, shader/material configuration, generated assets and build files.

**Special rule:** A **LOCKED** explicit decision is not downgraded because another document has a later date, a higher version number, a compelling rendering mockup or a working prototype.

**No arbitrary technical tie-break:** Domain documents share an authority tier. The **subject owner** controls its own subject; if two approved domain specs conflict across boundaries, record a conflict and seek a decision rather than automatically declaring one document the winner.

### 4.2 Authority examples

| Conflict | Required treatment |
|---|---|
| An art mockup redraws the DedDrop logo | **Reject**; original image has explicit Product Owner lock |
| Technical convenience suggests teleporting from bookshop to HQ | **Reject**; violates physically traversable connected-world scope |
| Character camera collides in a proposed 1.6 m passage | **Escalate**; revise camera/geometry in concert; measure in runtime |
| A proposed shelf animation implies an automatic close and risks trapping | **Reject or redesign**; two-way return and safe collision are required |
| World plan places a monitor where it hides the HQ focal logo | **Escalate** to World + Art Direction owners; protect hero sight line |
| Asset guide proposes high-res textures above measured frame/memory budget | **Revise** asset/LOD/lighting strategy; preserve gameplay |
| New explicit user approval changes a previously locked design | **Record a superseding decision** and update impacted docs in a reviewed change |

### 4.3 What counts as approval?

Approval is **explicit, target-specific and reviewable**. Statements like “looks good” while discussing a particular concept may approve that concept but **do not automatically approve**:
- a different document,
- every numeric hypothesis,
- paid credit use,
- production export,
- integrating a reviewed local change,
- deployment, or
- commercial licensing.

A document **is not APPROVED merely because it exists**, uses `v1.0`, or has been downloaded. The drafting status in the current inventory is the authoritative status until a specific approval is recorded.

---

## 5. Immutable DedDrop logo — canonical asset policy

### 5.1 Canonical input

The user-provided original DedDrop JPEG is the sole approved artwork. It is a **complete 1536 × 858 JPEG**, including its skull/envelope graphic, `DedDrop` lettering, paint effects and original background.

**SHA-256 of uploaded JPEG bytes:**

```text
b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f
```

**Proposed future repository path:**

```text
public/assets/brand/deddrop/deddrop-logo-original.jpeg
```

The canonical JPEG should be verified in the repository after the documentation commit; its SHA-256 is recorded above.

### 5.2 Strict handling

- Preserve the exact uploaded JPEG file bytes; check SHA-256 after copying.
- Do not crop, recolor, redraw, vectorize, distort, regenerate, remove the background, edit text, isolate symbols, or create simplified replacement logos.
- Keep the source image aspect ratio when mapped to a 3D plane, signage, screen, poster or UI element; letterbox the *surrounding display* if needed.
- Environmental illumination, geometry, framing or separate UI overlays may add context **without changing the underlying artwork**.
- Keep a canonical asset reference; do not scatter re-exported visually similar logo files across packages.
- Verify project rights/licenses and provenance before public/commercial distribution. Technical integrity is not proof of legal ownership.

### 5.3 QA and approval rule

Logo changes are **LOCKED-RULE CHANGES** and require specific Product Owner approval. Every production asset/file change touching the logo must provide a hash check and a visual review showing the entire image on its target display.

---

## 6. Architecture-wide invariants

The following requirements apply across **all** documents and code:

1. **Real geometry, real traversal:** Bookshop, hidden opening, stairwell and HQ are not image swaps, flat fake rooms or menu-driven teleporters.
2. **Persistent real-time experience:** One coherent R3F/Rapier runtime with controlled loading; streaming may change asset residency, never narrative/world continuity.
3. **Separation of authorities:** The player controller owns physical movement; animation presents it; the world-state service owns accepted interaction/door states; render and collision follow that state.
4. **Playability through the reveal:** The secret shelf visually and physically uncovers a valid wall opening. Stairs are traversable in **both directions**.
5. **Physics/camera synchronization:** Character movement, active passage colliders and camera occlusion work in narrow spaces.
6. **Performance measured, not asserted:** AAA-*inspired* is an art target, not a claim of native-engine-equivalent fidelity or universal 60 FPS.
7. **Desktop-first usability:** Keyboard/mouse is P0; mobile gameplay remains secondary/deferred unless specifically approved.
8. **Assets have provenance:** Model source, license, texture, rig/animation mapping, approval and relevant spend are traceable.
9. **No secret exposure:** No API keys or provider secrets in chat artifacts, Git commits, manifests or screenshots.
10. **No unreviewed paid operations:** Paid 3D generation requires explicit input/price/spend approval.

---

## 7. Documentation status vocabulary

| Label | Meaning | Action implication |
|---|---|---|
| `PLANNED` | Not created as a standalone artifact | Cannot be relied upon as an existing file |
| `DRAFT` | Initial document exists | Subject to revision; no production approval implied |
| `IN_REVIEW` | Submitted for targeted feedback | Record requested changes; no implied approval |
| `APPROVED` | Product Owner explicitly approved specified version/scope | Can govern the approved downstream action |
| `LOCKED` | Explicit non-negotiable decision inside approved scope | Requires explicit change request to modify |
| `PROPOSED` | New unvalidated detail, e.g. dimensions/speeds/budgets | Cannot silently become a hard constraint |
| `DEPRECATED` | Superseded by a known current document | Keep historical trace; no longer governs implementation |
| `BLOCKED` | Failed dependency or failed approval gate | Do not continue dependent work |
| `VERIFIED` | Test evidence demonstrates a technical condition | Means measured, **not** automatically product-approved |

**Important distinction:** `APPROVED`, `VERIFIED`, and `LOCKED` describe different things. A successful test is not product sign-off; a product decision does not prove runtime performance.

### Required document metadata

Every new or revised artifact should include:
- Title and path.
- Current document version/date.
- Author/source or originating decision.
- Status and approval owner.
- Upstream dependencies.
- Locked constraints and proposed/open decisions.
- Scope and explicit non-goals.
- Acceptance evidence or validation method.
- Change log or supersedes information.

---

## 8. Build 3D Game Rooms gate governance

Use **Build 3D Game Rooms**, with the `gameplay-room` adapter, as a **production contract**, not as a substitute for the browser renderer or gameplay engine.

### 8.1 Function Gate — must pass before paid asset submissions

Requires:
- Room-specific brief and purpose.
- Character movement envelope and circulation.
- Measured shell dimensions, primary hero reserve, floor/wall/reflected-ceiling plans.
- Actual opening schedule (door/window/stairwell apertures) and reviewed opening masks.
- Prop manifest with dimensions, contact/semantic-front, poly targets and objective acceptance criteria.
- Production camera and provisional hardware/performance and **paid-service** budgets.
- Approved isolated reference images before Image-to-3D generation.
- Explicit human gate sign-off.

A monochrome engineering plan and geometrically derived object marks, not merely a moodboard or concept text, are required by the skill for a pass.

### 8.2 Asset Generation — conditional and budget-gated

- Meshy is **optional**. Blender/procedural modeling may be preferable for architectural shells, Booleans and collision geometry.
- Check current official Meshy pricing and service terms **at execution time**; record source, time and budget.
- Approved reference image and declared generation parameters will leave the local environment for third-party processing.
- Never paste or commit API keys; use secure execution environment configuration.
- Require explicit permission to incur charges **per submission**.
- Track task IDs and `consumed_credits`; never blindly resubmit unresolved jobs.
- Skill limit: no more than two charged attempts per asset; thereafter repair/revise rather than repeat spending.

### 8.3 Form Gate — must pass before final room export

Requires:
- Blender-source room with consistent metre scale and **sealed structural substrate**.
- Real Boolean-cut openings with physical destinations.
- Validated manifold geometry, shell intersections, object contact, orientations, animation sweeps and player/camera clearance.
- Complete reviewed layout and prop/furniture placement.
- Character-facing and room-facing production camera captures.
- Four corner views, centre-up ceiling and two opposed ceiling views; environmental review views if required by the skill.
- Explicit human Form sign-off.

### 8.4 Runtime Gate — must pass before deployment

Requires:
- Loaded **actual browser** world, real player/camera, physics and interactions (not only Blender editor renders).
- Walk-through from street → bookshop → bookshelf → stairs → HQ → street.
- Secret shelf mesh/collider synchronization, pause/recovery and zone preloading checks.
- Correct brand asset hash/display, asset provenance and licensing review.
- Performance measurements by target device and Low/Medium/High preset.
- Signed Runtime review.

**Rule:** Failure at Function, Form or Runtime blocks downstream work and publication. A render, prototype or successful build does **not** automatically satisfy a gate.

### 8.5 Suggested evidence packaging

Store room review evidence under a dedicated, later-approved location, for example:

```text
production/
  rooms/
    bookstore/
      room-brief.json
      openings.json
      props.json
      room-layout.json
      plan-metadata.json
      milestone-reviews.json
      final-report.json
      plans/
      masks/
      renders/
      runtime/
    secret-passage/
      ...
    deddrop-hq/
      ...
```

This is a **planned structure**, not an existing directory and not permission to create files or submit assets. Each room's package should follow the skill schema and validator rather than relying on the example's mere filename list.

---

## 9. Source-of-truth changes and conflict resolution workflow

### 9.1 When two artifacts disagree

1. **Stop only affected downstream tasks**; preserve unaffected work.
2. Identify the exact contradictory claims and the documents/versions they came from.
3. Check whether either claim is an explicitly `LOCKED` user decision.
4. Determine decision ownership using Section 4, distinguishing subject authority from document age.
5. If a higher-authority approved requirement already decides the matter, bring lower specs into alignment.
6. If both are peer-level or neither is approved, submit the ambiguity to the Product Owner with options and impact.
7. Record the resolution as an **explicit decision**, not an inferred preference.
8. Update every impacted spec and its change log in a reviewed change; update tests/asset manifests where needed.
9. Resume blocked work only after necessary approval gates remain valid or are rerun.

### 9.2 Change request record — example

```yaml
change_id: AC-CR-0001
status: proposed
date: YYYY-MM-DD
requested_by: product_owner
decision_class: minor | major | locked_rule
summary: "Describe exactly what will change"
current_rule: "Reference decision/document/version/section"
requested_rule: "Precise replacement"
impacted_documents: []
impacted_assets_or_code: []
risk_and_validation: "Describe impact and acceptance tests"
approval:
  decision: pending
  approved_by: null
  approved_at: null
supersedes: null
```

**No automatic approval:** A changed document, commit or generated asset does not approve itself.

### 9.3 Change classes

- **MINOR:** typography and explanatory edits that do not change behavior, scope, visual identity or acceptance.
- **MAJOR:** new playable areas, character behavior, physics architecture, interactions, fidelity/performance decisions.
- **LOCKED_RULE:** brand/logo, core identity, third-person gameplay, route/world connectivity or a previously explicit user mandate.

Major and Locked-Rule changes require explicit scope/owner review and downstream traceability.

---

## 10. Implementation release prerequisites

### 10.1 Documentation-readiness checklist

- [ ] Product Owner approves this governance README version.
- [ ] The locally reconstructed `SCOPE.md`, `BLUEPRINT.md`, and `PRD.md` are compared to original conversation drafts where possible **and explicitly ratified**; standalone draft files now exist.
- [ ] Conflicting or underspecified requirements resolved (especially door mechanism, geometry/camera clearance).
- [ ] Domain drafts reviewed: World, Art, Character, Technical, Interaction, Asset, Performance.
- [ ] Exact original DedDrop logo saved to canonical repo path with verified checksum and rights review.
- [ ] Design evidence for Function Gate assembled, reviewed and explicitly approved.
- [ ] Measurable target hardware and benchmark procedures recorded before locking hard asset ceilings.
- [ ] Local workspace and scoped implementation permission explicitly authorized.

### 10.2 Development-readiness checklist

- [ ] Approved React/Vite/TypeScript + R3F/Rapier architecture.
- [ ] Player capsule, rig, camera, control scheme and interactions verified in a geometry prototype.
- [ ] Actual floor plans and opening dimensions replace provisional conceptual numbers.
- [ ] Character + shelf + stair test path functions in the target browser before costly detailing.
- [ ] Functional return route and recovery anchors demonstrated.
- [ ] No paid asset generation without its own approval.
- [ ] Source, license, material budget and runtime asset manifest traceable.
- [ ] Visual fidelity prioritized *after* locomotion/navigation proves safe.

### 10.3 Release-readiness checklist

- [ ] Function, Form and Runtime gates passed with evidence.
- [ ] Full route can be traversed forwards and backwards.
- [ ] Authentic logo matches unchanged original file and is displayed at correct aspect.
- [ ] Collision and camera do not fail in narrow spaces or animation states.
- [ ] Loading, error, pause, recovery and graphics presets tested.
- [ ] Real-browser FPS, frame time, GPU/resource budgets tested against approved targets.
- [ ] Third-party rights and trademark/license risks cleared where applicable.
- [ ] Deployment authorized explicitly.

---

## 11. Workflow for implementation contributors and AI coding assistants

**Before making a change:**

1. Read `docs/README.md`.
2. Review the **explicit current user instructions** and relevant SCOPE/PRD.
3. Read the domain specification owning the affected subsystem.
4. Look for `LOCKED`, `PROPOSED`, `OPEN`, and failed/pending review gates.
5. Inspect repository state and existing work; do not infer file existence from this index.
6. State intended modifications and obtain appropriate authorization.

**During implementation:**

- Maintain separation between character movement, physics, camera, world state, animations and UI.
- Use stable IDs, typed contracts and deterministic state changes; do not couple critical collision to graphics timing.
- Preserve the original logo file byte-for-byte.
- Never use placeholder geometry/images as final playable content without labeling it as a prototype.
- Avoid editing scope/source-of-truth documents as a side effect of unrelated implementation.
- Track origin/licenses for every externally sourced asset.
- Test direct gameplay outcomes, not merely TypeScript compilation or still-image resemblance.

**After implementation:**

- Run appropriate unit/integration/browser/visual tests.
- Provide test evidence and measured limitations.
- Update status only for actual reviewed approvals.
- Record approved spec changes, relevant commits and known remaining risks.
- Do not merge/publish automatically unless explicitly directed.

---

## 12. Dependency order and next artifacts

The documentation chain should be maintained in this order:

```text
User-locked decisions
       ↓
SCOPE.md   →   PRD.md
       ↓           ↓
    BLUEPRINT.md (macro design)
       ↓
┌───────────────────────────────────────────────┐
│ WORLD_DESIGN.md  ART_DIRECTION.md             │
│ CHARACTER_SPEC.md TECH_ARCHITECTURE.md        │
│ INTERACTION_SPEC.md ASSET_GUIDE.md            │
│ PERFORMANCE_BUDGET.md                         │
└───────────────────────────────────────────────┘
       ↓
Function-approved room plans / prop manifests
       ↓
Rigged proxy + working character/camera prototype
       ↓
Form-approved Blender assets
       ↓
Verified browser runtime
       ↓
Runtime-approved release
```

**Completed for this local V1.1 bundle:** corrected-document audit and decision register are included. **Next required production step:** explicit document ratification and a dimensioned Function-gate floor/stair/ceiling plan, before any paid 3D generation or final geometry production.

This diagram is a dependency overview, **not** a claim that formal approval has happened or implementation has started.

---

## 13. Change log and approval ledger

### Document history

| Date | Version | Status | Notes |
|---|---|---|---|
| 2026-10-20 | 1.0 | DRAFT | Initial master-index and governance draft based on existing conversation artifacts and repository verification |
| 2026-10-20 | **1.1** | **REVISED DRAFT** | Assembled local 10-doc pack, corrected geography/governance, reconstructed missing bases, decision register and audit |

### Approval record

| Item | Reviewer / authority | Decision | Date / evidence |
|---|---|---|---|
| DedDrop project name | Product Owner | Explicitly accepted in conversation | Prior discussion |
| Original DedDrop image remains unchanged | Product Owner | Explicitly locked | Prior discussion |
| Hooded, masked character concept | Product Owner | Explicitly accepted in conversation | Prior discussion |
| Scope Revision V2 conceptual direction | Product Owner | Progressed to subsequent artifacts | Prior discussion; formal file pending |
| Reconstructed PRD v1.1 standalone draft | Product Owner | **Pending full text sign-off and comparison with original writing block** | Local bundle only |
| Under-store high-HQ **intent** | Product Owner | **Approved in conversation** | 20 Oct 2026 |
| World Design numeric dimensions | Product Owner + gameplay geometry review | **Proposed, Function Gate pending** | Local corrected v1.1 |
| Art Direction detailed values | Product Owner + visual review | Proposed, not yet signed off | — |
| Character rig/camera numeric values | Product Owner + prototype QA | Proposed, not yet signed off | — |
| Technical Architecture implementation specifics | Technical review | Draft, not yet signed off | — |
| Interaction mechanism details | Product Owner + gameplay review | Proposed, not yet signed off | — |
| Asset and performance budget rules | Production/runtime review | Draft, not yet signed off | — |
| This `docs/README.md` | Product Owner | **Pending approval** | — |

**Approval dates are intentionally omitted if not established.** Do not manufacture a sign-off.

---

## 14. Final governance statement

Art Creative must deliver a **real, playable, coherent 3D world** whose original DedDrop identity is preserved without compromise.

**Requirements are not implemented because a document is elaborate. They are implemented only after scope approval, production design verification, and runtime evidence.**

The original user-provided logo, physically connected world, hooded third-person character and safe two-way passage are protected requirements.

**End of document — `docs/README.md` v1.0 · Draft, awaiting approval.**

## 15. V1.1 reconciliation status

- Under-bookstore spatial **intent** is explicitly approved; geometry numbers are only a mathematically coherent blockout candidate.
- Canonical **local** bundle now includes all ten planning docs (Scope, Blueprint, PRD, seven domain specs), a decision ledger, updated audit and a proposed blockout JSON. The previous three foundational documents were **reconstructed**, not verbatim extracted.
- PRD now owns scope priorities/acceptance above Blueprint; optional HQ lore is P1 and original logo display is P0.
- World State/Mechanism Controller directly drives visual and Rapier shelf collider through the same fixed-tick progress `p`.
- Production blockers remain: approved real 3D geometry/section/headroom, per-room Function Gate artifacts, character visual approval, licenses, real runtime benchmarks and explicit permission to push/deploy.
- Historical publication notes are retained as records; they are not current instructions for the local IDE workflow.
