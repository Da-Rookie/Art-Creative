# ART CREATIVE — SCOPE REVISION V2.1
## DedDrop / Under-Bookshop Interactive 3D Experience

| Field | Value |
|---|---|
| File | `docs/SCOPE.md` |
| Version | **V2.1 — Consolidated and Corrected Draft** |
| Status | **DRAFT FOR RATIFICATION; core concept accepted, this complete standalone text not yet signed off** |
| Prepared | 20 October 2026 |
| Origin | Reconstruction from previously discussed Scope Revision V2 and approved cross-artifact geometry correction |
| Repository target | `Da-Rookie/Art-Creative` (private) |

> **Source transparency:** The exact prior Scope Revision V2 prose is not available as a standalone source file in the inspected workspace. This is a carefully reconstructed **consolidated replacement draft**, **not** a verbatim extraction or claim of formal prior document approval. Ratify this full text before marking it official. The locked logo and the user's approval that the HQ is truly beneath the bookstore remain unchanged.

## 1. Product and brand

**Art Creative** is the parent project. **DedDrop** names the fictional underground collective and its headquarters. The experience is a physically navigable, real-time, browser-based, third-person 3D environment. Its identity is original: hacker/industrial/cyberpunk mood can inspire it, but do not copy distinct Watch Dogs or DedSec characters, UI or protected artworks.

The player controls the **DedDrop Operative**, a realistic humanlike figure in dark hooded technical streetwear, mask, cargo trousers, gloves and sneakers. Cyan/magenta are restrained accents. The playable character has walking, running, turning and basic contextual interactions.

## 2. Locked world contract

The route is **street → vintage bookstore → rear hidden bookcase/passage → real stairs → DedDrop HQ underground → return by foot**. A seamless 3D world and reliable bidirectional navigation are essential. The **principal HQ volume is physically below the bookshop**, even if it has lateral underground wings. It is large and high-ceilinged; the floor level may be deeper to preserve non-overlapping structural space.

The storefront presents as an ordinary classical bookstore with old timber, books, warm fixtures and green accents. The underground HQ has command center, workstations, server banks, infrastructure, graffiti and cyan/magenta illumination. The passage is a physically credible service route; never replace the stairs with a teleport or static picture.

**Locked versus unapproved details:** the requirement for a hidden entrance is approved; the *activation book*, **side-sliding track**, **one E press** and **shelf stays open** are production proposals requiring separate confirmation. Exact measurements and stair count are unapproved blockout hypotheses.

## 3. Logo integrity — hard lock

Use the **user-provided original image**, including its full background and lettering, without modifying any pixels, aspect ratio or design. Never crop, redesign, recolor, vectorize, simplify, create AI variants or remove background. Place as a complete texture on appropriate display planes/panels; lighting and scenery may surround it without editing the texture.

Verified original image SHA-256:

```text
b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f
```

Proposed canonical path: `public/assets/brand/deddrop/deddrop-logo-original.jpeg` (source asset copied byte-for-byte into the V1.1 documentation package; verify the repository blob after push).

Rights to publish/commercially use that artwork require their own review. This requirement is **not** permission to alter it as a workaround.

## 4. Functional priorities

### P0 — Vertical slice / mandatory

| ID | Outcome |
|---|---|
| SCP-P0-01 | Application loads a genuine browser 3D canvas with controlled character and actual walkable street/bookstore/basement geometry |
| SCP-P0-02 | Third-person movement with WASD, Shift running, orbit/zoom camera and collision protection |
| SCP-P0-03 | Physical entrance from street into the bookstore; usable rear concealed access |
| SCP-P0-04 | Trigger a concealed bookcase/door interaction with clear feedback and safely synchronized animation/collision |
| SCP-P0-05 | Traverse a real downward stairwell, reach a genuinely under-store HQ and return upstairs |
| SCP-P0-06 | DedDrop HQ includes readable command/workstation/server zones and **unchanged original logo prominently visible without interaction** |
| SCP-P0-07 | Loading/error handling, safe recovery, graphics settings and basic desktop usability |
| SCP-P0-08 | Browser test evidence of the entire journey and no critical geometry/camera/state failures |

### P1 — High-value polish

Ambient sound/footsteps, cinematic short/skippable reveals, optional HQ monitor toggles and identity-wall lore panel, richer interaction animations, staged practical light cues, accessible or reduced-motion refinements and depth of environmental storytelling.

### P2 — Extensions

Mobile joystick/touch gameplay, expanded fiction/lore, additional props and environment sequences, clothing customization and additional rooms/interactive content subject to separate approval.

### Explicit exclusions from initial release

Multiplayer, PvP, combat, large-scale open world/city, NPC crowds/complex AI, realistic network intrusion, obligatory account/authentication or back-end database, and mandatory long cutscenes.

## 5. Nonfunctional and production constraints

- Primary targets desktop browser with WebGL2-compatible fallback strategy; mobile remains secondary.
- Low/Medium/High should preserve identical gameplay/physics. FPS targets are **not measured promises**; benchmark before locking budgets.
- Use Three.js/React Three Fiber, React+Vite+TypeScript and Rapier architecture as documented; Blender GLB/glTF and PBR pipeline.
- Preserve a **single persistent scene/world state** while controlling zone asset loading; no collider should vanish under a traversing player.
- Use Build 3D Game Rooms gates: **Function → Form → Runtime**, with explicit review evidence and approval at each stage.
- No paid Meshy or other third-party asset submissions without checking price/terms and explicit spending authorization for every submission. No API keys in repository or chat artifacts.
- Keep repository private unless a specific change request authorizes otherwise.

## 6. User-approved architectural correction (20 Oct 2026)

**Accepted as intent:** HQ genuinely lies below the bookstore and retains a spacious/high industrial interior. **Still PROPOSED numerically:** HQ footprint `X[-11,+11], Z[-1,18]`, finished floor `Y=-5.20m`, clear ceiling `4.40m`; store footprint `X[-6,+6], Z[0,18]`, floor `Y=0`; 0.80m vertical construction/service allowance; 30 risers arranged as a U-return descent behind the shop entering basement from `Z≈18`. Detailed dimensional plans, legal stair proportions, headroom, camera envelope and slab penetrations remain unverified.

**Authority:** No numeric coordinate is silently LOCKED by the user's conceptual consent. A later approved engineered layout may change dimensions while preserving the approved under-store/high-ceiling result.

## 7. Acceptance and boundaries

A valid first milestone demonstrates player walking in third person from street to HQ and back, opening a real concealed passage, safely navigating stairs, seeing the source-identical DedDrop logo, and maintaining responsive camera/physics in a real browser. A still image or Blender beauty render cannot satisfy this.

This scope document cannot authorize source code, modeling, GitHub changes, paid generation or deployment by itself. Missing formal source files, Function Gate artifacts and benchmark evidence must be prepared and separately reviewed.

## 8. Governance and change log

Authority: **explicit locked user decisions → approved Scope → approved PRD → approved Blueprint → approved domain specifications → approved production evidence → implementation**. See [`README.md`](./README.md) and [`DECISION_REGISTER.md`](./DECISION_REGISTER.md). Cross-document conflicts are escalated; no silent reinterpretation.

| Revision | Note | Status |
|---|---|---|
| V2 (conversation) | Earlier concept discussion | Concept decisions retained; full text not available here |
| **V2.1 (this file)** | Standalone consolidated scope, under-store correction, precise locked/proposed separation | **Draft for user ratification** |
