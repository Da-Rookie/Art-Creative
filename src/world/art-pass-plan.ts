import type { Quality } from "../game/config";

/**
 * Reversible visual-only art pass. No collision bodies, lighting contracts,
 * floor elevations, architectural apertures or Product Owner approvals change.
 * Candidate dressing, NOT approved M4 authored art or Form Gate evidence.
 */
export type DetailVec3 = readonly [number, number, number];
export interface DetailPiece {
  readonly position: DetailVec3;
  readonly size: DetailVec3;
}
export interface DetailFamily {
  readonly id: string;
  readonly color: string;
  readonly roughness: number;
  readonly metalness: number;
  readonly emissive?: string;
  readonly emissiveIntensity?: number;
  readonly pieces: readonly DetailPiece[];
}
type MutableFamily = Omit<DetailFamily, "pieces"> & { pieces: DetailPiece[] };

const FAMILY_STYLE: Omit<MutableFamily, "pieces">[] = [
  { id: "street-masonry", color: "#988e7d", roughness: 0.94, metalness: 0 },
  { id: "heritage-wood", color: "#4b3226", roughness: 0.73, metalness: 0 },
  { id: "aged-brass", color: "#a78b5b", roughness: 0.42, metalness: 0.72 },
  { id: "hq-structure", color: "#343f43", roughness: 0.66, metalness: 0.5 },
  {
    id: "hq-emissive",
    color: "#508e94",
    roughness: 0.28,
    metalness: 0.12,
    emissive: "#57c8d4",
    emissiveIntensity: 1.7,
  },
  {
    id: "warm-emissive",
    color: "#b98b55",
    roughness: 0.42,
    metalness: 0.18,
    emissive: "#ffbd72",
    emissiveIntensity: 1.15,
  },
];

export const DETAIL_BUDGET: Readonly<Record<Quality, number>> = {
  low: 110,
  medium: 210,
  high: 340,
};

/** All placements are permanently non-physical; physics uses worldBoxes only. */
export function buildArtDirectionPlan(quality: Quality): readonly DetailFamily[] {
  const families: MutableFamily[] = FAMILY_STYLE.map((style) => ({
    ...style,
    pieces: [],
  }));
  const add = (family: number, position: DetailVec3, size: DetailVec3) => {
    if (
      ![...position, ...size].every(Number.isFinite) ||
      size.some((value) => value <= 0)
    ) throw new Error("Invalid art-pass placement");
    families[family].pieces.push({ position, size });
  };

  // Exterior: actual street paving, storefront reveals and masonry accents.
  // This does not introduce decorative false doors.
  for (let z = -8.35, i = 0; z <= -1; z += 0.57, i++) {
    if (quality === "low" && i % 3 !== 0) continue;
    add(0, [0, 0.009, z], [15.9, 0.018, 0.026]);
  }
  for (const x of [-8.15, 8.15]) {
    add(0, [x, 1.65, -0.56], [0.16, 3.3, 0.16]);
    add(0, [x, 3.35, -0.56], [0.42, 0.16, 0.28]);
  }
  // Authentic entrance opening remains clear (2.4 m) and has a visible reveal.
  for (const x of [-1.28, 1.28]) {
    add(2, [x, 1.31, -0.24], [0.06, 2.58, 0.075]);
  }
  add(2, [0, 2.63, -0.24], [2.64, 0.065, 0.075]);
  for (const x of [-3.6, 3.6]) {
    add(2, [x - 1.42, 1.65, -0.23], [0.055, 2.06, 0.07]);
    add(2, [x + 1.42, 1.65, -0.23], [0.055, 2.06, 0.07]);
    add(2, [x, 2.70, -0.23], [2.87, 0.055, 0.07]);
    add(2, [x, 0.60, -0.23], [2.87, 0.055, 0.07]);
    if (quality !== "low") add(2, [x, 1.65, -0.23], [0.047, 2.02, 0.063]);
  }

  // Bookstore: restrained cornices, ceiling beams and floor inlay.
  for (const x of [-5.96, 5.96]) {
    add(1, [x, 3.60, 9], [0.11, 0.22, 17.6]);
    add(1, [x, 0.18, 9], [0.13, 0.25, 17.6]);
  }
  for (const z of [2.15, 5.5, 8.85, 12.2, 15.55]) {
    add(1, [0, 4.025, z], [11.8, 0.12, 0.21]);
    if (quality === "high") {
      add(2, [-5.3, 3.955, z], [0.3, 0.045, 0.26]);
      add(2, [5.3, 3.955, z], [0.3, 0.045, 0.26]);
    }
  }
  for (const x of [-4.23, 4.23]) {
    add(2, [x, 0.009, 9], [0.023, 0.018, 16.25]);
  }
  // Fixtures sit on visible aisle-facing sides of the preexisting bookcases.
  // Owner-approved V3 has six book bays at z=5.95, 8.51, 11.07.
  for (const x of [-5.18, 5.18]) {
    for (const z of [5.95, 8.51, 11.07]) {
      for (const dz of [-1.04, 1.04]) {
        add(1, [x, 1.46, z + dz], [0.072, 2.65, 0.087]);
      }
      if (quality !== "low") {
        for (const y of [0.35, 1.01, 1.67, 2.33]) {
          add(2, [x, y, z], [0.045, 0.045, 2.10]);
        }
      }
    }
  }

  // HQ: structural framing reads as supports, not fictitious passageways.
  for (const x of [-10.83, 10.83]) {
    for (const z of [0, 4, 8, 12, 16]) {
      add(3, [x, -3, z], [0.20, 4.10, 0.27]);
      if (quality !== "low") {
        add(2, [x > 0 ? x - 0.13 : x + 0.13, -3, z], [0.025, 3.6, 0.05]);
      }
    }
  }
  for (const z of [0.1, 4.1, 8.1, 12.1, 16.1]) {
    add(3, [0, -0.88, z], [21.5, 0.14, 0.30]);
    if (quality === "high") {
      add(3, [0, -0.99, z], [21.5, 0.045, 0.08]);
    }
  }
  for (const x of [-4, 4]) {
    add(4, [x, -5.183, 8.5], [0.044, 0.028, 15.8]);
  }
  // Six M2 HQ V2 rack anchors, no visual remnants at legacy z=5,8,11,14.
  for (const z of [7.5, 8.75, 10, 11.25, 12.5, 13.75]) {
    for (let i = 0; i < 6; i++) {
      if (quality === "low" && i % 2 !== 0) continue;
      add(4, [8.29, -4.95 + i * 0.32, z - 0.29], [0.035, 0.065, 0.22]);
      if (quality === "high") {
        add(5, [8.29, -4.95 + i * 0.32, z + 0.29], [0.035, 0.065, 0.13]);
      }
    }
  }
  if (quality !== "low") {
    // Non-physical command-workstation kickplates and repeated floor wayfinding.
    for (const z of [1.8, 3.8, 5.8, 7.8, 9.8, 11.8, 13.8, 15.8]) {
      add(4, [0, -5.18, z], [0.45, 0.02, 0.035]);
    }
  }

  const visible = families.filter((family) => family.pieces.length > 0);
  const count = visible.reduce((sum, family) => sum + family.pieces.length, 0);
  if (count > DETAIL_BUDGET[quality]) {
    throw new Error(`Art-pass quality ${quality} exceeds instance budget: ${count}`);
  }
  return visible;
}

export function countDetailInstances(plan: readonly DetailFamily[]): number {
  return plan.reduce((sum, group) => sum + group.pieces.length, 0);
}
