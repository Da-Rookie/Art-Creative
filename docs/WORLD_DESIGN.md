# ART CREATIVE — WORLD DESIGN SPECIFICATION
## DedDrop Underground Experience

| Metadata | Value |
|---|---|
| Document | `WORLD_DESIGN.md` |
| Version | **1.1 — Corrected under-store geometry** |
| Status | **Revised draft — under-store topology approved in principle; coordinates and clearance pending Function Gate** |
| Date | 20 October 2026 |
| Repository target | `Da-Rookie/Art-Creative` |
| Parent references | Scope Revision V2, Project Blueprint, PRD v1.0 |
| Authoring workflow | Build 3D Game Rooms — gameplay-room adapter |

> **Authority:** This document proposes the physical layout and production rules for a playable 3D world. It does **not** authorize building assets, paying Meshy credits, writing application code, or publishing. Previously locked product decisions and the original DedDrop logo take precedence. Values marked **PROPOSED** remain adjustable after playtesting.

---

## 1. World premise and experience contract

The player controls an original, realistic, hooded **DedDrop Operative** in third person. They enter an ordinary vintage bookshop from a small urban street, discover a concealed mechanism in its rear shelving, open a real architectural passage, descend an actual staircase, and arrive at the connected underground **DedDrop Headquarters**.

The entire route is traversable in continuous 3D space. No panorama, fake image backdrop in place of the room, mandatory teleport, or unrelated scene swapping may stand in for the journey.

**Experience beats:** `Arrival → Warm Bookshop → Suspicious Clue → Bookshelf Reveal → Descent → DedDrop Reveal → Free Exploration → Optional Return`.

**Visual narrative:** Surface = safe, mundane, tactile. Threshold = uneasy mechanical discovery. Underground = energized, industrial, networked, inhabited.

**Vertical slice definition:** One fully navigable route, one operating secret mechanism, one readable central HQ, a performant character/camera system, and the exact original DedDrop artwork displayed intact.

## 2. Locked rules versus open decisions

### Locked from previous approvals

- Browser-based, actual real-time 3D; React + Vite + TypeScript, Three.js/React Three Fiber.
- Third-person realistic humanoid in dark hoodie, mask, tactical/streetwear clothing.
- Bookshop on the surface; a **hidden bookshelf/door** and **stairs** physically connect it to a subterranean HQ.
- **DedDrop** is the collective/HQ identity. Underground palette and atmosphere: charcoal concrete, steel, cyan/magenta neon.
- Original uploaded DedDrop image is the **only approved logo art**. Do not redraw, crop, recolor, regenerate, stretch, replace lettering, or change visual identity.
- Desktop gameplay first. Mobile is a secondary target.
- No initial combat, multiplayer, large open world, or realistic hacking simulation.

### PROPOSED pending spatial review

- Exact world coordinates, dimensions, circulation widths, facade layout, stair geometry, HQ zone placements, opening types and prop quantities.
- Mechanism: interacting with an unusual book causes the concealed shelving to slide sideways.
- Bookshop public-facing signage name remains **TBD**; do not label the visible storefront “DedDrop.”
- Preferred cinematic compositions, lighting fixture positions, audio emitters, and performance budgets.

## 3. Coordinate and scale convention — REVISED V1.1

**USER-APPROVED GEOMETRIC INTENT:** The principal DedDrop HQ must be **physically below the bookstore**, not a separate room behind the property. The HQ must remain large and high-ceilinged. **The following numeric geometry is a PROPOSED blockout**, not an engineered Blender plan or approved dimension set.

Metres. Three.js axes: `X` lateral, `Y` vertical/up, `+Z` deeper from street toward the bookstore rear. Origin `(0,0,0)` at the ground-floor shop entrance. Store floor `Y=0`; proposed HQ floor `Y=-5.20 m`.

