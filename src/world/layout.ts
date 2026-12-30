import bookshopV3 from "../../production/rooms/bookshop/design/bookstore-v3-layout-proposal.json" with { type: "json" };
import hqV2 from "../../production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json" with { type: "json" };
import stairV3 from "../../production/rooms/passage/design/stair-v3-connected-blockout.json" with { type: "json" };
/** Owner-approved M2-A-D shell plus Bookstore V3/HQ V2 fixture blockout candidates; Form and Runtime pending. */
export type V3 = [number, number, number];
export type Zone = "street" | "bookshop" | "passage" | "hq";
export type Surface =
  | "stone"
  | "wood"
  | "plaster"
  | "green"
  | "concrete"
  | "steel"
  | "brass"
  | "glass";
export interface Box {
  id: string;
  zone: Zone;
  position: V3;
  size: V3;
  surface: Surface;
  role: "floor" | "wall" | "ceiling" | "stair" | "railing" | "prop";
  collision: boolean;
}
export interface Opening {
  id: string;
  zone: Zone;
  type: "door" | "window";
  wall: string;
  center: V3;
  width: number;
  height: number;
  depth: number;
  destination: string;
}
export const geometryStatus = "M2_V3_CONNECTED_LAYOUT_M2_OWNER_ACCEPTED_MOBILE_WALKTHROUGH_M4_FORM_M5_RUNTIME_PENDING";
export const logo = {
  url: "/assets/brand/deddrop/deddrop-logo-original.jpeg",
  sha256: "b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f",
  width: 1536,
  height: 858,
  displayWidth: 5.6,
};
export const stair = {
  rise: 5.2 / 30,
  tread: 0.29,
  count: 15,
  startZ: 19.8,
  turnZ: 23.86,
  endZ: 25.66,
  upperX: -4.55,
  lowerX: -2.45,
  laneWidth: 1.8,
};
export const shelf = {
  closed: [-4.55, 1.2, 17.48] as V3,
  size: [1.9, 2.4, 0.7] as V3,
  travel: 2.15,
  duration: 2.6,
  target: [-4.55, 1.35, 17.1] as V3,
};
export const spawn: V3 = [0, 0.94, -6];
export const openings: Opening[] = [
  {
    id: "OP-EXT-01",
    zone: "bookshop",
    type: "door",
    wall: "shop.front",
    center: [0, 1.3, 0],
    width: 2.4,
    height: 2.6,
    depth: 0.3,
    destination: "street ↔ bookshop",
  },
  {
    id: "OP-EXT-02",
    zone: "bookshop",
    type: "window",
    wall: "shop.front",
    center: [-3.6, 1.65, 0],
    width: 2.8,
    height: 2.0,
    depth: 0.3,
    destination: "street display; glazing blocks travel",
  },
  {
    id: "OP-EXT-03",
    zone: "bookshop",
    type: "window",
    wall: "shop.front",
    center: [3.6, 1.65, 0],
    width: 2.8,
    height: 2.0,
    depth: 0.3,
    destination: "street display; glazing blocks travel",
  },
  {
    id: "OP-SEC-01",
    zone: "bookshop",
    type: "door",
    wall: "shop.rear",
    center: [-4.55, 1.175, 18],
    width: 1.6,
    height: 2.35,
    depth: 0.3,
    destination: "bookshop ↔ upper landing",
  },
  {
    id: "OP-HQ-01",
    zone: "hq",
    type: "door",
    wall: "hq.rear",
    center: [-2.45, -3.95, 18],
    width: 2.4,
    height: 2.5,
    depth: 0.3,
    destination: "lower landing ↔ HQ",
  },
];
const boxes: Box[] = [];
function box(
  id: string,
  zone: Zone,
  position: V3,
  size: V3,
  surface: Surface,
  role: Box["role"],
  collision = true,
) {
  boxes.push({ id, zone, position, size, surface, role, collision });
}
function slab(
  id: string,
  zone: Zone,
  x: number,
  z: number,
  w: number,
  d: number,
  top: number,
  surface: Surface,
  role: Box["role"] = "floor",
  thickness = 0.2,
) {
  box(id, zone, [x, top - thickness / 2, z], [w, thickness, d], surface, role);
}
/** Cell subtraction produces actual empty apertures and identical visual/collider cells.
 * Prototype only: approved production shell still needs evaluated Blender Booleans. */
