/**
 * Non-Blender, non-runtime static check for current DedDrop M4 source authority.
 * Can verify local workspace files/byte hashes only; it does not certify visuals,
 * physics, Blender Form, M5 Runtime or owner acceptance independently.
 * node scripts/verify-m4-source-authority.mjs
 */
import { readFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";

const authority = JSON.parse(readFileSync("production/M4_ACTIVE_GEOMETRY_AUTHORITY.json", "utf8"));
const must = (truth, message) => { if (!truth) throw new Error("M4 V3 authority mismatch: " + message); };
const read = (p) => { must(existsSync(p), "missing source " + p); return readFileSync(p, "utf8"); };
const obj = (p) => JSON.parse(read(p));

must(authority.schema === "deddrop.m4.source-authority.v1", "unsupported authority contract");
must(authority.localWorkspaceOnly === true, "local IDE workspace policy is not enabled");
must(authority.criticalWarning?.startsWith("Local IDE workspace only:"), "local workspace authority warning is missing");
must(authority.ownerDecision === "DEC-024", "M2 owner approval not captured");
must(authority.directOldBlenderEntryPointForbidden === true, "legacy standalone Blender path not forbidden");

const book = obj("production/rooms/bookshop/design/bookstore-v3-layout-proposal.json");
const hq = obj("production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json");
const passage = obj("production/rooms/passage/design/stair-v3-connected-blockout.json");
const dress = obj("production/rooms/bookshop/design/bookstore-v3-dressing-manifest.json");
const hqDetail = obj("production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json");
const w = authority.invariants;
const layout = read("src/world/layout.ts");
const world = read("src/world/World.tsx");
const mechanism = read("src/game/mechanism.ts");
const runtimeExporter = read(authority.generators.activeRuntimeExporter);
const blenderDriver = read(authority.generators.activeBlenderDriver);
const historicLibrary = read(authority.generators.sharedBooleanLibrary);
const oldRunbook = read("production/M4_HEADLESS_RUNBOOK.md");
const workHandoff = read("production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md");
const agentInstructions = read("AGENTS.md");
const decisions = read("docs/DECISION_REGISTER.md");

for (const file of authority.sourcePriority) must(file.mode === "ACTIVE" && existsSync(file.path), "missing active source " + file.path);
for (const file of authority.historicalReadOnly.filter(p => !p.includes(" __main__"))) {
  must(existsSync(file), "listed legacy file is not present " + file);
}
must(book.fixtures.length === w.fixtures.bookstore, "Bookstore 20 anchors");
must(hq.fixtures.length === w.fixtures.hq, "HQ 29 anchors");
must(hq.zones.length === w.fixtures.hqZones, "HQ 16 zones");
must(dress.designGroups.length === w.fixtures.bookstoreDetailDesignGroups, "Bookstore 50 detail groups");
must(hqDetail.groups.length === w.fixtures.hqDetailDesignGroups, "HQ 188 detail groups");
must(passage.blocks.length === w.geometry.stairBlockoutParts, "stair V3 208 blocks");
must(passage.blocks.some(p => p.id === "stair.v3.hq.transition.divider-infill-wall" && p.collision), "missing owner-accepted anti-fall wall");
must(passage.patchA && passage.patchB && passage.patchD, "accepted stair continuity/glitch/full-height revisions missing");
const roof = passage.blocks.find(p => p.id === "stair.v3.shaft.ceiling");
const divider = passage.blocks.find(p => p.id === "stair.v3.shaft.divider");
const wall = passage.blocks.find(p => p.id === "stair.v3.top.landing.guard");
const aabb = (b,i,sign) => b.position[i] + sign * b.size[i]/2;
must(Math.abs(aabb(roof,1,-1) - aabb(divider,1,+1)) < 1e-6 &&
    Math.abs(aabb(roof,1,-1) - aabb(wall,1,+1)) < 1e-6, "full-height stair walls no longer meet roof");
must(wall.role === "wall" && divider.role === "wall", "full-height stair changed back to partial railings");
must(book.approvedShell.secretDoorX === w.geometry.secretOpeningWorldX, "Bookstore secret door moved back to old side");
must(book.approvedShell.shelfTravelX === w.geometry.secretShelfSlideWorldX, "Bookstore shelf slide mirrored back");
must(hq.architecturalBaseline.existingArrivalOpeningX === w.geometry.hqArrivalWorldX, "HQ arrival moved back to old side");

for (const [token,source,label] of [
  ['import bookshopV3 from "../../production/rooms/bookshop/design/bookstore-v3-layout-proposal.json"', layout, "Bookstore live import"],
  ['import hqV2 from "../../production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json"', layout, "HQ live import"],
  ['import stairV3 from "../../production/rooms/passage/design/stair-v3-connected-blockout.json"', layout, "Stair live import"],
  ['for (const part of stairV3.blocks)', layout, "one manifest to world geometry"],
  ['shop.front.corner-endcap.', layout, "front facade seam repair"],
  ['"bookstore.v3.ARCH-01"', world, "opaque ARCH-01 active model"],
  ['shelf.closed[0]', read("src/game/runtime.ts"), "moving shelf runtime linked to canonical world"],
  ['stair.v3.shaft.divider', blenderDriver, "Blender stair verification"],
  ['scripts/export-connected-blockout.mts', workHandoff, "Work runs live export"],
  ['DEC-024', decisions, "M2 owner walkthrough decision"],
  ['production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md', agentInstructions, "Work instructions override"],
  ['STOP', oldRunbook, "old M4 runbook marked historical"],
  ['direct native invocation remains disabled', workHandoff, "old native CLI explicitly forbidden"]
]) must(source.includes(token), label);

must(mechanism.includes("openingRightEdge"), "shelf +X collider opening logic missing");
must(runtimeExporter.includes("worldBoxes") && runtimeExporter.includes("stair.v3."),
     "exporter no longer reads live connected world");
must(blenderDriver.includes("read_runtime(root)") && blenderDriver.includes('current["boxes"]'),
     "native Blender generator no longer uses live V3 geometry");
must(historicLibrary.includes("Legacy Blender CLI is retired by DEC-023"),
     "deprecated m4_blender_review.py direct execution no longer blocked");

const sha = createHash("sha256")
  .update(readFileSync(w.asset.originalLogoPath))
  .digest("hex");
must(sha === w.asset.originalLogoSHA256, "protected original DedDrop logo changed");
must(/"shop\.front",\s*"bookshop",\s*-6,\s*6,/.test(layout), "Bookstore front wall returned to old mirrored overlaps");
must(/"shop\.rear",\s*"bookshop",\s*-6,\s*6,/.test(layout), "Bookstore rear wall returned to old mirrored overlaps");

const report = {
  status: "STATIC_M4_V3_SOURCE_AUTHORITY_PASS_NOT_FORM_OR_RUNTIME_PASS",
  ownerDecision: authority.ownerDecision,
  activeGeometry: "src/world/layout.ts",
  liveBlenderDriver: authority.generators.activeBlenderDriver,
  historicalCLI: authority.generators.sharedBooleanLibrary + " (direct invocation blocked)",
  bookstoreFixtures: book.fixtures.length,
  stairV3Parts: passage.blocks.length,
  hqFixtures: hq.fixtures.length,
  originalLogoSHA256Verified: sha,
  blenderNativeExecuted: false,
  m4FormGate: "PENDING",
  m5RuntimeGate: "PENDING",
};
process.stdout.write(JSON.stringify(report, null, 2) + "\n");