| Zone / structural element | Proposed X footprint (m) | Proposed Z footprint (m) | Floor/height | Reason |
|---|---:|---:|---|---|
| Street and entrance apron | `-9 … +9` | `-9 … 0` | `Y=0`, open sky | Player spawn and facade |
| Vintage bookshop | `-6 … +6` | `0 … 18` | `Y=0`; clear height `3.6–4.2m` | Surface space |
| Concealed rear vestibule | `+2.0 … +5.5` | `18 … 20` | `Y=0`; headroom `≥2.3m` | Real transition beyond rear bookcase |
| U-shaped stair enclosure | `+1.45 … +5.55` | `18 … 25.7` | `Y=0 → -5.20m` | Walk away from store, turn, then return toward store **below ground** |
| **DedDrop HQ (basement)** | **`-11 … +11`** | **`-1 … 18`** | **`Y=-5.20m`; clear height `4.40m`** | The entire 12×18m bookstore plan lies **inside** its projected footprint |
| HQ ceiling underside | Same HQ envelope | Same HQ envelope | **`Y=-0.80m`** | 0.8m separation to finished shop floor for slab/service/structure allowance |
| Identity focal wall | Prefer central section of basement `Z≈-1` | Wall faces toward arriving player `+Z` | At HQ level | Complete original DedDrop logo visible looking toward **-Z** |

### Explicit geometric arithmetic (not a structural certification)

- Shop X/Z plan = `12×18 = 216 m²`. HQ X/Z plan = `22×19 = 418 m²`.
- **Projected area overlap = 216 m²**; the bookstore footprint is **entirely within** the basement footprint. The extra basement wings are lateral/forward extensions, not a replacement HQ behind the store. The main command center must occupy the under-bookshop core rather than only an extension wing.
- HQ floor `-5.20m` + free/clear height `4.40m` = ceiling underside **`-0.80m`**.
- Surface finished floor `0.00m` minus HQ ceiling underside `-0.80m` = **`0.80m` reserved vertical construction/service envelope** (actual floor thickness, building structure and ducts TBD).
- Stair rise from 0 to `-5.20m`: **30 risers × 0.173333…m = 5.20m** total; **2 flights × 15 risers** is a conceptual option, not a final safety-code design.
- With **14 intermediate treads per 15-riser flight**, at `0.29m` nominal tread run, horizontal run ≈ `4.06m` per flight. Approximate layout longitudinal envelope: top landing `1.80m` + flight run `4.06m` + far landing `1.80m` ≈ **`7.66m`**. The 7.7m stair-core depth is rounded and cannot be approved without resolving railing, nosings, landing geometry and slab openings.
- Two lanes each ≥`1.6m` clear plus separation and walls imply a stair-core width larger than `3.2m`; allocated 4.1m here is **PROPOSED**, to be measured against railing and wall thickness.
- Vertical headroom is **not established** by these equations; a real longitudinal section, overhead cut-outs and camera/character swing tests are required.

**Construction rule:** The rear stair shaft must not cut through an unmodeled ceiling or bookshop floor. The lower returning flight approaches the HQ wall around `Z≈18` from the rear. The upper flight moves toward `+Z`; after the U-turn the lower flight moves toward `-Z`, entering a valid basement opening. All landings have distinct X/Y placements and fully sealed/cut structural surfaces. Use actual Blender Boolean openings at each threshold.

## 4. Concept circulation diagram — REVISED V1.1

**Topology only; not a scaled engineering floor plan:**

```text
Street, Y=0, Z<0
  ↓ +Z
Bookshop, X[-6,+6], Z[0,18], Y=0
  └─ rear/right shelf at Z≈18
      └─ concealed vestibule Z[18,20], Y=0
          └─ U-stair core Z[18,25.7]
              ├─ upper flight: +Z, 15 risers (to Y≈-2.60)
              ├─ far turning landing: Z≈24…25.7
              ├─ lower flight: -Z, 15 risers (to Y=-5.20)
              └─ lower landing and threshold near Z≈18, facing -Z
                  ↓ enters beneath bookstore
DedDrop HQ, X[-11,+11], Z[-1,18], floor Y=-5.20
  ├─ entry near Z≈17 (player faces toward -Z)
  ├─ command center **under main shop footprint**
  ├─ left-side workstations / right-side server bank
  ├─ lounge off route
  └─ original DedDrop logo focal wall at Z≈-1
```

