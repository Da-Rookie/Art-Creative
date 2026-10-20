# DedDrop HQ V2 — 16-Zone Interior Production Specification V1

**Status:** M2 HQ V2 OWNER-APPROVED DESIGN LOCK (2026-10-20), including glazed server partition and 1.30 m clear-width access door. Form, Runtime and final-detail production remain unapproved. **No 3D meshes have been produced by this document.**
**Date:** 20 October 2026  
**Primary sources:** `hq-v2-layout-proposal.json`, `hq-v2-microdetail-manifest.json`, `hq-v2-concept-floorplan.svg`, `hq-v2-concept-ceiling.svg`.  
**Baseline:** 22 × 19 m = 418 m²; HQ Y = -5.20 m; nominal clear height 4.40 m; 16 zones, 29 fixture anchors, 188 distinct microdetail groups. Coordinates are meters, X/Z on HQ level.

## DEC-023 spatial integration amendment (supersedes older arrival X, NOT HQ fixture arrangement)

**20 October 2026, active blockout-only revision:** The legacy right-side stair/HQ arrival was replaced by **Stair V3** to correct entrance-view handedness. The bookstore secret right-side opening now has world X=-4.55; lower stair/HQ door now world X=-2.45. The **HQ-01 arrival zone** is X[-4.30,-0.80]/Z[14.80,17.80], and **HQ-16 reverse-buffer** is X[-4.10,-1.15]/Z[15.45,18.00]. A clear rear crossover X[-3.90,3.65]/Z[15.85,17.75] leads from the new lower landing into the unchanged HQ-02 central circulation spine. This replaces any historical X=+2.45 HQ-arrival instruction in this document.

**Everything else remains:** all 16 named HQ zones and 29 furniture anchors (including 6 server racks at X=+8.85), all 188 design-only microdetail groups, the original full-image logo, and approved internal glazed server partition/1.30m door. A player emerging toward -Z sees server room on their RIGHT at +X. The updated machine-readable authority is `hq-v2-layout-proposal.json`; the only active passage source is `production/rooms/passage/design/stair-v3-connected-blockout.json`. Physics, camera, Blender Form and browser Runtime acceptance are still PENDING.

## Intent, design authority and strict locks

- **Product Owner explicitly approved this HQ V2 M2 detailing**, including all 16 zone intentions, 29 anchor placement targets and all 188 microdetail design groups. Verbatim: **“Approve detailing M2 HQ V2, termasuk partisi kaca dan pintu ruang server 1,3 meter.”** Decision: `DEC-020`, 2026-10-20. This locks the detailing design for Blender **blockout authoring and browser testing**, not a production-final rendered or individually licensed mesh set.
- HQ is physically below the Bookstore; reverse travel must remain genuinely possible along the approved stairs. Preserve OP-HQ-01 opening and all protected bands in source layout.
- **Original DedDrop logo locked:** unchanged `public/assets/brand/deddrop/deddrop-logo-original.jpeg` 1536×858, SHA256 `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`. Surrounding wall mural only outside exact image boundaries.
- **Internal glass server partition and 1.30 m clear-width west-side door are OWNER APPROVED for M2 design and next blockout.** Real hinge/swing placement, sufficient rack/service clearances and player/camera collision are NOT yet validated; revise only on documented blockout finding.
- Detail must express a reason for existence, reach, support, power, material, wear and maintenance. Not every zone should be full of clutter; some circulation zones deliberately stay empty.
- This markdown converts existing detail manifest to **Blender-authoring intent after future blockout review**, not a new procurement/license authorization.

## Room-wide material, storytelling, and gameplay language

Interior visual language: working industrial infrastructure with carefully localized cyan/magenta graphics outside the original art, warm inhabited lounge, cooler command floor, purposeful repair/storage marks. Every screen, map, chart, paper, label and sticker must be original or appropriately licensed. Equipment content is entirely fictional. Wear maps concentrate where hands, wheels, boots, tools, air and service interactions physically occur.

**Distance tiers:** A — composition and functional silhouettes readable from 3–6 m; B — furniture parts, interconnections, paper/device clusters readable from 1–3 m; C — bolts, ports, edge wear and other contact-level details from under 1 m. Tier priority comes from manifest; tiers are authoring tests, not a claim that all 188 groups require unique draw calls or high-poly meshes.

**Art assembly:** modular repeatable geometric assets for common fasteners/brackets/trays, procedural arrays/instances for books, ports and rack hardware, atlas/trim-sheet/decals for labels and wear, unique hero assets for command and original-logo wall. Use texture PBR appropriate for touch distance and platform LOD; no decoration may float without a physically explainable mount.

## HQ-01 — Arrival and first reveal

**Footprint:** X -4.3…-0.8 m; Z 14.8…17.8 m. (DEC-023 relocated rear arrival.) **Anchor count:** 0; **microdetail groups:** 8.

**Function / first impression:** Landing pertama harus mengungkap tiga arah cerita: operasi kiri, server kanan, identitas di depan. Threshold logam rendah tepat di sambungan konstruksi tangga; handrail punya cap, bracket, dan sambungan nyata. Tidak ada foyer palsu atau rak dekoratif pada mulut portal.

**Object grammar / placement / dependency:** Tandai wear sepatu di rute belokan, utility pictogram kecil di dinding, alarm tertutup, indikator arah kembali, panel servis dengan gasket/fastener, dan armatur netral yang benar-benar menempel struktur. Kekeruhan dinding tidak merata: touch polish hanya pada rail dan tepi yang disentuh.

**Materials / illumination / usage traces:** Beton porous matte, powder-coated metal dengan edge rub, acrylic light diffuser. Turunkan kontras adaptasi dari tangga ke HQ sehingga pemain tidak disilaukan; accent warna ruang harus terasa sebagai pantulan jauh, bukan neon lantai.

