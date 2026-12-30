import { useEffect, useMemo } from "react";
import { useFrame } from "@react-three/fiber";
import {
  Bone,
  BoxGeometry,
  BufferAttribute,
  Color,
  Group,
  Mesh,
  MeshStandardMaterial,
  Skeleton,
  SkinnedMesh,
  SphereGeometry,
} from "three";
import { runtime, useSession } from "./runtime";

/** Original engineering proxy: a real skinned skeleton with procedural in-place gait.
 * NOT the approved final character; no external models or animation licensing implied. */
export function OperativeProxy() {
  const rig = useMemo(() => {
    const root = new Group(),
      hips = new Bone(),
      spine = new Bone(),
      head = new Bone();
    hips.name = "hips";
    spine.name = "spine";
    head.name = "head";
    hips.position.y = 0.86;
    spine.position.y = 0.3;
    head.position.y = 0.37;
    root.add(hips);
    hips.add(spine);
    spine.add(head);
    const bones = [hips, spine, head];
    const limbs: Bone[] = [];
    for (const side of [-1, 1]) {
      const leg = new Bone(),
        knee = new Bone(),
        arm = new Bone(),
        elbow = new Bone();
      leg.position.set(side * 0.14, -0.04, 0);
      knee.position.y = -0.38;
      arm.position.set(side * 0.27, 0.19, 0);
      elbow.position.y = -0.28;
      hips.add(leg);
      leg.add(knee);
      spine.add(arm);
      arm.add(elbow);
      bones.push(leg, knee, arm, elbow);
      limbs.push(leg, knee, arm, elbow);
    }
    root.updateMatrixWorld(true);
    const skeleton = new Skeleton(bones),
      materials: MeshStandardMaterial[] = [],
      geometries: (BoxGeometry | SphereGeometry)[] = [];
    const material = (color: string) => {
      const m = new MeshStandardMaterial({
        color: new Color(color),
        roughness: 0.88,
      });
      materials.push(m);
      return m;
    };
    const cloth = material("#252a2d"),
      pants = material("#303536"),
      skin = material("#8b7968"),
      mask = material("#11181a"),
      sole = material("#5b6060"),
      accent = material("#5faaa8");
    function part(
      bone: Bone,
      center: [number, number, number],
      size: [number, number, number],
      mat: MeshStandardMaterial,
      round = false,
    ) {
      const geometry = round
        ? new SphereGeometry(1, 12, 8)
        : new BoxGeometry(1, 1, 1);
      geometry.scale(...size);
      geometry.translate(...center);
      geometries.push(geometry);
      const count = geometry.attributes.position.count,
        indices = new Uint16Array(count * 4),
        weights = new Float32Array(count * 4);
      for (let i = 0; i < count; i++) {
        indices[i * 4] = bones.indexOf(bone);
        weights[i * 4] = 1;
      }
      geometry.setAttribute("skinIndex", new BufferAttribute(indices, 4));
      geometry.setAttribute("skinWeight", new BufferAttribute(weights, 4));
      const mesh = new SkinnedMesh(geometry, mat);
      root.add(mesh);
      mesh.bind(skeleton);
      mesh.castShadow = true;
      mesh.frustumCulled = false;
    }
    // Geometry in model space, inverse bind matrices preserve each authored pivot.
    part(hips, [0, 0.85, 0], [0.38, 0.22, 0.25], pants);
    part(spine, [0, 1.21, 0], [0.47, 0.57, 0.29], cloth);
    part(head, [0, 1.58, 0], [0.22, 0.23, 0.21], cloth, true);
    part(head, [0, 1.6, 0.155], [0.135, 0.12, 0.075], skin, true);
    part(head, [0, 1.52, 0.185], [0.27, 0.13, 0.08], mask);
    part(spine, [0.19, 1.32, 0.151], [0.025, 0.12, 0.012], accent);
    for (let i = 0; i < 2; i++) {
      const side = i === 0 ? -1 : 1,
        [leg, knee, arm, elbow] = limbs.slice(i * 4, i * 4 + 4);
      part(leg, [side * 0.14, 0.63, 0], [0.19, 0.38, 0.22], pants);
      part(knee, [side * 0.14, 0.25, 0], [0.15, 0.38, 0.18], pants);
      part(knee, [side * 0.14, 0.055, 0.07], [0.19, 0.11, 0.34], sole);
      part(arm, [side * 0.29, 1.21, 0], [0.17, 0.32, 0.18], cloth);
      part(elbow, [side * 0.29, 0.94, 0], [0.14, 0.26, 0.15], cloth);
      part(elbow, [side * 0.29, 0.77, 0.01], [0.13, 0.13, 0.14], mask);
    }
    return { root, hips, spine, limbs, materials, geometries };
  }, []);
  useEffect(
    () => () => {
      rig.materials.forEach((m) => m.dispose());
      rig.geometries.forEach((g) => g.dispose());
      rig.root.traverse((o) => {
        if (o instanceof Mesh && o instanceof SkinnedMesh) o.skeleton.dispose();
      });
    },
    [rig],
  );
  useFrame(() => {
    const speed = runtime.motion.speed,
      moving = speed > 0.06 && useSession.getState().mode === "playing";
    const t = runtime.simulationTicks / 60,
      phase = t * (speed > 2.5 ? 11 : 7),
      amp = moving ? Math.min(0.65, speed * 0.2) : 0;
    for (let i = 0; i < 2; i++) {
      const [leg, knee, arm, elbow] = rig.limbs.slice(i * 4, i * 4 + 4),
        v = Math.sin(phase + i * Math.PI);
      leg.rotation.x = v * amp;
      knee.rotation.x = Math.max(0, -v) * amp * 0.8;
      arm.rotation.x = -v * amp * 0.7;
      elbow.rotation.x = -0.15 - Math.max(0, v) * amp * 0.25;
    }
    rig.spine.rotation.z = moving ? Math.sin(phase) * 0.025 : 0;
  });
  return <primitive object={rig.root} />;
}
