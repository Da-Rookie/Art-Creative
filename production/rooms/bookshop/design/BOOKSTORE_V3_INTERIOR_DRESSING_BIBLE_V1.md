# DedDrop — Bookstore V3 · Interior Dressing & Microdetail Bible V1
**Date:** 2026-10-20  
**Status:** OWNER-APPROVED M2 BOOKSTORE V3 DETAILING DESIGN (`DEC-021`, 2026-10-20) · NO MESH / NO BLENDER EXECUTED / NO RUNTIME CHANGE  
**Owner approval:** The Bookstore V3 placement already feels like a real shop. Product Owner explicitly confirmed **“Approve M2 Detailing Bookstore V3.”** This accepts the established zoning, the 20 anchor placements, the open entrance-visible reading corner and the 50 detail families as **design targets**, not each final authored asset, texture, paper cover, Blender Form or browser Runtime gate.

## DEC-023: active 3D blockout coordinates supersede old left/right wording

Owner directed a connected Stair V3 replacing old positions. Keep the **same 12×18m bookstore, 20 fixture functions and 50 detailing groups**, but **mirror Bookstore X coordinate placements** to make cashier/reading corner appear on the player's LEFT and the secret passage appear on RIGHT when entering from street toward +Z. Thus cashier world +X≈4.35, open reading world +X≈4.72, rear secret bookcase/aperture world X=-4.55; the shelf now slides **+2.15m X** and reveals an actual stair V3 upper landing at X=-4.55. The stair continues to the HQ V2 lower arrival X=-2.45, not an old disconnected portal.

The machine-readable `bookstore-v3-layout-proposal.json` is authoritative for current fixture positions, and `production/rooms/passage/design/stair-v3-connected-blockout.json` for active staircase meshes/colliders. Older SVG floorplans/left-right references must NOT be interpreted as live Blockout V3 coordinates. This is a spatial blockout revision, **not** final Form/Runtime or full-detail mesh approval.

## 0. Governing design and change boundary

Sources: `docs/PRD.md` FR-004–009, `docs/WORLD_DESIGN.md` §5, `docs/ART_DIRECTION.md`, `docs/DECISION_REGISTER.md` M2 A–D, `production/M2_BOOKSTORE_SPATIAL_REDESIGN_V2_DRAFT.md`, and `production/rooms/bookshop/design/bookstore-v3-layout-proposal.json`.

**Do not move** the V3 shell (12 × 18m), entrance, two window openings, 20 furniture fixtures, open/entrance-visible left-front reading corner, cashier in the rear-left, rear-right concealed bookcase, 2.5m nominal spine, or reserved slide/shelf sweep. Do not change the approved secret trigger, -2.15m shelf slide, or bidirectional passage. No visible DedDrop identity above ground. The public bookshop name is still TBD. This spec adds **dressing to existing anchors**; no new spatial furniture is approved here. If a prop genuinely needs extra floor area, it must go through a separate M2 floorplan delta review.

**Narrative:** an independent European-vintage neighborhood bookstore that has been operating for years. Warm, inviting, somewhat eclectic, but run by somebody who knows their inventory. It must feel like a functioning **retail bookstore first**, with a discreet rear anomaly discovered only through exploration.

## 1. Realism principles (mandatory in future authoring)

1. **Operational truth:** every object has a retail reason: display, browsing, storing, selling, wrapping, reading, cleaning, repairing or stocktaking. No generic scatter for decoration.
2. **Taxonomy:** shelf content matches each bay's genre. Book sizes, paper weights and display orientation respond to genre. Do not scatter identical books across every shelf.
3. **Designed imperfection:** aligned shelving and organized categories; variation within sections. Mild hand-wear, gravity and paper slouch; never randomized chaos.
4. **Evidence of routine:** a chair cushion creased from use, a half-processed restock bundle behind the cashier, an open catalogue, a replaced paper label and slightly polished drawer handles—not dirty/abandoned ruins.
5. **Contact and load:** stacked books sit on surfaces and support each other; bookmarks emerge from actual pages; floating items, unsupported frame props and impossible stacks fail review.
6. **Perceived scale:** the visitor must read book titles/price labels at near distance, visible silhouettes at medium distance, and composition/lighting at far distance. Close-up detail is selectively concentrated, not universally expensive.
7. **No accidental gameplay change:** dressing must preserve each V3 movement zone, cashier queue, camera sight line and secret-shelf complete swept volume. Small objects have no individual physics colliders.

