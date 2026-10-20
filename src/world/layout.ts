/** Validation candidate v0.1. All dimensions remain PROPOSED pending Function approval. */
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
export const geometryStatus = "PROPOSED_VALIDATION_ONLY";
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
  upperX: 4.55,
  lowerX: 2.45,
  laneWidth: 1.8,
};
export const shelf = {
  closed: [4.55, 1.2, 17.48] as V3,
  size: [1.9, 2.4, 0.7] as V3,
  travel: -2.15,
  duration: 2.6,
  target: [4.55, 1.35, 17.1] as V3,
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
    center: [4.55, 1.175, 18],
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
    center: [2.45, -3.95, 18],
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
  -6.3,
  6.3,
  0,
  4,
  0,
  openings.filter((h) => h.wall === "shop.front"),
  "green",
);
wallWithOpenings(
  "shop.rear",
  "bookshop",
  -6.3,
  6.3,
  0,
  4,
  18,
  openings.filter((h) => h.wall === "shop.rear"),
  "plaster",
);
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
slab("stair.upper.landing", "passage", 4.55, 18.9, 1.8, 1.8, 0, "concrete");
slab("stair.lower.landing", "passage", 2.45, 18.9, 1.8, 1.8, -5.2, "concrete");
slab("stair.turn.landing", "passage", 3.5, 24.76, 3.9, 1.8, -2.6, "concrete");
for (let i = 1; i <= 14; i++) {
  slab(
    `stair.upper.tread.${i}`,
    "passage",
    4.55,
    19.8 + (i - 0.5) * 0.29,
    1.8,
    0.29,
    -i * stair.rise,
    "steel",
    "stair",
    0.18,
  );
  slab(
    `stair.lower.tread.${i}`,
    "passage",
    2.45,
    23.86 - (i - 0.5) * 0.29,
    1.8,
    0.29,
    -2.6 - i * stair.rise,
    "steel",
    "stair",
    0.18,
  );
}
for (const x of [1.45, 5.55])
  box(
    `shaft.side.${x}`,
    "passage",
    [x, -1.1, 21.83],
    [0.2, 8.6, 7.96],
    "concrete",
    "wall",
  );
box(
  "shaft.end",
  "passage",
  [3.5, -1.1, 25.76],
  [4.3, 8.6, 0.2],
  "concrete",
  "wall",
);
box(
  "shaft.divider",
  "passage",
  [3.5, -1.9, 21.83],
  [0.3, 6.6, 4.06],
  "steel",
  "railing",
);
box(
  "shaft.top.landing.guard",
  "passage",
  [3.5, 0.55, 18.9],
  [0.3, 1.1, 1.8],
  "steel",
  "railing",
);
slab(
  "shaft.ceiling",
  "passage",
  3.5,
  21.83,
  4.3,
  7.96,
  3.4,
  "concrete",
  "ceiling",
);
// Readable furniture envelopes, kept away from the story route and shelf sweep.
for (const x of [-5.45, 5.45])
  for (const z of [3.8, 7.4, 11])
    box(
      `shop.bookcase.${x}.${z}`,
      "bookshop",
      [x, 1.4, z],
      [0.7, 2.8, 2.6],
      "wood",
      "prop",
    );
for (const z of [6.5, 11.5])
  box(
    `shop.table.${z}`,
    "bookshop",
    [-2.7, 0.4, z],
    [2.2, 0.8, 1.3],
    "wood",
    "prop",
  );
box(
  "shop.cashier",
  "bookshop",
  [-3.8, 0.5, 15.4],
  [2.8, 1, 1.2],
  "wood",
  "prop",
);
for (const x of [-7.8, -5.6])
  for (const z of [5, 9, 13])
    box(
      `hq.desk.${x}.${z}`,
      "hq",
      [x, -4.78, z],
      [1.6, 0.84, 0.8],
      "steel",
      "prop",
    );
for (const z of [5, 8, 11, 14])
  box(`hq.server.${z}`, "hq", [8.8, -3.95, z], [1.3, 2.5, 1], "steel", "prop");
// Widen the central return lane after browser orbit/reverse testing exposed a corner snag.
box("hq.command", "hq", [-2.6, -4.75, 9], [2.8, 0.9, 2], "steel", "prop");
export const worldBoxes: readonly Box[] = boxes;
export const route: V3[] = [
  [0, 0, -6],
  [0, 0, 3],
  [0, 0, 14.8],
  [4.55, 0, 15.7],
  [4.55, 0, 19.2],
  [4.55, -2.6, 24.65],
  [2.45, -2.6, 24.65],
  [2.45, -5.2, 19.1],
  [2.45, -5.2, 15.5],
  [0, -5.2, 13],
  [0, -5.2, 3],
];
export function zoneAt(p: { x: number; y: number; z: number }): Zone {
  if (p.z >= 18.1) return "passage";
  if (p.y < -2.8) return "hq";
  return p.z < 0 ? "street" : "bookshop";
}
