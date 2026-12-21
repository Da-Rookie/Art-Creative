import { worldBoxes, type Box } from "./layout";

const RUNTIME_SHELL_ZONES = new Set(["street", "bookshop", "passage"]);
const RUNTIME_SHELL_ROLES = new Set(["floor", "wall", "ceiling"]);

/**
 * Visible architectural substrate for areas whose M4 detail GLBs intentionally
 * omit the accepted M2 envelope meshes. Geometry comes from the exact connected
 * world layout; it is not a second, independently-authored floorplan.
 *
 * HQ is excluded here because its High GLB already contains its concrete shell.
 * Bookstore and Stair GLBs are detail packages, so their visible substrate is
 * restored from the approved layout boxes.
 */
export const structuralShellBoxes: readonly Box[] = worldBoxes.filter(
  (box) => RUNTIME_SHELL_ZONES.has(box.zone) && RUNTIME_SHELL_ROLES.has(box.role),
);

export const structuralShellSummary = {
  zones: ["street", "bookshop", "passage"] as const,
  roles: ["floor", "wall", "ceiling"] as const,
  visibleBoxes: structuralShellBoxes.length,
  bookstore: structuralShellBoxes.filter((box) => box.zone === "bookshop").length,
  passage: structuralShellBoxes.filter((box) => box.zone === "passage").length,
  street: structuralShellBoxes.filter((box) => box.zone === "street").length,
};