## 2. Spatially anchored storytelling and contents

The machine-readable companion `bookstore-v3-dressing-manifest.json` enumerates the **50 owner-approved M2 design groups** by the **existing V3 fixture IDs**; individual prop placement transforms and actual geometry remain unbuilt and await blockout/Form review.

### A · Shopfront and entry · ENT-01, WIN-L01, WIN-R01
- **ENT-01:** recessed textured coir mat with irregular compression at footfall center; subtle timber threshold wear and a restrained door-side interior notice *mounted to existing joinery*. Keep walking surface flush and entrance clear; don't invent a second door or block sight lines.
- **WIN-L01 — travel & culture:** a mini-curated set of atlases, pocket travel writing, illustrated guides, one opened double-page spread on a sloped invisible display support that must later become a physical bookstand, and small handwritten selection cards. A display is **deliberate**, not a random vertical book wall.
- **WIN-R01 — featured editions:** a distinctly different composition: clothbound editions, one face-out jacket, compact stepped piles, one card explaining the month's curator selection. No repeated mirrored stock from left window.
- Sunlight fades **window-facing jackets and wood**, not every shelf in the same way. Window glass carries subtle fingertip traces near hand height and fine mineral spotting at edges, not opaque dirt.

### B · Reading corner: open, immediately recognizable · READ-01, READ-02, READ-03
- Preserve two slightly angled upholstered chairs and shared low tea table at their existing anchors. The room reads as inviting **from the entrance**; no floor divider, tall partition, standing lamp or book tower across the entrance-to-corner sightline.
- **READ-01/02:** distinct but coordinated upholstery tone, piping, wooden feet, gently compressed seat cushions, tiny seam irregularity; one folded throw on a chair arm only if it doesn't camouflage the silhouette.
- **READ-03:** one *readable open book* with plausible spine curvature and 2–3 visible page layers, one closed volume with paper bookmark, ceramic cup on a coaster **away from paper** (optional), a small brass or wood-based reading light tied to the existing LGT-04 concept; no cluttering the entire tabletop.
- Under-seat textile: if a rug already belongs to the approved zone, layer pile direction and slightly darkened high-contact points without changing its footprint. Footprints remain clear for character/camera.

### C · Six perimeter library bays · LIB-L01/L02/L03 + LIB-R01/R02/R03
This is the **visual credibility engine**: six bays, six identities.

| Fixture | Genre/organization | Specific visual behavior |
|---|---|---|
| LIB-L01 | Travel and culture | Mostly medium paperbacks; a few tall atlases on reinforced low shelves; shelf-edge handwritten country/region subdivisions. |
| LIB-L02 | Literature classics | Aged clothbound spines, mixed modern reprints, a continuous small-series run plus gaps where sold copies were removed. |
| LIB-L03 | History and biography | Wider hardbacks, some dust jackets with restrained wear, a small staff recommendation card backed by a bookend. |
| LIB-R01 | Science and design | Technical trade paperbacks, different-width monographs, intentional genre dividers; no fake glowing electronics. |
| LIB-R02 | Art and photography | Oversize illustrated books low for believable weight, face-out feature on supported shelf, taller vertical intervals. |
| LIB-R03 | Contemporary fiction | Higher turnover, brighter recent jacket colors, short featured sections and repeated author series in order. |