**Close-up and interaction acceptance:** Uji bukaan asli OP-HQ-01, 2,40 m × 2,50 m; pemain bisa masuk, berhenti, berputar lalu keluar dengan kamera aktif. Arrival tidak boleh menghalangi sightline menuju logo.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-001` Recessed industrial threshold | Low-profile metal transition plate from stair landing; protect clear opening. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-002` Boot-worn approach line | Localized traffic polish along genuine entrance turning path, not random dirt. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-003` Wall-side utility pictogram | Original fictional facility wayfinding, readable without branded spoilers. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-004` Ceiling welcome practical | Small neutral utility luminaire with physically supported housing. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-005` Emergency return indicator | Visual clue to stairs and reverse route; not a fake exit. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-006` Service alarm indicator | Fictional sealed panel with labeled housing, no live intruder tools. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-007` Stair handrail termination | Realistic anchored end cap; avoid isolated pole. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |
| `HQ-D-008` Visible acoustic change cue | Timber-to-concrete material and pipe/drip ambience transition, optional audio. **Place:** Do not place freestanding items in HQ-01/HQ-16 arrival and turning envelope. | A / structure-or-finish |

## HQ-02 — Protected identity sightline and main circulation

**Footprint:** X 0.55…3.65 m; Z 1…15.8 m. **Anchor count:** 0; **microdetail groups:** 0.

**Function / first impression:** Sumbu lintasan fisik X 0,55…3,65/Z 1…15,8; lebar nominal 3,10 m wajib tetap lapang. Koridor dibuat menarik dengan nat slab, ritme dinding/struktur, bayangan dan pandangan silang, bukan prop tambahan.

**Object grammar / placement / dependency:** Berikan variasi polish dari lalu lintas di lantai dan grime tipis dekat sambungan; tutup floor duct harus flush. Semua power/data lintas koridor masuk conduit tertutup atau service ceiling, tanpa kabel loose.

**Materials / illumination / usage traces:** Lighting wayfinding berasal dari lampu nyata di plafon dan spill area kerja; jaga logo tetap menjadi visual attractor, bukan signage sangat cerah atau UI floating.

**Close-up and interaction acceptance:** Uji dua arah dan turning karakter berikut camera orbit. Manifest sengaja berisi nol objek dekoratif freestanding untuk zona ini; jangan membuat collision prop.

**Microdetail note:** no manifest group by design; use finish/material detail and attached infrastructure only. Do not populate the play corridor with new free-standing props.

## HQ-03 — Central command control island

**Footprint:** X -4.3…-0.6 m; Z 6.5…13.3 m. **Anchor count:** 3; **microdetail groups:** 21.

**Locked anchor proposals (verify before Form):**
- `CMD-01` — Primary command desk; center X=-2.72 m, Z=9.1 m; footprint 3.05 × 1.6 m; proposed H=0.86 m; facing=north.
- `CMD-02` — Secondary data desk; center X=-2.7 m, Z=12.25 m; footprint 2.45 × 0.78 m; proposed H=0.82 m; facing=south.
- `CMD-03` — Tactical map table; center X=-2.8 m, Z=6.65 m; footprint 2.15 × 1 m; proposed H=0.86 m; facing=north.

**Function / first impression:** CMD-01 dua operator dengan tiga monitor dalam arm mount, dua seating envelope, keyboard/mouse, headphone, in-out tray; CMD-02 dual-display korelasi data fiktif, folder, stylus, cradle; CMD-03 table perencanaan rendah dengan map, dokumen, magnet dan task light. Semua tetap pada posisi jangkar JSON.

**Object grammar / placement / dependency:** Tambahkan bezel seams, screws, chair casters yang menyentuh lantai, molded plastic keycap, cable sleeve, underdesk power rail dan tray. Kabel mengikuti rute meja → underdesk cable management → lantai/ceiling service route, bukan menembus ruang kosong.

**Materials / illumination / usage traces:** Desk frame powder-coated, laminate matte, anodized display arms, mesh chair textile dan desk mat rubber. Headset pad punya compression, tombol sering dipakai lebih shiny, sudut meja terkena lokal edge rub. Warna layar adalah emission setempat, bukan sumber seluruh pencahayaan.

**Close-up and interaction acceptance:** Konten layar, notes dan papan operasi harus menyatakan cerita fiktif yang sama dan dapat diikuti dari dekat. Cek dua posisi duduk CMD-01, keyboard reach, chair pullback, jalur berjalan di sekitar tiga anchor, serta layar tak menutup logo.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-009` Primary triple-monitor assembly | Three varied-scale original fictional control displays with actual VESA mounts. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-010` Command workstation keyboards | Two ergonomic keyboard and pointer sets facing operator chairs. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-011` Dual task seating | Adjustable swivel chairs with worn arm pads and casters contacting floor. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-012` Mini network desk switch | Fictional service device with realistic cable connectors. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-013` Cable management channel | Wire basket/tray beneath rear desk edge; no hanging through walkways. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-014` Command headset dock | Two headset rests with one headset in use and one stored. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-015` Operator notebook | Timestamped fictional observation notes, pen and page tabs. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-016` Personal utility mug | Mug/coaster intentionally offset from keyboard and electronics. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-017` Desk edge contact wear | Tactile rubbed radius where operators rest forearms. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-018` Monitor light response | Restrained emissive treatment; no large cyan-room wash. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-019` Secondary display pair | Distinct dual screens with map/log split and correct support. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-020` Evidence folder stack | Labeled fictional reports with physical paper thickness. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-021` Annotation tools | Highlighters, sticky tabs, clipped index slips arranged by use. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-022` Portable device cradle | Tablet dock and charging lead routed to desk rear. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-023` Under-desk modest storage | Metal drawers for spare cables and paper, do not block knee room. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-024` Second task chair | Different chair use-wear to avoid copy-paste workstation. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-025` Topographic fiction map | Clearly original invented city/region diagram, not a real intrusion target. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-026` Transparent tabletop overlay | Protective nonfloating plate on properly supported table. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-027` Reusable annotation strips | Small clearly legible phase cards at table perimeter. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-028` Table power outlet | Flush safe outlet with under-surface routed lead. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-029` Overhead task distribution | Controlled warm/neutral pool of light, no freestanding mast. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |

## HQ-04 — Operations reference and planning

**Footprint:** X -4.3…-0.8 m; Z 3.5…6.3 m. **Anchor count:** 1; **microdetail groups:** 6.

**Locked anchor proposals (verify before Form):**
- `CMD-04` — Planning board panel; center X=-4.35 m, Z=4.7 m; footprint 0.1 × 2.4 m; proposed H=2.2 m; facing=east.

**Function / first impression:** CMD-04 adalah wall-mounted planning/status board. Pastikan wall/subframe faktual pada koordinat dekat X=-4,35/Z=4,70 sebelum Form; jangan membuat papan terapung atau stand baru di koridor.

**Object grammar / placement / dependency:** Layer data: project lane, jadwal shift, versi revisi, status issue fiktif, catatan kertas magnetik, post-it terseleksi, marker tray, penghapus, kabel layar jika panel digital. Tempatkan clips, tape corners, fasteners dan gasket secara struktural.

**Materials / illumination / usage traces:** Matte whiteboard plus glass anti-glare, paper fiber dan aluminum frame. Bekas tulisan hapus hanya di area yang dipakai; edge curl pada beberapa kertas, bukan semua.

