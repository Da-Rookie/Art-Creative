import { describe, expect, it } from "vitest";
import {
  inspectAssetAdmission,
  type AuthoredAssetEvidence,
} from "../src/game/asset-admission";

/** Artificial fixture for testing ONLY: not an actual approved DedDrop asset. */
const TEST_ONLY_FIXTURE: AuthoredAssetEvidence = {
  id: "test.fixture",
  kind: "environment",
  uri: "/assets/rooms/fixture.glb",
  sha256: "0".repeat(64),
  origin: "Synthetic test fixture",
  license: "Synthetic test fixture",
  licenseProof: "test-only",
  functionGate: "APPROVED",
  formGate: "APPROVED",
  ownerReferenceApproval: "APPROVED",
  meshValidated: true,
  uvAndMaterialsValidated: true,
  collisionAndClearanceValidated: true,
  reviewRendersVerified: true,
  geometryTriangles: 500,
  textureBytes: 0,
  signedReviewReceipt: "test-only",
};

describe("authored game asset admission policy", () => {
  it("requires explicit Function, Form and human reference review", () => {
    for (const gate of ["functionGate", "formGate", "ownerReferenceApproval"] as const) {
      const result = inspectAssetAdmission({
        ...TEST_ONLY_FIXTURE,
        [gate]: "PENDING",
      });
      expect(result.readyForRuntimeReview).toBe(false);
    }
  });
  it("rejects remote paths, path traversal, missing licenses and absent hashes", () => {
    for (const uri of ["https://example.com/mesh.glb", "/assets/../mesh.glb", "/assets/mesh.png"]) {
      expect(inspectAssetAdmission({ ...TEST_ONLY_FIXTURE, uri }).readyForRuntimeReview).toBe(false);
    }
    expect(inspectAssetAdmission({
      ...TEST_ONLY_FIXTURE,
      license: "UNKNOWN",
      sha256: "",
    }).blockingReasons.length).toBeGreaterThan(0);
  });
  it("requires actual rig-and-animation evidence for the Operative", () => {
    const withoutRig = inspectAssetAdmission({
      ...TEST_ONLY_FIXTURE,
      kind: "operative",
      rigAndAnimationValidated: false,
    });
    expect(withoutRig.readyForRuntimeReview).toBe(false);
  });
  it("accepts an entirely populated synthetic fixture for policy review only", () => {
    const result = inspectAssetAdmission(TEST_ONLY_FIXTURE);
    expect(result).toEqual({ readyForRuntimeReview: true, blockingReasons: [] });
  });
});
