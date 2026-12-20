/**
 * Gatekeeper for authored 3D asset packages. The current M4 GLB tiers are
 * exposed for owner visual review through the runtime manifest, but this pure
 * policy check remains the final evidence gate for production admission.
 * It is NOT a substitute for Blender inspection, hash comparison or approval.
 */
export type AssetKind = "environment" | "operative" | "prop";
export type ReviewState = "PENDING" | "APPROVED" | "REJECTED";

export interface AuthoredAssetEvidence {
  readonly id: string;
  readonly kind: AssetKind;
  /** Repository-local GLB URI. Remote URLs and path traversal are disallowed. */
  readonly uri: string;
  readonly sha256: string;
  readonly origin: string;
  readonly license: string;
  readonly licenseProof: string;
  readonly functionGate: ReviewState;
  readonly formGate: ReviewState;
  readonly ownerReferenceApproval: ReviewState;
  readonly meshValidated: boolean;
  readonly uvAndMaterialsValidated: boolean;
  readonly collisionAndClearanceValidated: boolean;
  readonly rigAndAnimationValidated?: boolean;
  readonly reviewRendersVerified: boolean;
  readonly geometryTriangles: number;
  readonly textureBytes: number;
  readonly signedReviewReceipt: string;
}
export interface AssetAdmissionResult {
  readonly readyForRuntimeReview: boolean;
  readonly blockingReasons: readonly string[];
}

const SHA256 = /^[a-f0-9]{64}$/;
const LOCAL_GLB = /^\/assets\/[a-zA-Z0-9_./-]+\.glb$/;

export function inspectAssetAdmission(
  asset: AuthoredAssetEvidence,
): AssetAdmissionResult {
  const issues: string[] = [];
  if (!asset.id.trim()) issues.push("Missing stable asset id");
  if (
    !LOCAL_GLB.test(asset.uri) ||
    asset.uri.includes("..") ||
    asset.uri.includes("//")
  ) issues.push("Asset must be a local GLB within /assets");
  if (!SHA256.test(asset.sha256)) issues.push("Missing verified SHA-256 receipt");
  if (!asset.origin.trim()) issues.push("Missing source provenance");
  if (!asset.license.trim() || /^(unknown|unverified|pending)$/i.test(asset.license.trim())) {
    issues.push("License or asset rights not established");
  }
  if (!asset.licenseProof.trim()) issues.push("Missing license evidence");
  if (asset.functionGate !== "APPROVED") issues.push("Function Gate is not approved");
  if (asset.formGate !== "APPROVED") issues.push("Form Gate is not approved");
  if (asset.ownerReferenceApproval !== "APPROVED") issues.push("Visual references not approved");
  if (!asset.meshValidated) issues.push("Mesh/manifold validation pending");
  if (!asset.uvAndMaterialsValidated) issues.push("UV/PBR validation pending");
  if (!asset.collisionAndClearanceValidated) issues.push("Collision/clearance verification pending");
  if (asset.kind === "operative" && !asset.rigAndAnimationValidated) {
    issues.push("Operative rig/animation verification pending");
  }
  if (!asset.reviewRendersVerified) issues.push("Required authored review renders missing");
  if (!Number.isSafeInteger(asset.geometryTriangles) || asset.geometryTriangles <= 0) {
    issues.push("Invalid measured triangle count");
  }
  if (!Number.isSafeInteger(asset.textureBytes) || asset.textureBytes < 0) {
    issues.push("Invalid measured texture bytes");
  }
  if (!asset.signedReviewReceipt.trim()) issues.push("No human review receipt");
  return { readyForRuntimeReview: issues.length === 0, blockingReasons: issues };
}