**Close-up and interaction acceptance:** From 2–3 m baca hierarki status; from close range baca revision/story. Hindari copyrighted source, label intrusi nyata, dan refleksi yang membuat board tidak terbaca.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-030` Operations status board | Consistent original interface: devices online, tasks pending and low-key alerts. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / wall |
| `HQ-D-031` Large display mount and rear clearance | Steel wall supports with load path to concrete. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / wall |
| `HQ-D-032` Magnetic planning strips | Organized dated fictional schedules, not visual word salad. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / wall |
| `HQ-D-033` Replacement marker tray | Dry-erase pens and cleaning cloth resting in real track. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / wall |
| `HQ-D-034` Split screen calibration | Slight variation in panel brightness/edge reflections. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / wall |
| `HQ-D-035` Printed pin-up schedule | Taped original projects calendar tied to HQ desk tasks. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / wall |

## HQ-05 — Maker/analyst workstations west

**Footprint:** X -10.4…-7.4 m; Z 4…14.5 m. **Anchor count:** 3; **microdetail groups:** 18.

**Locked anchor proposals (verify before Form):**
- `WORK-A1` — Systems desk; center X=-9.2 m, Z=5 m; footprint 1.55 × 0.78 m; proposed H=0.77 m; facing=east.
- `WORK-A2` — Analyst desk; center X=-9.2 m, Z=9.1 m; footprint 1.55 × 0.78 m; proposed H=0.77 m; facing=east.
- `WORK-A3` — Radio and comms desk; center X=-9.2 m, Z=13.2 m; footprint 1.55 × 0.78 m; proposed H=0.77 m; facing=east.

**Function / first impression:** Tiga meja di sisi barat tidak boleh terasa kloning. WORK-A1 systems: telemetri fiktif, peripheral/service notes. WORK-A2 analyst: data panel, notebook, paper tabs dan reference sheets. WORK-A3 comms: headset, mikrofon meja, call log fiktif dan routing audio. Jaga anchor dan chair clearance.

**Object grammar / placement / dependency:** Per meja pilih monitor arms berbeda, input devices, coaster, charger, mouse mat, label cable, drawer, footrest dan lampu sesuai profesi. Desktop bertingkat: landmark device dulu, tools sering diraih di radius tangan, barang jarang di belakang; jangan random clutter.

**Materials / illumination / usage traces:** Black steel powder coating, engineered tabletop muted wood, deskpad textile/rubber, matte plastic peripheral. A1 bersih utilitarian, A2 ada wear kertas/map, A3 shiny frequent headset touchpoints.

**Close-up and interaction acceptance:** Uji keunikan siluet dari jarak 3 m, readability tugas dari jarak dekat, kursi bisa mundur tanpa memotong jalur, dan power/data terminated dengan aman.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-036` Low black-bezel dual monitor | Fictional network overview, fully invented endpoints. **Place:** Specific desk identity: Systems observer. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-037` Mechanical keyboard and pointer | One keyboard with distinct keycap wear. **Place:** Specific desk identity: Systems observer. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-038` Cable tester prop | Safely inert equipment resting on mat. **Place:** Specific desk identity: Systems observer. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-039` Printed rack status sheet | Rack labels consistent with server zone. **Place:** Specific desk identity: Systems observer. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-040` Personal dry-erase reminder | Short original text pinned to screen side. **Place:** Specific desk identity: Systems observer. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-041` Ergonomic chair marks | Subtle seat and caster wear, not a uniform scratch layer. **Place:** Specific desk identity: Systems observer. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-042` Single ultrawide display | Non-actionable abstract analysis dashboard. **Place:** Specific desk identity: Data annotator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-043` Graph tablet pad | Pen resting on worn tablet edge. **Place:** Specific desk identity: Data annotator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-044` Color-tagged archival notebook | Tabbed pages arranged by ongoing fictional case. **Place:** Specific desk identity: Data annotator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-045` Small reference lamp | Real base and cord under desktop. **Place:** Specific desk identity: Data annotator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-046` Ceramic mug on coaster | Away from active gear. **Place:** Specific desk identity: Data annotator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-047` Task chair cloth repair | Tiny mended seam visible only close up. **Place:** Specific desk identity: Data annotator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-048` Radio-style prop housing | Fictional comms panel with no real interception capabilities. **Place:** Specific desk identity: Comms operator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-049` Headphones on hook | Supported side mount with gently bent cable. **Place:** Specific desk identity: Comms operator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-050` Two-monitor split setup | Voice activity and event log in fictional interface. **Place:** Specific desk identity: Comms operator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-051` Paper briefing notes | Date stamps and agenda, no secrets or real target data. **Place:** Specific desk identity: Comms operator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-052` Footrest and chair | Correct ergonomic orientation toward comms rack. **Place:** Specific desk identity: Comms operator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-053` Under-desk cable loom | Perimeter routed, not crossing pedestrian path. **Place:** Specific desk identity: Comms operator. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |

## HQ-06 — Research/workstation bank interior west

**Footprint:** X -7.2…-4.65 m; Z 4…14.5 m. **Anchor count:** 3; **microdetail groups:** 18.

**Locked anchor proposals (verify before Form):**
- `WORK-B1` — Visual research desk; center X=-6 m, Z=5 m; footprint 1.55 × 0.78 m; proposed H=0.77 m; facing=west.
- `WORK-B2` — Developer desk; center X=-6 m, Z=9.1 m; footprint 1.55 × 0.78 m; proposed H=0.77 m; facing=west.
- `WORK-B3` — Forensics archive desk; center X=-6 m, Z=13.2 m; footprint 1.55 × 0.78 m; proposed H=0.77 m; facing=west.

**Function / first impression:** WORK-B1 visual research: monitor kalibrasi netral, tablet pen, color swatches, reference board original. WORK-B2 developer: laptop dock, dual UI fiktif, mechanical keyboard, notebook/debug notes. WORK-B3 forensics archive: scanner, paper index trays, tagged folders, evidence-like items sepenuhnya fiktif. Jaga ketiga anchor.

**Object grammar / placement / dependency:** Gunakan shelving/riser hanya bila tidak menutup pandangan dan dapat dijangkau. Dokumen setiap meja punya kode proyek konsisten dengan lore HQ; foto/screenshot harus aset asli. Semua perangkat punya power cable yang terhubung ke channel meja.

**Materials / illumination / usage traces:** Variasikan plastic/metal/wood, label paper fibers, screen color temperature dan task light. B1 paling netral untuk color fidelity; B2 cool technical; B3 sedikit lebih warm dan paper-heavy. Jejak penggunaan muncul pada stylus nib, keycap serta archive box edge.

**Close-up and interaction acceptance:** Enam workstation jika dilihat bersama HQ-05 harus langsung terbaca sebagai enam tugas berbeda; pastikan ergonomi, monitor facing, chair throw dan collision.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-054` Graphic display monitor | Design/visualization mock content; no real systems. **Place:** Specific desk identity: Visual researcher. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-055` Color swatch and calibration card | Original swatches clipped on supporting bracket. **Place:** Specific desk identity: Visual researcher. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-056` Drawing tablet | Pen dock and active working area. **Place:** Specific desk identity: Visual researcher. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-057` Photo book stack | Self-created design references only. **Place:** Specific desk identity: Visual researcher. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-058` Adjustable arm lamp | Joints, support and targeted pool. **Place:** Specific desk identity: Visual researcher. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-059` Chair/drawer rub marks | Physically located where contact occurs. **Place:** Specific desk identity: Visual researcher. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-060` Portrait-plus-landscape monitors | Fictional code-like text with readable UI hierarchy. **Place:** Specific desk identity: Software builder. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-061` Mechanical keyboard with wrist pad | Clean but used functional desk layout. **Place:** Specific desk identity: Software builder. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-062` Development board mock | Harmless electronics board displayed on antistatic tray. **Place:** Specific desk identity: Software builder. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-063` Cable-label strip | Wires accurately route toward under-desk channel. **Place:** Specific desk identity: Software builder. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-064` Checkpoint notebook | Project milestones and pencil on clipped pages. **Place:** Specific desk identity: Software builder. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-065` Desk chair and coat hook | Natural use without blocking rear egress. **Place:** Specific desk identity: Software builder. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-066` Three physical storage cases | Clearly fictional dummy asset catalogues. **Place:** Specific desk identity: Digital archivist. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-067` Tall document monitor | Catalog-oriented interface and queue list. **Place:** Specific desk identity: Digital archivist. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-068` Index-card file | Labelled source sheets with consistent numbering. **Place:** Specific desk identity: Digital archivist. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-069` Protective mat | Device rests above hard tabletop on soft support. **Place:** Specific desk identity: Digital archivist. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-070` Reading glasses case | Single humanizing prop on safe desk corner. **Place:** Specific desk identity: Digital archivist. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |
| `HQ-D-071` Marked chair wheels | Subtle tracked polished floor points. **Place:** Specific desk identity: Digital archivist. All props must stay on/under own 1.55×0.78m desk; no extra floor footprint. | A / desktop-or-seat |