Player must return along precisely the reverse route, never via a mandatory teleport. Optional shelf-closing rules must preserve interior return; for the first slice, **leaving the shelf open is a PROPOSED default**, not an already approved final mechanic.

### Gameplay route and spatial review

The world design **requires** a real under-store HQ; the concrete numeric values remain draft inputs to a Function-gate engineering plan. Review layered orthographic `street/bookstore floor`, `basement floor`, `stair cutaway section`, and a reflected ceiling plan. Confirm the actual door swing/shelf slide, stair support, ceiling/head clearance and collider envelope; then approve final coordinates before detailed art production.

## 5. Surface A — exterior and bookstore

### A.1 Exterior: setting and art direction

- Old European-style masonry streetscape, narrow urban block, neighbouring storefront facades, stone pavement and discreet street furnishing.
- Bookshop storefront in **deep heritage green** with warm metallic lettering (name undecided), real glass display windows and a double-leaf or equivalent entrance.
- Entrance apron must show a clear destination into the shop. **Proposed unobstructed main doorway width: 2.40 m**, subject to facade composition and architectural review.
- Surrounding street is a compact authored set, not a traversable city-wide open world.
- World boundaries blend through intentional geometry, occlusion and background composition; the player cannot walk outside the developed area.

### A.2 Bookshop interior: layout

**Z 0–5 m:** storefront/window display and public arrival. Shop signage, visible book collection, door swing clearances.

**Z 5–12 m:** two-sided merchandising plus clear central public aisle. Tall bookcases anchored to actual wall/floor contact, a reading table off the primary movement path, lamps, period details and book variation.

**Z 12–18 m:** back-of-shop cashier/storage cues, plausible rear book shelving, mysterious interaction clue integrated into one apparently normal shelf.

**Navigation rules:**
- **PROPOSED** primary aisle clear width `≥2.2 m`, expanded at turns and near the entrance.
- **PROPOSED** secondary exploration clear width `≥1.6 m`, verified against character width and third-person camera.
- No book tower, desk, pot or decorative crate blocks the story route.
- Props that can be approached must be visually grounded; physical support contact and collider alignment are mandatory.
- Bookshelves are dense enough to look inhabited; avoid repeated empty modules or obviously cloned book patterns.

### A.3 Bookshop hero shot

The initial frame should clearly communicate the green storefront, real shop depth and the controllable character. Strong exterior/window lighting contrasts with warm practical fixtures inside. The secret shelf must not advertise itself with overt neon branding.

## 6. Transition B — secret bookshelf and staircase

### B.1 Secret mechanism design

**PROPOSED:** A distinctive book acts as the hidden lever, triggering a **sliding bookshelf** located at the back-right rear wall.

**Reveal state model:** `LOCKED/UNKNOWN → DISCOVERABLE → TRIGGERED → OPENING → OPEN → OPTIONAL CLOSING`. The design may allow the mechanism to remain open during V1, but collision and feedback must always match its visible state.

**Interaction behavior:**
1. Within a readable proximity, `E — Inspect` appears.
2. Activation plays a short book/lever motion and restrained mechanical feedback.
3. The shelf slides with a visibly credible track/hinge mechanism; books move as part of the same asset group.
4. The **real Boolean-cut opening** behind the shelf becomes visible.
5. A clear floor-level threshold takes the player to a service vestibule.
6. Collision for the passage is enabled only when the clear aperture is actually accessible.
7. Repeated `E` inputs during an animation cannot duplicate events or desynchronise visual/collider state.

**PROPOSED rear hidden opening:** `1.6 m` clear width, `2.35 m` clear height. This intentionally differs from the default generous public arrival width because the portal must appear concealed; the smaller aperture is a **documented functional exception**, subject to live camera clearance testing.

### B.2 Vestibule and stairs

