/** Exports the exact box and opening data consumed by the validation renderer/physics.
 * This is evidence input, not a production GLB export or a gate approval. */
import { mkdirSync, writeFileSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import {
  worldBoxes,
  openings,
  stair,
  shelf,
  spawn,
  route,
  logo,
  geometryStatus,
} from "../src/world/layout";

mkdirSync("production/evidence", { recursive: true });
const sourcePath = "src/world/layout.ts";
writeFileSync(
  "production/evidence/world-geometry.json",
  JSON.stringify(
    {
      schema: "deddrop.prototype-geometry-evidence.v1",
      geometryStatus,
      sourcePath,
      sourceSha256: createHash("sha256")
        .update(readFileSync(sourcePath))
        .digest("hex"),
      units: "meters",
      up: "+Y",
      inward: "+Z",
      meshPrimitive:
        "BoxGeometry: unit cube scaled by size and translated by position; no rotations",
      limitations: [
        "Validation geometry only; no approved Blender source or final Boolean/manifold audit.",
        "Evidence covers exported structural and furniture envelopes; final decorative assets and character animation envelope are not approved.",
      ],
      boxes: worldBoxes,
      openings,
      stair,
      shelf,
      spawn,
      route,
      logo,
    },
    null,
    2,
  ) + "\n",
);
console.log(
  "Exported actual validation geometry to production/evidence/world-geometry.json",
);