## HQ-07 — Electronics maintenance bench

**Footprint:** X -10.4…-5 m; Z 14.6…17.5 m. **Anchor count:** 2; **microdetail groups:** 14.

**Locked anchor proposals (verify before Form):**
- `REP-01` — Electronics workbench; center X=-8.1 m, Z=16.3 m; footprint 3.4 × 0.85 m; proposed H=0.88 m; facing=south.
- `REP-02` — Bench tool chest; center X=-5.25 m, Z=16.65 m; footprint 0.8 × 0.55 m; proposed H=1 m; facing=west.

**Function / first impression:** REP-01 electronics ESD bench lengkap dengan grounded-mat visual, solder stand tersimpan, magnifier, pegboard anchored ke stud, task lamp, cable tester fiktif, komponen di magnetic tray; REP-02 tool chest, drawers, spare fan, cable ties, heatsink, gasket dan labeling inventaris.

**Object grammar / placement / dependency:** Setiap tool yang terangkat dari pegboard menyisakan footprint/slot kosong yang cocok dengan posisi alat di meja. Rak bawah berisi komponen berat; small parts pada bins, bukan bertebaran di lantai. Pertahankan clear working stance.

**Materials / illumination / usage traces:** Rubber ESD matte, phenolic laminate, galvanized steel shelf, ceramic tray, metallic tool roughness. Burn/solder mark sangat terbatas pada mat pelindung, bukan dekorasi bahaya di semua tempat. Task lighting fokus area inspeksi; perangkat ventilasi/duct punya dukungan.

**Close-up and interaction acceptance:** Uji pegboard bracket, tool-mat contact, bench ergonomi, laci tarik dari sisi yang mungkin, data/power bukan spaghetti, dan jalur pemain tetap aman.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-072` Antistatic worktop | Grounding mat and clearly visible usable bench surface. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-073` Precision driver organizer | Different driver dimensions in real mounted caddy. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-074` Soldering station prop | Unpowered/cold fictional repair context, safe rest bracket. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-075` Helping-hands stand | Small clamps touching bench; not floating. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-076` Inspection magnifier | Correct desk clamp/hinge assembly. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-077` Spare fans and housings | Labeled inert replacement components. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-078` Open test chassis | Original generic electronics with plausible fasteners. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-079` Small screws container | Magnetic tray with subtly imperfect contents. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-080` Service ticket ledger | Dated batch receipt and completed repair labels. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-081` Pegboard hand tools | All hooks physically attached and load supported. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-082` Drawer bin organizers | Clearly labeled spares grouped by type. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-083` Electrostatic bag stack | Closed properly backed storage bags. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-084` Folded safety goggles | Stored rather than floating midair. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-085` Cable sleeve refills | Spools in drawer with restrained loose ends. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |

## HQ-08 — Glazed server room east wing

**Footprint:** X 6.25…10.75 m; Z 6.5…14.6 m. **Anchor count:** 6; **microdetail groups:** 33.

**Locked anchor proposals (verify before Form):**
- `SRV-01` — Server rack A; center X=8.85 m, Z=7.5 m; footprint 1.05 × 0.82 m; proposed H=2.28 m; facing=west.
- `SRV-02` — Server rack B; center X=8.85 m, Z=8.75 m; footprint 1.05 × 0.82 m; proposed H=2.28 m; facing=west.
- `SRV-03` — Server rack C; center X=8.85 m, Z=10 m; footprint 1.05 × 0.82 m; proposed H=2.28 m; facing=west.
- `SRV-04` — Server rack D; center X=8.85 m, Z=11.25 m; footprint 1.05 × 0.82 m; proposed H=2.28 m; facing=west.
- `SRV-05` — Server rack E; center X=8.85 m, Z=12.5 m; footprint 1.05 × 0.82 m; proposed H=2.28 m; facing=west.
- `SRV-06` — Server rack F; center X=8.85 m, Z=13.75 m; footprint 1.05 × 0.82 m; proposed H=2.28 m; facing=west.

**Function / first impression:** Enam rack SRV-01…06 tetap berderet X≈8,85 pada Z 7,50/8,75/10,00/11,25/12,50/13,75. Tiap rack mesti memiliki peran dan populasi U berbeda: core network, compute, storage, archive/backup, media processing, spare/service. Variasikan blanking panel, patch panels, server sled, port labels, screw/cage nuts, fan grille, door latch dan cage feet, bukan sekadar LED random.

**Object grammar / placement / dependency:** Logical cable path: face patch leads → vertical organizer → overhead/below-rack tray; power feed → PDU/rear cable management. Pastikan kabel berbelok sesuai bend radius, tidak menembus rack atau mengambang. Front door perforation, rear service access dan air path harus terbaca; supply-return HVAC dikaitkan ke HQ-15.