- A real service passage reveals the start of underground utilities: painted conduit, damp concrete, metal rail, conduits and safety/practical lighting.
- **PROPOSED** staircase is a U-return with two parallel 15-riser flights, a far turning landing, upper/lower landings at different elevations and separate real geometry.
- Proposed total descent **5.20m = 30 risers × approximately 0.1733m**. Each 15-riser flight has a **candidate** ~4.06m horizontal run (14 intermediate treads × 0.29m); the envelope including landing areas is ~7.66m. Confirm tread/riser count and stair geometry in the dimensional engineering section.
- The **upper** flight travels toward `+Z`; the **lower** flight comes back toward `-Z` and enters the HQ at about `Z≈18`, genuinely *beneath* the shop. No straight continuation into an annex at `Z=28…47`.
- Flight geometry, headroom, landing lengths and railing must be modelled and independently audited before acceptance.
- **PROPOSED** unobstructed stair width `≥1.6 m`; landing turning clearance must accommodate the real camera and character animation envelope.
- Character locomotion follows tested stair surface and rails; camera automatically reduces boom length near obstructions to avoid wall clipping.
- A descending character must remain observable: luminance gradually changes from amber into cold blue, then cyan/magenta accent lighting at the HQ threshold.
- Passage must work in both directions. No player fall-through, ceiling clipping or unwanted shortcut outside collision boundaries.

### B.3 Reveal experience

Use **one short optional cinematic cue** as the player approaches the last flight. It may look toward the illuminated HQ entrance, but **should not force a long unskippable cutscene**. Preserve player agency and return to the follow camera promptly.

## 7. Underground C — DedDrop HQ

### C.1 Spatial identity

A single memorable industrial room with connected functional corners, not multiple isolated sets or decorative rooms that cannot be entered.

**Size:** PROPOSED **22m × 19m**, footprint `X=-11…+11`, `Z=-1…18`, **floor `Y=-5.20m`**, clear height **4.40m**, ceiling underside `Y=-0.80m`. The bookstore footprint is completely within this projected basement; the command center sits directly below the store. Additional wing space is lateral and frontal, not a separate HQ behind the site.

### C.2 Zone plan

| ID | Proposed area | Use and visual content | Primary gameplay |
|---|---|---|---|
| HQ-01 | Arrival `Z≈14…18`, entering from rear stair threshold | Utility threshold and deliberate view toward negative Z | First reveal |
| HQ-02 | **Under-bookshop core**, `X≈-4…+4`, `Z≈6…14` | Command tables/screens with preserved line of sight | Explore/inspect |
| HQ-03 | Left wing `X≈-10…-4`, `Z≈4…14` | Hacker workstations and tools | Optional terminals |
| HQ-04 | Right wing `X≈+5…+10`, `Z≈4…14` | Server cabinets and network panels | Inspect system |
| HQ-05 | Right-forward corner `X≈+4…+10`, `Z≈0…5` | Lounge, tools, crates and posters, outside main lane | Optional lore |
| HQ-06 | **Forward/far focal wall** `Z≈-1`, centered near `X=0` | Dedicated display for unaltered full DedDrop image facing incoming player | Hero identity |

**Hero hierarchy:** the large, original DedDrop artwork on the far wall is the major identity read. Central workstations may be visually rich but must not block its silhouette from the primary arrival camera. Place the brand panel high enough and reserve sight lines; validate at runtime from real player viewpoints.

### C.3 Architectural style

- Concrete structural shell and believable beam/column relationships.
- Exposed ducts, cable ladders and fixtures attached to real support.
- Wall-mounted graphics and device panels that do not masquerade as traversable doors.
- Industrial wear with intent: edge damage, stained concrete, varied roughness and controlled graffiti.
- No visual overload at the point of arrival; clustered visual detail increases toward workstations and technical corners.
- An asymmetrical layout is intentional and must be documented; repeated fixture alignment should follow architectural bays rather than random scatter.

### C.4 Lighting