function wallWithOpenings(
  id: string,
  zone: Zone,
  x0: number,
  x1: number,
  bottom: number,
  top: number,
  z: number,
  holes: Opening[],
  surface: Surface,
) {
  const xs = [
    ...new Set([
      x0,
      x1,
      ...holes.flatMap((h) => [
        h.center[0] - h.width / 2,
        h.center[0] + h.width / 2,
      ]),
    ]),
  ].sort((a, b) => a - b);
  const ys = [
    ...new Set([
      bottom,
      top,
      ...holes.flatMap((h) => [
        h.center[1] - h.height / 2,
        h.center[1] + h.height / 2,
      ]),
    ]),
  ].sort((a, b) => a - b);
  for (let i = 0; i < xs.length - 1; i++)
    for (let j = 0; j < ys.length - 1; j++) {
      const x = (xs[i] + xs[i + 1]) / 2,
        y = (ys[j] + ys[j + 1]) / 2;
      if (
        holes.some(
          (h) =>
            Math.abs(x - h.center[0]) < h.width / 2 &&
            Math.abs(y - h.center[1]) < h.height / 2,
        )
      )
        continue;
      box(
        `${id}.${i}.${j}`,
        zone,
        [x, y, z],
        [xs[i + 1] - xs[i], ys[j + 1] - ys[j], 0.3],
        surface,
        "wall",
      );
    }
}
slab("street.floor", "street", 0, -4.5, 18, 9, 0, "stone");
box(
  "street.boundary.left",
  "street",
  [-9.15, 2, -4.5],
  [0.3, 4, 9],
  "plaster",
  "wall",
);
box(
  "street.boundary.right",
  "street",
  [9.15, 2, -4.5],
  [0.3, 4, 9],
  "plaster",
  "wall",
);
box(
  "street.boundary.back",
  "street",
  [0, 1.1, -9.15],
  [18.6, 2.2, 0.3],
  "stone",
  "wall",
);
slab("shop.floor", "bookshop", 0, 9, 12, 18, 0, "wood");
slab("shop.ceiling", "bookshop", 0, 9, 12.3, 18.3, 4.2, "plaster", "ceiling");
for (const x of [-6.15, 6.15])
  box(
    `shop.side.${x}`,
    "bookshop",
    [x, 2, 9],
    [0.3, 4, 18.3],
    "plaster",
    "wall",
  );
wallWithOpenings(
  "shop.front",
  "bookshop",
  -6,
  6,
  0,
  4,
  0,
  openings.filter((h) => h.wall === "shop.front"),
  "green",
);
wallWithOpenings(
  "shop.rear",
  "bookshop",
  -6,
  6,
  0,
  4,
  18,
  openings.filter((h) => h.wall === "shop.rear"),
  "plaster",
);
/**
 * Exterior corner stitch: the old front/rear wall generator spanned X±6.3,
 * physically overlapping the existing side walls X[6,6.3] / [-6.3,-6]
 * by 30cm and drawing duplicate coplanar storefront surfaces at Z=-0.15.
 * Endcap faces intentionally sit 5mm IN FRONT of the structural wall surface,
 * not coincident with it. Side walls retain all collision authority.
 * These are the only front-end trims and do not form false entrances.
 */
for (const x of [-6.15, 6.15]) {
  box(
    `shop.front.corner-endcap.${x < 0 ? "left" : "right"}`,
    "bookshop",
    [x, 2, -0.173],
    [0.3, 4, 0.035],
    "green",
    "prop",
    false,
  );
}
for (const h of openings.filter((h) => h.type === "window"))
  box(
    h.id + ".glazing",
    "bookshop",
    h.center,
    [h.width, h.height, 0.04],
    "glass",
    "wall",
  );
slab("hq.floor", "hq", 0, 8.5, 22, 19, -5.2, "concrete");
slab("hq.ceiling", "hq", 0, 8.5, 22.3, 19.3, -0.6, "concrete", "ceiling");
for (const x of [-11.15, 11.15])
  box(`hq.side.${x}`, "hq", [x, -3, 8.5], [0.3, 4.4, 19.3], "concrete", "wall");
box("hq.front", "hq", [0, -3, -1.15], [22.6, 4.4, 0.3], "concrete", "wall");
wallWithOpenings(
  "hq.rear",
  "hq",
  -11.3,
  11.3,
  -5.2,
  -0.8,
  18,
  openings.filter((h) => h.wall === "hq.rear"),
  "concrete",
);
/**
 * V3 CONNECTED STAIR: ONE geometry manifest for browser colliders and Blender.
 * These blockout objects explicitly REPLACE all old stair/shaft boxes, not
 * overlaid visual props. Only structure uses collision; near-contact trims,
 * wall lamps and rail caps stay non-physical until Form review.
 */
for (const part of stairV3.blocks) {
  box(
    part.id,
    "passage",
    part.position as V3,
    part.size as V3,
    part.surface as Surface,
    part.role as Box["role"],
    part.collision,
  );
}
/**
 * OWNER-APPROVED M2 FURNITURE ENVELOPES — BLOCKOUT ONLY, NOT FINAL ART.
 * Source coordinates are already Y-up and use meter footprints (X width, Z depth).
 * Every visible fixture with collision uses the SAME CuboidCollider in World.tsx.
 * Structural shell, five original openings, playable stairs and sliding shelf
 * remain the existing M2-A/B/C contract; nothing teleports between areas.
 */