**Authoring density target:** approximately **100–180 visible book volumes per wall bay**, depending on shelf partitions; overall shelf capacity and exact count remain to be checked after designed shelf interiors exist. Fill ~70–85% of usable shelf run so gaps, labels, bookends and occasional facing books feel natural. Several shelves can be notably fuller than others, but not all identical.

**Physical organization:** heavy/oversize books lower; shelf heights adapt to real covers; 1–2 deliberate face-out titles per bay where support makes sense; some runs sorted alphabetically/series, not rainbow gradients. A small run of books may lean against a sturdy bookend, never hover or intersect the next run.

### D · Browsing islands and feature table · ISLE-L01, ISLE-L02, ISLE-R01, FEATURE-R01
- **ISLE-L01 — curated fiction:** double-sided, compact editions and 1–2 short face-up piles; shelf-edge genre labels.
- **ISLE-L02 — mystery/poetry:** visibly different rhythm, slender volumes mixed with hardback mystery sets; one lightweight “staff picks” card attached to a shelf, not a large aisle obstruction.
- **ISLE-R01 — architecture/design:** mixed large-format books at **low stable levels**, smaller field guides higher; intentional size gradients.
- **FEATURE-R01 — illustrated feature table:** one hero book propped on an actual bookstand in eventual Form stage, nearby stacked editions grouped by title, signed-edition note only if justified, 1–2 modest price placards. Leave enough surface negative space so the featured title reads as a curated display.
- Islands aim at **80–140 visible volumes each** as a starting density band, with variation by height and usable levels. Do not randomly rotate entire books; small tilt for select worn paperbacks only.

### E · Checkout and daily business · CASH-01, CASH-02, STOCK-01
- **CASH-01 front-facing customer side:** a service bell (optional), carefully framed payment notice and a visible price/checkout area. Avoid overfilling the transaction surface.
- **CASH-01 employee side:** functional cash register or compact POS plus cash drawer, short thermal receipt roll, barcode scanner, compact card terminal, two pens, order ledger with a dated page, inventory slips, wrapped gift sample, folding bone, paper tape, string, scissors stored handle-up, tissue wrap and a small stack of paper bags. This is **operationally arranged**: tools in easy reach, bags below/behind, cutting tools away from the public edge.
- **CASH-02:** honest stool wear, visible footrest and upholstery/wood contact; don't block staff pocket.
- **STOCK-01:** labeled cartons sized to the cabinet, spare barcode/price-label rolls, delivery docket, a few backup books grouped by arrival batch and clean storage. Keep the cabinet door swing hypothetical until modeled; no box sitting in the main aisle.
- Price tags have a consistent store typography system and **one coherent currency/locale** when chosen. Do not invent a public brand name or fake licensed covers.

### F · Rear rare books and the hidden clue · ARCH-01 + existing secret shelf
- **ARCH-01:** sparse, carefully curated archive: leatherbound/clothbound books, edition numbers, modest museum-style description cards, book rests, occasional protective sleeves; lower fill (~40–60%) creates contrast with the retail stacks. Glass must have visible thickness, hinges, lockset and real backing—not a magic floating front sheet.
- Rear-right hidden shelf remains a normal continuation of the historical joinery. Ordinary spine patterns mask a **single subtle interactive title**: slight finger-polished spine, modest shelf-edge wear, displaced dust shadow and tiny variation in pull grip. **No neon, DedDrop marks, or oversized glowing outline** in the physical set.
- Leave the **whole sweep bounding region** `X 1.45–5.5, Z 17.13–17.83` clear of independent ornaments and floor props. Any book fixed on the moving shelf follows the same authoritative transform in a future Form/Runtime implementation; nothing bridges the gap across the moving/fixed seam.

## 3. Book object library: a credible collection, not clones