- Layered cyan/magenta accent light near digital stations; neutral/low amber utility light for material readability.
- Static light where practical; very limited shadow-casting dynamic fixtures.
- Emissive displays must not wash out nearby geometry.
- Logo illumination comes from **external fixtures around an unchanged image plane/panel**, not recolouring or changing the logo texture.
- Main focal area and passage exits remain perceptible even at lowest quality preset.

### C.5 World interaction

P0: arrive, traverse, return, **see the original logo without pressing a key**; optional identity-wall lore inspection is **P1**.  
P1: a small set of workstation screen power-on interactions, sound cues or lore displays.  
P2: additional environmental sequences.

Do not implement simulated real-world intrusion functionality as part of the ambient hacker-themed interactions.

## 8. Logo integrity and asset provenance — non-negotiable

The actual uploaded source is a **JPEG image** with a skull/envelope symbol, full **DedDrop** lettering, magenta/cyan paint and a black code/gridded backdrop. The **entire image rectangle** is part of the approved artwork.

**Verified source SHA-256 (current uploaded file bytes):**

`b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`

Canonical source in the repository at implementation time, **proposed path**:

`public/assets/brand/deddrop/deddrop-logo-original.jpeg`

**Rules:**
- Copy the uploaded file **byte-for-byte**; confirm SHA-256 after copying.
- Keep original aspect ratio; use letterboxing/padding if target display proportions differ.
- Never crop out the black background, graffiti, grid, skull, lettering or spraypaint.
- Never redraw/vectorize, upscale via AI, recolour, alter typography or manually erase elements.
- Place as a texture on a properly proportioned planar display, wall print or electronic panel. Adjust surrounding geometry/light fixtures rather than changing logo pixels.
- Do not create a “simplified variant” for decals or icons without separate approval.
- Build/tests should verify both source hash and aspect-ratio display configuration.
- Rights/licensing status should be confirmed before public commercial use; asset provenance is not an assertion of trademark ownership.

## 9. Structural openings schedule (PROPOSED)

Each structural aperture must be declared and cut through its actual wall substrate in Blender. Decoration, trims and signage are separate.

| Opening ID | Location | Type | Clear size | Destination | Runtime rule |
|---|---|---|---|---|---|
| OP-EXT-01 | Front facade `Z=0` | Double entrance door | `2.4 × 2.6 m` | Exterior ↔ bookshop | Walkable when open |
| OP-EXT-02 | Front facade, left | Window | Confirm in elevations | Street view/display | Non-traversable |
| OP-EXT-03 | Front facade, right | Window | Confirm in elevations | Street view/display | Non-traversable |
| OP-SEC-01 | Back-right `Z≈18` | Concealed doorway | `1.6 × 2.35 m` | Bookshop ↔ service vestibule | Shelf/door state drives collider |
| OP-STAIR-01 | Rear service core | Stair well aperture | Per stair design | Vestibule ↔ lower stair | Permanent travel path |
| OP-HQ-01 | **Basement rear wall `Z≈18`**, near returning lower stair landing | Main HQ threshold facing **-Z** | PROPOSED `2.4 × 2.5 m` | Stairs ↔ basement **below bookstore** | Walkable |

**Engineering requirements:** real reveal depth, lintels, jambs, sill/threshold where applicable, structural thickness and collider matching. Exterior windows require full glazing/reveals and outside views.

## 10. Player circulation and camera contract

- **Spawn PROPOSED:** `(X=0, Y=0, Z=-6)` facing the bookstore.
- A user who chooses the primary route must not need to climb on furniture or squeeze between collision meshes.
- Third-person locomotion: WASD, Shift, E; idle/walk/run/turn and stair movement.
- Camera orbits around the player and zooms, with an occlusion-aware boom and smaller safe range in the vestibule/stairs.
- **PROPOSED** camera vertical FOV `60°`, default shoulder/behind-camera radius `3.0–3.5 m`, reducing dynamically near obstacles. Final parameters require browser testing.
- Hero entrance view should reveal the HQ without moving the camera through a wall.
- Primary camera and fallback are tested across `1440×900`, `1920×1080`, and narrower viewports.
- Maintain sufficient clearance for the **whole animation envelope**, not only a capsule collider.
- Collision channels: structural, interactable, decoration; purely decorative cables must not cause erratic navigation.
- Return route and restart/recovery spawn must always be possible.