**Materials / illumination / usage traces:** Rack powder-coated dark metal, perforated front mesh, plastic port caps, sleeved CAT/fiber visual dan indicator diffusers. LED low emission dan tidak berkedip agresif. Glass partition memiliki mullion, sill, seal dan refleksi terkendali agar isi server terbaca.

**Close-up and interaction acceptance:** Partisi kaca interior dan pintu lebar bersih 1,30 m di sisi barat **telah disetujui Product Owner untuk desain M2**. Model bukaan geometrisnya boleh dibuat dalam blockout Blender, namun belum lulus Form/Runtime. Front aisle nominal 1,79 m dan rear aisle 1,23 m dari layout masih proxy; cek ayunan pintu, akses rack, airflow, collision dan servis saat blockout/Form.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-086` Rack enclosure and perforated doors | Gateway and routing (fictional); hinges, frame seals, handles and grounded body. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-087` Realistic rack-unit modules | Gateway and routing (fictional); variation of blanking panels and functional service modules. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-088` Front cable restraint | Routed fibers/copper behind cable managers; zero floating wires. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-089` Status LEDs and ID labels | Calm device-level variation, legible rack ID and no full-rainbow noise. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-090` Rack enclosure and perforated doors | Compute node bank; hinges, frame seals, handles and grounded body. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-091` Realistic rack-unit modules | Compute node bank; variation of blanking panels and functional service modules. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-092` Front cable restraint | Routed fibers/copper behind cable managers; zero floating wires. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-093` Status LEDs and ID labels | Calm device-level variation, legible rack ID and no full-rainbow noise. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-094` Rack enclosure and perforated doors | Storage node bank; hinges, frame seals, handles and grounded body. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-095` Realistic rack-unit modules | Storage node bank; variation of blanking panels and functional service modules. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-096` Front cable restraint | Routed fibers/copper behind cable managers; zero floating wires. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-097` Status LEDs and ID labels | Calm device-level variation, legible rack ID and no full-rainbow noise. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-098` Rack enclosure and perforated doors | Monitoring services; hinges, frame seals, handles and grounded body. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-099` Realistic rack-unit modules | Monitoring services; variation of blanking panels and functional service modules. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-100` Front cable restraint | Routed fibers/copper behind cable managers; zero floating wires. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-101` Status LEDs and ID labels | Calm device-level variation, legible rack ID and no full-rainbow noise. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-102` Rack enclosure and perforated doors | Core switching; hinges, frame seals, handles and grounded body. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-103` Realistic rack-unit modules | Core switching; variation of blanking panels and functional service modules. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-104` Front cable restraint | Routed fibers/copper behind cable managers; zero floating wires. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-105` Status LEDs and ID labels | Calm device-level variation, legible rack ID and no full-rainbow noise. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-106` Rack enclosure and perforated doors | Redundant spare cabinet; hinges, frame seals, handles and grounded body. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-107` Realistic rack-unit modules | Redundant spare cabinet; variation of blanking panels and functional service modules. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-108` Front cable restraint | Routed fibers/copper behind cable managers; zero floating wires. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-109` Status LEDs and ID labels | Calm device-level variation, legible rack ID and no full-rainbow noise. **Place:** All details stay within 1.05m×0.82m rack envelope or assigned service edge; no front/rear aisle intrusion. | A / inside-rack |
| `HQ-D-110` Interior glazed partition | Real metal frames and glass thickness, seated in floor/ceiling tracks. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-111` Proposed self-closing server door | New internal 1.3m clear access centered on west wall z~13.8; approval required. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-112` Door acoustic seals | Compression gaskets, latch plate and soft closer; no uncut false entrance. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-113` Equipment service floor marking | Thin stripe and rack bay IDs, never physics obstacles. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-114` Cooling supply and return grilles | Opposed airflow narrative with believable ductwork supports. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-115` Thermal display probe | Fictional status readout on internal wall. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-116` Rack-front maintenance clearances | No furniture props in recorded 1.79m and 1.23m service bands. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-117` Fire-safety labeling | Neutral safety markings, original design. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |
| `HQ-D-118` Floor drains avoidance | Do not add unnecessary water hazard in live server zone. **Place:** Interior partition is proposed, not an approved existing opening; keep visibility into HQ. | A / structure-or-fixed |

## HQ-09 — UPS / utility service alcove

**Footprint:** X 6…10.5 m; Z 14.7…17.4 m. **Anchor count:** 2; **microdetail groups:** 10.

**Locked anchor proposals (verify before Form):**
- `UPS-01` — Power conditioning cabinet; center X=9.15 m, Z=16.05 m; footprint 1.3 × 0.8 m; proposed H=1.8 m; facing=west.
- `MEP-01` — Service breaker/control cabinet; center X=6.6 m, Z=16.1 m; footprint 0.55 × 0.8 m; proposed H=1.65 m; facing=south.

**Function / first impression:** UPS-01 cabinet backup power dan MEP-01 service breaker/control panel punya pintu, vent, sealed safety face, isolator visual fiktif, cable gland, maintenance placard dan service record. Tidak ada exposed live wire/sparks. Storage barang dan minuman dilarang dekat panel.

**Object grammar / placement / dependency:** Jalur daya dari zona listrik ke penggunaan harus dapat diikuti via conduit/tray yang berbeda dari jaringan data, dengan bracket interval dan penetration detail masuk akal. Cabinets bukan props random yang menempel tanpa ruang akses.

**Materials / illumination / usage traces:** Powder-coated electrical steel, rubber edge seal, vent louvers, plastic indicator buttons, warning decal original. Bekas buka-tutup ringan di handle dan screws; dust menumpuk di atas cabinet, bukan pada tampilan UI.

**Close-up and interaction acceptance:** Uji service opening envelope, jarak pemandangan pintu, label tetap terbaca dan separation power/data; validasi terhadap regulasi nyata dikecualikan dari persetujuan seni.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-119` Battery backup cabinet | Sealed realistic enclosure, no unsafe exposed terminals. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-120` UPS state panel | Low-brightness fictional charge and temperature UI. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-121` Ventilation toe grill | Obvious intake/exhaust path not blocked by boxes. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-122` Service clearance warning | Low-profile label on cabinet/front, not a floor barrier. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-123` Restraint brackets | Physically bolted cabinet bracket to substrate. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-124` Distribution control panel | Dedicated switch schematic with original generic legends. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-125` Pipe/cable penetrations | Routed through declared service chase rather than wall clipping. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-126` Lockable cover and hinge | Credible constrained panel geometry. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-127` Maintenance check card | Dated clipboard attached to outer rail. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-128` Inspection light | Attached local utility lighting only. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |

## HQ-10 — Lounge and decompression east-forward

**Footprint:** X 4.5…10.5 m; Z 0.2…5.6 m. **Anchor count:** 4; **microdetail groups:** 16.

**Locked anchor proposals (verify before Form):**
- `LOU-01` — Upholstered sofa; center X=7.65 m, Z=4.2 m; footprint 2.45 × 0.86 m; proposed H=0.85 m; facing=south.
- `LOU-02` — Lounge armchair; center X=5.25 m, Z=3.2 m; footprint 0.88 × 0.84 m; proposed H=0.9 m; facing=east.
- `LOU-03` — Coffee table; center X=7.4 m, Z=2.8 m; footprint 1.25 × 0.75 m; proposed H=0.44 m; facing=north.
- `LOU-04` — Low media/scrap shelf; center X=10.03 m, Z=4.3 m; footprint 0.55 × 1.1 m; proposed H=1.2 m; facing=west.

**Function / first impression:** LOU-01 sofa, LOU-02 armchair, LOU-03 low coffee table, LOU-04 low shelf tersusun sebagai area percakapan. Prop menyatakan pengguna baru saja beristirahat: cushion crease berarah, throw casual, dua mug berbeda, buku terbuka, remote, notebook serta board game original yang sedang dimainkan.

**Object grammar / placement / dependency:** Jaga prop berat di bawah dan item dalam reach manusia; low shelf berisi benda personal dengan narasi, bukan filing box komando. Sisakan akses duduk dan standing clearance meja; jangan meluber ke SPINE.

**Materials / illumination / usage traces:** Fabric woven dengan directional fibers, armrest leatherette terbatas, warm timber matte, soft metal table frame dan mug glazed ceramic. Pressure folds sesuai titik duduk, localized contact grime pada armrest, faint ring di coaster.

**Close-up and interaction acceptance:** Lighting lounge hangat dan downscaled kontras dibanding command; sumbernya task/floor luminaire didukung koneksi. Uji sofa bukan mewah tak terpakai, ergonomi manusia, serta sightline menuju logo tetap.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-129` Used fabric sofa | Directional textile grain, slight seat depression and repaired piping. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-130` Soft throw | Naturally folded with believable gravity on one sofa arm. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-131` Lumbar cushions | Two varied covers, not mirrored copies. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-132` Sofa legs | Weight-bearing feet meet floor, subtle contact shadow. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-133` Lounge armchair | Fabric material different from sofa but coordinated. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-134` Small side-pocket magazine | Original fictional zine inserted without clipping. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-135` Worn wood armrest | Local hand-contact polish, not uniformly scratched. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-136` Chair footprint | Resting in conversational orientation, not facing wall. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-137` Open fictional magazine | Actual leaf curvature/overlapping sheets. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-138` Board-game token tray | Non-gambling tabletop activity with restrained small parts. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-139` Two mugs with coasters | Placed off-center, no spilling on electronics. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-140` Coffee-table wood finish | Localized ring and edge sheen, kept clean. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | A / fixture-attached |
| `HQ-D-141` Low shared shelving | Hand-built metal/ply supports; visible hardware. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-142` Analog music speaker | Small device in genuine audio nook, fictional source. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-143` Curated poster rolls | Lean inside supported shelf compartments. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-144` Housekeeping tissue box | Slightly worn folded box, practical placement. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |

## HQ-11 — Lounge pantry/service counter

**Footprint:** X 8.1…10.5 m; Z 0.2…2 m. **Anchor count:** 1; **microdetail groups:** 8.

**Locked anchor proposals (verify before Form):**
- `PAN-01` — Pantry sink/counter; center X=9.2 m, Z=0.6 m; footprint 2.2 × 0.62 m; proposed H=0.9 m; facing=north.

**Function / first impression:** PAN-01 kitchenette kecil: sink basin, faucet, backsplash, drain/trap, kettle di area kering, coffee/tea stock, cup drying rack, hand towel pada hook, shelf dan concealed bin. Setiap item berhubungan dengan aktivitas membuat minuman.

**Object grammar / placement / dependency:** Jauhkan socket dan cable kettle dari splash zone. Tray dan cups menapak permukaan; sink didukung cabinet dengan kickboard. Stock makanan disimpan wajar tanpa berantakan atau produk bermerek nyata.

**Materials / illumination / usage traces:** Stainless sink dengan directional micro-scratch, laminate water-resistant, ceramic glazed mugs, glass storage jars, tile/grout dan water spots lokal. Warm neutral undercabinet strip memakai diffuser & mounting.

**Close-up and interaction acceptance:** Uji alur tangan dari stok ke kettle ke sink, tidak ada kabel melintas air, ruang bagi avatar lewat pantry dan lounge.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-145` Small kitchenette basin | Drain, faucet, backsplash and plumbing logic. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-146` Kettle and cups | Kettle on heat-safe zone and mugs on storage tray. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-147` Reusable cutlery pot | Supported utensil container off wet edge. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-148` Dry snack jars | Labeled original fictional snack packaging. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-149` Coffee supply drawer | Tea/coffee sachets and filters organized. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-150` Clean dishcloth | Hanging from proper bar, not exposed over electronics. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-151` Sink water marks | Local only; no puddles across HQ floor. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-152` Waste bin below | Contained under counter, no floating trash pile. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |

## HQ-12 — Supply and secure storage west-forward

**Footprint:** X -10.45…-5.5 m; Z 0.25…3.55 m. **Anchor count:** 2; **microdetail groups:** 10.

**Locked anchor proposals (verify before Form):**
- `STO-01` — Consumables wall shelving; center X=-9.8 m, Z=1 m; footprint 0.72 × 2 m; proposed H=1.8 m; facing=east.
- `STO-02` — Mobile storage cabinet; center X=-7.3 m, Z=1 m; footprint 1.15 × 0.58 m; proposed H=1.5 m; facing=north.

**Function / first impression:** STO-01 shelves consumables di barat-depan, STO-02 rolling cabinet/trays. Group barang berdasar fungsi: spare cables, filters, rack spare blanks, desk supplies, adhesives, cartons berlabel, inventory tags; setiap bin punya alasan berada di sana.

**Object grammar / placement / dependency:** Barang berat di rak bawah, ringan/sering dipakai di tengah; rolling drawer punya rem roda dan handle yang bisa dicapai. Label inventaris sesuai serial fiktif dari HQ-08/09/07. Prop dalam box tampak dari bukaan tanpa full-scatter.

**Materials / illumination / usage traces:** Steel uprights galvanized, moulded polymer bins, taped cardboard fiber, woven straps, scratched trolley handle, dust berbeda berdasarkan shelf frequency. Jangan jadikan ruang gudang kumuh tanpa logika.

