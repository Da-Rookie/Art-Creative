import { useEffect, useMemo } from "react";
import {
  BoxGeometry,
  InstancedMesh,
  MeshStandardMaterial,
  Object3D,
  StaticDrawUsage,
} from "three";
import type { Quality } from "../game/config";
import {
  buildArtDirectionPlan,
  type DetailFamily,
} from "./art-pass-plan";

/** Shared geometry and one draw call per material family, no colliders. */
function DetailBatch({ family }: { family: DetailFamily }) {
  const instance = useMemo(() => {
    const geometry = new BoxGeometry(1, 1, 1);
    const material = new MeshStandardMaterial({
      color: family.color,
      roughness: family.roughness,
      metalness: family.metalness,
      emissive: family.emissive ?? "#000000",
      emissiveIntensity: family.emissiveIntensity ?? 0,
    });
    const mesh = new InstancedMesh(geometry, material, family.pieces.length);
    const dummy = new Object3D();
    family.pieces.forEach((piece, index) => {
      dummy.position.set(...piece.position);
      dummy.scale.set(...piece.size);
      dummy.updateMatrix();
      mesh.setMatrixAt(index, dummy.matrix);
    });
    mesh.instanceMatrix.setUsage(StaticDrawUsage);
    mesh.instanceMatrix.needsUpdate = true;
    mesh.computeBoundingSphere();
    mesh.castShadow = false;
    mesh.receiveShadow = false;
    mesh.name = `visual-only.${family.id}`;
    return mesh;
  }, [family]);

  useEffect(
    () => () => {
      instance.geometry.dispose();
      (instance.material as MeshStandardMaterial).dispose();
    },
    [instance],
  );
  return <primitive object={instance} />;
}

/**
 * Temporary art-direction candidate: architecture-aligned dressing and lighting
 * accents. It is not an approved authored GLB/Blender room, and intentionally
 * never owns navigation/collision/interaction state.
 */
export function ArtDirectionPass({ quality }: { quality: Quality }) {
  const plan = useMemo(() => buildArtDirectionPlan(quality), [quality]);
  return (
    <group name="prototype.art-direction-pass" userData={{ nonPhysical: true }}>
      {plan.map((family) => (
        <DetailBatch key={family.id} family={family} />
      ))}
    </group>
  );
}