for (const fixture of bookshopV3.fixtures) {
  const [x, z] = fixture.center;
  const [width, depth] = fixture.footprint;
  const height = fixture.height;
  const surface: Surface =
    fixture.category === "entry" ? "stone" :
    fixture.category === "reading" ? "green" :
    fixture.category === "window-display" ? "brass" :
    "wood"; // ARCH-01 uses a wood carcass, not a transparent glass volume.
  box(
    `bookstore.v3.${fixture.id}`,
    "bookshop",
    [x, height / 2, z],
    [width, height, depth],
    surface,
    "prop",
    fixture.collision,
  );
}

// 29 HQ fixture anchors include LOGO-01, already represented by IdentityWall().
// Do not create a second opaque box over the original full-frame logo.
for (const fixture of hqV2.fixtures) {
  if (fixture.id === "LOGO-01") continue;
  const [x, z] = fixture.centerXZ;
  const [width, depth] = fixture.footprintM;
  const height = fixture.proposedHeightM;
  const surface: Surface =
    fixture.id.startsWith("LOU-") ? "wood" :
    fixture.id.startsWith("SRV-") ? "steel" :
    fixture.id.startsWith("PAN-") ? "brass" :
    fixture.id.startsWith("STO-") ? "concrete" :
    "steel";
  const wallPanel = fixture.id === "CMD-04" || fixture.id === "LORE-01";
  box(
    `hq.v2.${fixture.id}`,
    "hq",
    [x, -5.2 + height / 2, z],
    [width, height, depth],
    surface,
    "prop",
    !wallPanel,
  );
}

/**
 * APPROVED M2 SERVER-ROOM GLASS: 1.30m CLEAR west-side doorway.
 * Static open gap during BLOCKOUT so players can actually walk into the racks.
 * Hinge/swing, maintenance clearance and door behavior remain Form/Runtime work.
 *
 * West face x=6.25, z in [6.5,14.6]; opening z=[13.15,14.45].
 * Panel top -0.80, floor -5.20; 2.40m high walk-through leaf envelope.
 * Glass walls use Rapier colliders; the gap has NO collider.
 */
const glassX = 6.25;
const glassThickness = 0.08;
const glassDoorLowZ = 13.15;
const glassDoorHighZ = 14.45;
const roomMinZ = 6.5;
const roomMaxZ = 14.6;
const glassHeight = 4.4;
const glassMidY = -3;
for (const [name, low, high] of [
  ["west.before-door", roomMinZ, glassDoorLowZ],
  ["west.after-door", glassDoorHighZ, roomMaxZ],
] as const) {
  box(`hq.v2.server.glass.${name}`, "hq",
      [glassX, glassMidY, (low + high) / 2],
      [glassThickness, glassHeight, high - low],
      "glass", "wall");
}
box("hq.v2.server.glass.door-header", "hq",
    [glassX, -1.8, (glassDoorLowZ + glassDoorHighZ) / 2],
    [glassThickness, 2, 1.3], "glass", "wall");
for (const [name, z] of [["south", roomMinZ], ["north", roomMaxZ]] as const) {
  box(`hq.v2.server.glass.${name}`, "hq",
      [(6.25 + 10.75) / 2, glassMidY, z],
      [10.75 - 6.25, glassHeight, glassThickness],
      "glass", "wall");
}
// Visual-only open door leaf preview, folded away outside the 1.30m aperture.
// Deliberately never blocks physical ingress in the blockout.
box("hq.v2.server.door-open-leaf.visual-only", "hq",
    [6.36, -4, 12.48], [0.045, 2.4, 1.27],
    "steel", "prop", false);

export const worldBoxes: readonly Box[] = boxes;
export const route: V3[] = [
  [0, 0, -6],
  [0, 0, 3],
  [0, 0, 14.8],
  [-4.55, 0, 15.7],
  [-4.55, 0, 19.2],
  [-4.55, -2.6, 24.65],
  [-2.45, -2.6, 24.65],
  [-2.45, -5.2, 19.1],
  [-2.45, -5.2, 16.85],
  [0, -5.2, 16.85],
  [2.3, -5.2, 16.85],
  [2.3, -5.2, 13],
  [1.3, -5.2, 3],
];
export function zoneAt(p: { x: number; y: number; z: number }): Zone {
  if (p.z >= 18.1) return "passage";
  if (p.y < -2.8) return "hq";
  return p.z < 0 ? "street" : "bookshop";
}