**Close-up and interaction acceptance:** Uji shelf load silhouette, drawer pull-out clearance, bebas clipping cardboard, dan rute dari storage ke bench tidak menabrak sudut furniture.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-153` Catalogued spare keyboard boxes | Clearly marked stock with visible shelf load. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-154` Sealed cable coils | Organized by type/length using original tag system. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-155` Cleaning kits | Stored separately from sensitive components. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-156` Accessory bins | Lightly scuffed reusable containers with real depth. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-157` Spare lamp stock | Protective packaging within shelf boundaries. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-158` Folded equipment cases | Stack height follows cabinet/load geometry. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-159` Document archive boxes | Organized volume codes with no secrets. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-160` Battery-safe storage notice | Generic safety sign, nonfunctional props. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-161` Drawer handles and labels | Aged consistent hardware details. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |
| `HQ-D-162` Small receiving record | Physical notebook in attached clip. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / fixture-attached |

## HQ-13 — History and planning boards west-forward

**Footprint:** X -5…-3.2 m; Z 0.3…3.2 m. **Anchor count:** 1; **microdetail groups:** 6.

**Locked anchor proposals (verify before Form):**
- `LORE-01` — Original planning/pinboard; center X=-4.2 m, Z=1.55 m; footprint 0.11 × 2.2 m; proposed H=1.95 m; facing=east.

**Function / first impression:** LORE-01 mencatat sejarah fiktif DedDrop melalui 3 lapis baca: headline/timeline dari jarak menengah, peta/tiket/arsip dari jarak dekat, koneksi semantik ke tampilan CMD-02 dan arsip B3. Semua gambar dan teks dibuat orisinal.

**Object grammar / placement / dependency:** Pin, magnet, clips dan string bila ada memiliki titik ikat nyata; penggunaan koneksi benang minimal dan tidak membuat jaring klise. Peta, catatan dan foto menyatu dalam cerita teknologi & tim; jangan memalsukan logo.

**Materials / illumination / usage traces:** Paper fibers, cork/backplate, metal pushpins, paper curl terbatas, smudges tempat dokumen sering digeser, shelf-edge dust. Light wall grazing netral agar teks readable tanpa bloom.

**Close-up and interaction acceptance:** Uji hierarchy dari jarak kamera avatar, legibility dekat, orisinalitas aset, dan tidak menutup main circulation.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-163` Original collective history timeline | Fictional dates that support DedDrop identity. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / wall-attached |
| `HQ-D-164` Current project board | Clearly invented creative software missions, not real targets. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / wall-attached |
| `HQ-D-165` Polaroid-style environment photos | Original in-world fictional photos, no borrowed footage. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / wall-attached |
| `HQ-D-166` String and tack placement | Physically pinned to board, not a nonsensical web. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / wall-attached |
| `HQ-D-167` Stamped maintenance checklist | Dates refer consistently to neighboring maintenance props. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / wall-attached |
| `HQ-D-168` Shared calendar | Character-free narrative, no personal data. **Place:** Within existing designated fixture silhouette/zone; no corridor intrusion | B / wall-attached |

## HQ-14 — Original DedDrop identity wall

**Footprint:** X -3.15…3.15 m; Z -0.98…2.4 m. **Anchor count:** 1; **microdetail groups:** 8.

**Locked anchor proposals (verify before Form):**
- `LOGO-01` — Unmodified original DedDrop panel; center X=0 m, Z=-0.84 m; footprint 5.6 × 0.12 m; proposed H=3.13 m; facing=south.

**Function / first impression:** LOGO-01 adalah SATU panel menampilkan berkas JPEG original utuh `public/assets/brand/deddrop/deddrop-logo-original.jpeg`; resolusi 1536×858, SHA256 `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`. Tempatkan pusat X≈0/Z≈-0,84; lebar proposal 5,60 m → tinggi ≈3,13 m sesuai aspek. Tidak boleh crop, recolor, regen, repurpose simbol, atau mengubah satu pixel sekalipun.

**Object grammar / placement / dependency:** Bangun mural ORIGINAL di area dinding DI LUAR tepi panel: charcoal plaster, grid tipis, kode angka abstrak/binary sebagai dekor fiktif, pixel stencil, cat spray/splatter dan drip magenta/cyan dengan ketebalan terkendali. Komposisi mural mengikuti latar grafis gambar tanpa pernah menimpa gambar aslinya. Frame panel, mounting dan side fixture mengikuti struktur.

**Materials / illumination / usage traces:** Palet lingkungan yang diusulkan charcoal #383D46, near black #101318, cyan #14D5DF, magenta #E02CB9—khusus dinding/mural, tidak mengubah JPEG. Gunakan display plane/color workflow yang menjaga warna visual artwork; specular ringan pada frame, texture grime pada dinding di luar artwork.