**Candidate authoring sizes (metres, not final engineered meshes):**
- Pocket paperback: height 0.15–0.19, width 0.10–0.13, spine 0.012–0.035.
- Trade paperback: 0.20–0.24 × 0.13–0.17, spine 0.015–0.045.
- Standard hardback: 0.21–0.27 × 0.14–0.19, spine 0.020–0.055.
- Art/atlas folio: 0.28–0.36 × 0.22–0.28, spine 0.025–0.065.
- Rare volumes: individual dimensions; visibly thicker board covers and text blocks; avoid a uniform silhouette.

**Variation plan:** design **~24–36 reusable dimensional archetypes**, **~80–120 original/fictional title/jacket treatments**, and material variants by genre before production. These are **asset design targets, not a promise of unique modeled books**. Series retain coherent author/type systems. Face-out books demand authored cover readability; most background spines may use atlased/instanced treatments. Book text, artwork and typographic treatments must be original or properly licensed—no copied published book covers.

**Book construction:** separate cover boards and page block silhouette on hero models, endpaper color, cloth grain or jacket folds, believable spine radius, paper page-edge tonal variation, small spine creases. Dense shelves use visually optimized reusable geometry/atlases while maintaining credible irregular silhouettes.

**Shelf-run composition model:** roughly 65–80% vertical spines, 10–20% short supported stacks, 5–15% selective face-outs/bookends/gaps; percentages are *art direction heuristics per shelf*, not random generators. Avoid visible periodic repetition over neighboring shelf bays.

## 4. Microdetail matrix · where weathering belongs

| Material/object | Believable close-up detail | Where it happens | Never |
|---|---|---|---|
| Dark walnut/oak | wood pores, joinery/end grain, slight varnish thinning, rubbed corners | handle height, leading edges, chair arms, checkout front | uniform noise/distress everywhere |
| Heritage green paint | fine brush texture, edge chips over primer, old screw repair | localized door trim, shelf ends | random large flakes on all walls |
| Aged brass | toned recesses, polished repeated-contact areas, fine directional scratches | handles, hinges, bell, lamp hardware | identical flat mirror-brass on every fixture |
| Paper | subtle uneven edges, jacket edge curls, folded corner on select open stock | readable books, checkout envelopes | perfect white slabs or every book deeply torn |
| Upholstery/rug | stitched seams, compressed cushions, directional pile, mild fading | chair seat/armrests, sun-exposed surfaces | perfectly identical chair wear |
| Glass | thickness, reflection hierarchy, mild smudges at touch points | display cabinet/glazing near grasp height | foggy dirty glass obscuring goods |
| Metal mechanisms | fittings, tracks, hinge plates, plausible seam shadow | concealed rear shelf *only where structurally supported* | exposed sci-fi motor in ordinary shop |
| Floor | footfall polish and irregular grain, edge transitions | main aisle and transaction approach | puddles or debris that imply abandonment |

Weathering maps depend on sunlight, gravity, hand contact and cleaning. The store remains well cared for. The vintage effect comes from **years of use**, not from wreckage.

## 5. Lighting and visual hierarchy (existing V3 light anchors)

Retain `LGT-01..03` warm pendants (~2850K), `LGT-04` reading lamp (~2700K), `LGT-05` checkout task lamp (~3000K) **as concepts**, subject to actual photometric tests later. Let the front glazing supply natural diffuse fill. Prioritize readable title spines, chair fabric and checkout surfaces without a uniform orange wash. Reserve brighter readable treatment for the featured table/reading corner and a subtler rear clue. Every pendant needs actual suspension/ceiling attachment in future Blender Form; no unsupported lamps.

**Five necessary player-view compositions to test at Form/Runtime:** threshold looking inward, threshold looking diagonally to reading corner, left/perimeter browsing aisle, cashier service viewpoint, rear archive/hidden shelf before interaction. Review exposure both from outside daylight and inside warm light; test screen-space tangencies with third-person camera.

## 6. Prop implementation tiers (visual design targets only)