## 11. Asset family and placement requirements

| Family | Examples | Authoring principle |
|---|---|---|
| Structural shell | floors, walls, ceiling, joists, stairs | Procedural/sealed Blender mesh, correct thickness |
| Bookshop furniture | bookcases, cashier, reading table | Reuse modular units, varied silhouettes and contents |
| Book content | books, stacks, magazines | Instancing/texture variation; no floating props |
| Secret mechanism | sliding bookshelf, book lever, guide tracks | Functional animation pivot and collider IDs |
| Passage support | railing, lamps, cable conduit | Mounted and collision-audited |
| HQ furniture | command table, chairs, shelves, lounge sofa | Orient to intended use; preserve player lanes |
| Electronics | monitors, server racks, keyboards, network panels | PBR + controlled emissive, realistic scale |
| Infrastructure | pipes, ducts, cable trays | Mounted to surfaces; keep headroom |
| Environmental storytelling | stickers, graffiti, posters, crates | No real-world misleading traversal cues |
| DedDrop brand | **exact original JPEG** | Source hash lock, preserve complete artwork |
| Character | hooded, masked operative | Original rig; gameplay animation alignment |

Each custom prop needs an asset manifest entry: ID, use, dimensions, orientation/front, attachment face, placement, polygon/texture budget, visual reference, acceptable rejection criteria and licensing provenance.

Avoid paid AI 3D generation until prop images, layout and credit budget receive explicit approval.

## 12. Material and light language

| Environment | Primary materials | Lighting language | Sound ambience |
|---|---|---|---|
| Street | stone, masonry, painted timber, glass | Daylight, natural facade shadows | City movement |
| Bookshop | varnished timber, aged paper, brass | Warm amber/tungsten and window daylight | Room tone, pages, timber footsteps |
| Hidden zone | old brick, rough concrete, metal tracks | Diminishing amber, practical strips | Mechanical movement, echoes |
| DedDrop HQ | rough concrete, brushed steel, wiring, screens | Cyan/magenta accents, restrained utility fill | Server hum, ventilation, electrical detail |

Use plausible roughness and contact shadows. Accent neon cannot replace basic readable illumination. Fixture source placement must match light bake/runtime manifests.

## 13. Streaming, asset budgets and runtime behavior

World continuity does not require keeping every high-resolution asset fully resident:

- Load a playable surface zone first, then prefetch the service core and HQ as player approaches.
- Render complex underground zones only when potentially visible.
- Separate collision/navigation from cosmetic LOD changes; gameplay colliders stay consistent.
- Compress textures where supported; reuse instanced bookstore books/monitors/cable modules.
- Implement Low / Medium / High fidelity without varying world topology.
- Track per-zone triangles, material count, draw calls, textures, GPU memory and startup payload.
- Set hard numeric budgets **after profiling** on representative target hardware and publish in `PERFORMANCE_BUDGET.md`.
- Display a meaningful loading/fallback state for unsupported GPUs or failures.

No claim of 60 FPS or native-AAA parity is accepted without recorded real-browser testing.

## 14. Production review gates

### Gate A — FUNCTION (before paid modeling)

Required evidence:
- Approved brief for surface, transition and HQ.
- Conceptual route, scale, scene symmetry/asymmetry strategy and hero focal hierarchy.
- Grayscale engineering floor plans and reflected ceiling plans **derived from actual geometry** (not this text topology sketch).
- Wall elevations for entrances and secret opening, real opening schedule and cutting-mask contact sheet.
- Production camera, character/collider envelope, route widths, prop manifest and budget.
- Explicit approval by product owner.

### Gate B — FORM (before export)