**Close-up and interaction acceptance:** Uji byte/SHA asli sebelum dan sesudah export; full artwork terbaca dari jalur kedatangan dan zoom kamera, tak ditutup furnitur/cahaya berlebihan. Approval mural final dan material Form tetap terpisah.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-169` Exact original JPEG whole frame | Preserve original source pixels, background, ratio and SHA-256. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-170` Supported panel frame | Structural mounting surrounds intact image, no overlay/crop. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-171` Soft external wall wash | Illumination outside the source art, no recolor. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-172` Real viewing pocket | Keep ±2.85m x around logo front free of tall furniture. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-173` Quiet physical wall finish | Concrete/granular texture separates image and wall without overpowering. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-174` Backlight fixture cable path | Wiring hidden behind mounting rails, not into original image. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-175` Optional lore target marker | Only unobtrusive P1 UI target, never mandatory to see logo. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |
| `HQ-D-176` Camera-safe hero reveal | Validate full panel at arrival desktop/mobile follow camera. **Place:** The original file remains unchanged byte-for-byte; this is only surrounding furniture/lighting design. | A / wall-attached |

## HQ-15 — Attached ceiling and service network

**Footprint:** X -11…11 m; Z -1…18 m. **Anchor count:** 0; **microdetail groups:** 12.

**Function / first impression:** Reflected ceiling harus menyatukan struktur 418 m²: beams, junction/support brackets, dua sistem cable tray data/power, HVAC branches, fan & supply-return server, lampu kerja, acoustic panels, fire-safety placeholders dan access hatches. Semua logis secara lintasan, tidak floating.

**Object grammar / placement / dependency:** Service truss/rail mengikuti dinding dan path; lampu setiap zona terhubung electrical route, vent server room punya intake/exhaust logic, access panel ditempatkan hanya di area yang memang bisa diservis. Hindari baffle di logo viewing cone atau collision camera.

**Materials / illumination / usage traces:** Galvanized duct, painted angle steel, translucent diffuser, matte dark cable tray, soft acoustic panel. Screw heads, clamps, joints, labels dan debu lokal ditambahkan setelah master assembly. Cahaya netral di command/workstations/server, hangat di lounge, accents pada mural secukupnya.

**Close-up and interaction acceptance:** Clear height 4,40 m bersifat nominal sebelum fixture dan drop ceiling; validasi net clearance dan camera orbit pada Form dan Runtime. Koordinasi spec tiap zona wajib memetakan aliran listrik/data/HVAC ke jalur ceiling.

**All itemized microdetail groups from source manifest (do not silently omit):**

| ID | Individual required treatment and placement logic | Tier / Mount |
|---|---|---|
| `HQ-D-177` Primary structural beam rhythm | Realistic spans and bearing to walls/columns. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-178` Overhead suspended cable ladder | Actual brackets and bends; no ceiling-floating tray. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-179` Server wing cable branch | Routed from racks through containment to utility distribution. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-180` Air supply trunk | Fan/cooling logic and supported elbows over eastern technical wing. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-181` Return-air grille | Credible near-server return path without visible impossible ducts. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-182` Pendant linear maintenance lights | Neutral-lit circulation pools and safe support points. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-183` Command task lighting rail | Controlled warm-neutral key to reveal equipment materials. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-184` Accent emitter restriction | Cyan/magenta near devices only, no universal wash. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-185` Fire sprinkler and detector rhythm | Code-like believable spacing as concept, subject to real code review. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-186` Ceiling access panel | Placed under a serviceable run, not fake door into nowhere. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-187` Conduit wear and clamps | Local soot/paint marks where actual contact and repair happened. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |
| `HQ-D-188` Acoustic absorption baffles | Selective panels over workstation/lounge; preserve clear height and camera. **Place:** No unsupported suspended objects; required reflected-ceiling plan and real structural Form review later. | B / ceiling-or-support |

## HQ-16 — Reverse-route buffer

**Footprint:** X -4.1…-1.15 m; Z 15.45…18 m. (DEC-023 relocated reverse route.) **Anchor count:** 0; **microdetail groups:** 0.

**Function / first impression:** Turnaround dan akses naik tangga ke Bookstore harus reversible secara fisik; ini ruang kosong fungsional yang mencegah pemain terjebak atau tersangkut furniture.

**Object grammar / placement / dependency:** Pertahankan X -4,10…-1,15/Z 15,45…18,00 sebagai reverse-route buffer. Jangan menambah crate, signage gantung rendah, station kerja atau cable coil. Gunakan pencahayaan/wayfinding yang dimount di struktur HQ-01/HQ-15.

**Materials / illumination / usage traces:** Material meneruskan concrete/metal dari arrival; bekas sepatu hanya memperkuat pola traffic. Tidak boleh efek dekorasi yang berfungsi sebagai fake exit.

**Close-up and interaction acceptance:** Uji avatar berjalan masuk–putar–keluar–naik tangga dengan kamera bebas dan collision. Nol detail props baru adalah keputusan sadar.

**Microdetail note:** no manifest group by design; use finish/material detail and attached infrastructure only. Do not populate the play corridor with new free-standing props.

## Cross-zone dependency and constraint matrix

| Pair / scope | Required continuity | Failure criterion |
|---|---|---|
| HQ-01, HQ-02, HQ-16 | Real arrival → command sightline → return stair; clearance based on protected bands | Player trapped, teleport stand-in, loose clutter or blocked camera |
| HQ-03/04/05/06/13 | One coherent fictional operations narrative through UI, paper, maps and task boards | Unrelated random glyph screens or copyrighted artwork |
| HQ-07, HQ-12, HQ-08 | Repairs, spare inventory and server rack labeling correspond | Part or cable teleports between equipment |
| HQ-08, HQ-09, HQ-15 | Network, electric load, HVAC airflow, conduits and service access are connected | Floating cables, open live power, unusable rack aisles |
| HQ-10, HQ-11 | Human reach and rest/use loop, safe water/electric separation | Counter has no plumbing logic or lounge has impossible seating clearance |
| HQ-02, HQ-03, HQ-14 | Original full logo readable from arrival and center axis | Logo cropped/edited, lost behind monitors, saturated by bloom |
| All 16 | Hierarchical finish, wear patterns and illumination consistent with each room function | Uniform random decals or all zones with same clone assets |

## M2 → Blender blockout → owner review → final-detail gate

1. **M2 closeout — OWNER APPROVED 2026-10-20:** 16 zones, 29 fixture anchors and 188 mapped microdetail targets are now locked as design direction under `DEC-020`. Additional Form and runtime testing remains mandatory.
2. **Server door decision — APPROVED FOR BLOCKOUT:** glazed internal partition and 1.30 m clear-width west-side door are approved as design intent; real access, hinged opening, collisions and rack-service envelopes must still pass blockout review.
3. **Next — blockout authoring in Blender (M2 design lock now obtained):** architecture first, then simplified furniture envelopes; preserve 29 anchors, camera sightline and real stairs, including all service clearances. No need for bolt-level modeling here.
4. **Browser blockout review:** export to GLB/glTF and test on actual Three.js runtime including mobile controls; validate collision, camera zoom/rotate and reversible Bookstore ↔ HQ route. Owner explicitly approves or requests revision.
5. **Full-detail production after owner blockout sign-off:** high-quality modular assets, rack equipment, props, surface wear, original mural around original logo, PBR authoring and lighting. Assign performance budget and LOD per zone/target device; do not confuse Blender render with in-browser acceptance.
6. **Runtime acceptance:** test original logo pixel conservation/source SHA, near-camera prop quality, shader correctness, acceptable frame time on desktop/mobile, draw-call/texture budgets, no intersections, readability of screens and safe circulation. Record owner review separately.

## Before any asset production — review checklist

- [x] Owner approved the 16 per-zone intentions, 29 anchors and 188 design microdetail groups on 2026-10-20 (`DEC-020`).
- [ ] Any gap between master floorplan and final chosen wall mounting, especially CMD-04, is resolved.
- [x] Owner explicitly approved the internal server glazed partition and 1.30 m clear-width door for blockout.
- [ ] At Blender/runtime, independently verify original logo bytes/SHA, aspect and lighting; keep the mural entirely outside the image frame as owner requested.
- [ ] Stair landing, 3.10 m main spine, 1.79/1.23 m proposed rack aisles and camera constraints checked with physical blockout, not assumed validated by 2D drawing.
- [ ] Bookstore ↔ HQ reversible travel in a real browser approved prior to detail production.
- [ ] All external models, textures, fonts and decals have tracked commercial-use rights or are original; spending requires separate authorization.

**Authority limit:** Explicit `DEC-020` approval allows the proposed **internal server door geometry in a Blender blockout**, not public deployment or full-detail production. No paid generation or licensed-asset purchase is authorized. Blockout owner review is required before final-detail modeling.