- **Tier A — close-read hero (planned few dozens):** open reading book, selected window display covers, FEATURE-R01 cover, register/wrapping tools, a few archive volumes, secret interaction book. Real silhouette and tactile material variation, legible up close.
- **Tier B — midrange semantic repeats:** most book groups, shelf dividers, price tags, paper bags, chair construction. Original designed variation with batching, material atlases, limited draw calls.
- **Tier C — distant support:** most packed background spines, subtle screws, label cards and surface wear; atlas/normal/roughness details instead of separate geometry, aggressive distance culling where invisible.
- **Collision discipline:** walls, shelves, tables, seats, archive cabinet use simplified colliders after layout certification; tiny books, notes, cups, papers, handles and labels are presentation-only. Never compromise shelf animation/collider synchronization or traversal.
- **Quality parity:** Low/Medium/High reduce material resolution and microdetail density without moving furniture, removing interactive clue, changing collision or making empty obvious racks. Mobile camera may need distance-based detail selection.
- **Rights and cost:** all cover art, labels, textures and models must be original or licensed/provenance tracked. `DEC-021` permits progression to **Blender spatial/furniture blockout and browser owner review**, but this file alone does not authorize paid generation, purchases, unlicensed reference art, full-detail modeling before blockout approval, main merge or deployment.

## 7. Acceptance rubric for M2-to-M4 blockout and subsequent Form

The Owner has approved the **design intent** under `DEC-021`. The following checks must still pass through Blender blockout, close-up art verification, and real-browser review before claiming Form/Runtime acceptance:
1. **Function:** entering reads as a normal operating bookshop within 3 seconds; from the main entrance the open reading corner is unmistakable without an obstruction.
2. **Inventory:** all six wall bays have distinct catalogues and merchandising rules; a reviewer can explain why each book section exists.
3. **Retail operations:** cashier tools, storage and wrapping imply a real daily workflow, with no floating pieces or counter clutter.
4. **Close-up credibility:** in reading, checkout, rare books, and hidden shelf focal shots, book anatomy, materials, wear and contacts are plausible at third-person camera distance.
5. **Visual repetition:** no two adjacent shelf bays have the same visible run pattern; no identical hero covers duplicated within the main shot.
6. **Story logic:** secret clue is discoverable from reasonable proximity without obvious sci-fi signage or obstruction of shelf travel.
7. **Gameplay protection:** prop additions never enter protected navigation/queue/sweep regions, never narrow the approved corridors, and do not create phantom collisions.
8. **Review evidence:** prop-level contact-sheet briefs (isolated full-object references), annotated facade/interior elevations, ceiling anchor schedule and five camera-view composition reviews must exist **before Form**; tests in Blender/browser remain future and must not be marked PASS now.
9. **Provenance/performance:** documented asset sourcing and a realistic instancing/LOD plan; measured browser performance only after runtime assets exist.

### Current honest status

- **Owner-approved (`DEC-021`, 2026-10-20):** Bookstore V3 spatial arrangement, all 20 fixed furniture anchors, open entrance-visible reading corner and **all 50 microdetail/dressing design groups**. Approval is for M2 design direction only.
- **Document status:** M2 detailing direction **approved**: book contents, micro-props, material patina, stock differentiation, book variations and real-store operations. Precise individual mesh placement, artwork rights and final model quality are still subject to later review.
- **Not done:** Blender spatial blockout, final meshes, 3D asset production, actual Form/Runtime tests, performance benchmarks, changes to `src/world/layout.ts`, or physical/camera clearance tests. Design signoff is **not** a claim of completed Function/Form validation.
- **Next step:** author dimensionally faithful **Blender blockout** of architecture and the 20 furniture envelopes; keep 2.5m spine/secret shelf swept volume open, integrate into the existing Three.js world for desktop/mobile owner walkthrough, then request explicit **blockout approval**. Full microdetail model production follows that separate acceptance. Do not alter underlying V3 layout without owner direction.