Required evidence:
- Continuous, thick, sealed building substrates and validated Boolean openings.
- Blender scene with accepted props in believable contact with floor/walls/ceiling.
- Collisions and measured clearances; world-space intersection audit.
- Four corner reviews, centre-up ceiling plus two opposed ceiling views; stair/hero/entrance renders.
- Silhouette, hierarchy, camera visibility, material and provenance review.
- Explicit approval.

### Gate C — RUNTIME (before deployment)

Required evidence:
- Actual browser-captured scene with loaded geometry, textures, environment, lights and interactions.
- End-to-end walk-through (including return route), reliable secret mechanism, no fall-through or camera clipping.
- Logo hash/aspect verification.
- Low/Medium/High configuration QA and measured performance on target hardware.
- Explicit approval.

**Gate failure blocks the next stage.** Proxy previews do not prove real browser/runtime quality.

## 15. World-specific acceptance criteria

**Surface**
- [ ] Street spawn and storefront legible.
- [ ] Functional front entrance with visible interior.
- [ ] Warm, detailed bookshop with plausible shelf/contact geometry.
- [ ] Clear route to the hidden shelf and navigable return route.

**Secret access**
- [ ] Correct wall aperture, not a decorated solid wall.
- [ ] Book/lever interaction works; shelf visibly opens.
- [ ] Collider follows mechanical state.
- [ ] Player can descend, reverse and climb back with no clipping.
- [ ] Real headroom, landing and rail clearance verified.

**Headquarters**
- [ ] HQ accessible by foot from surface in the same connected world.
- [ ] Command, workstation, server, identity and lounge zones legible.
- [ ] Visual clutter does not hide exits, logo or movement paths.
- [ ] Original complete DedDrop image used with unchanged bytes/aspect.
- [ ] Runtime lighting preserves readable materials and safe navigation.

**Technical**
- [ ] Scene, collision and render assets align to metre-based coordinates.
- [ ] No gameplay-breaking geometry leaks, inaccessible openings or softlocks.
- [ ] Real browser snapshots demonstrate designed camera views.
- [ ] Performance budgets and licensing manifests have been approved.

## 16. Dependencies and deliberate non-goals

**Required next:** Art Direction (`ART_DIRECTION.md`) for style calibration; Technical Architecture (`TECH_ARCHITECTURE.md`) for streaming, assets, physics and interaction integration; Character Specification; executable room briefs, opening masks, floor plans and prop manifests.

**Not in this document:** generated images, Blender scene, actual asset meshes, level deployment, paid generation, NPCs, multiplayer, combat or a full open city.

## 17. Items to approve before the function gate

1. Proposed scale and rear-of-bookshop floor plan.
2. Book-triggered **sliding** secret shelf versus a hinged shelf.
3. U-shaped stair solution, headroom and clearances after a dimensional engineering layout.
4. Far-wall placement of the **original** DedDrop artwork as the main HQ brand hero.
5. Optional naming and signage for the publicly visible bookstore.
6. Reference viewport and performance-device profiles.

**Current decision:** The narrative and previously approved scope remain unchanged; the spatial design is a documented **proposal**, awaiting layout review before any 3D construction or repository changes.

## 18. Cross-artifact correction record (V1.1)

- **AC-AUD-001:** Resolved at **concept level**: HQ footprint `X[-11,+11]×Z[-1,18]` encloses bookshop `X[-6,+6]×Z[0,18]` and prioritizes the command core below the store.
- **AC-AUD-002:** Resolved by **candidate** floor `-5.20m` and clear ceiling `4.40m`, with a non-overlapping 0.80m structural allowance. Structural feasibility **not** certified.
- **AC-AUD-003:** Updated stair concept to 30 risers / 2×15 flights / U-return, but detailed staircase, landings, collision, slab penetration and headroom validation remain **OPEN at Function/Runtime Gate**.
- **AC-AUD-013:** On-wall unchanged original logo display is P0; optional lore pop-up is P1.
- **Approval distinction:** User approved **under-store geometry intent** and roomy/high HQ. Numeric coordinates remain PROPOSED; no 3D gate has passed.
