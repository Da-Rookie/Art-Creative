import { useTexture } from "@react-three/drei";
import { CuboidCollider, RigidBody } from "@react-three/rapier";
import { SRGBColorSpace } from "three";
import { logo, worldBoxes } from "./layout";
import { RuntimeGlbAssets } from "./RuntimeGlbAssets";
import { StructuralShell } from "./StructuralShell";
import { SecretShelf } from "./SecretShelf";
import { useSession } from "../game/runtime";
import { qualityPresets } from "../game/config";

function IdentityWall() {
  const texture = useTexture(logo.url);
  texture.colorSpace = SRGBColorSpace;
  const h = (logo.displayWidth * logo.height) / logo.width;
  return (
    <group position={[0, -2.67, -0.94]}>
      <mesh position={[0, 0, -0.06]}>
        <boxGeometry args={[logo.displayWidth + 0.18, h + 0.18, 0.06]} />
        <meshStandardMaterial color="#161e21" roughness={0.4} />
      </mesh>
      <mesh
        name="hq.identity_wall"
        userData={{ brandAspect: logo.width / logo.height, asset: logo.url }}
      >
        <planeGeometry args={[logo.displayWidth, h]} />
        <meshBasicMaterial map={texture} toneMapped={false} />
      </mesh>
    </group>
  );
}

export function World() {
  const quality = useSession((s) => s.quality);
  const fullDetailReview = useSession((s) => s.fullDetailReview);
  const assetQuality = fullDetailReview ? "high" : quality;
  const preset = qualityPresets[quality];

  return (
    <>
      <hemisphereLight args={["#f8e5c4", "#35464c", 1.5]} />
      <directionalLight
        position={[-4, 13, -6]}
        intensity={2.4}
        color="#ffe7b5"
        castShadow={preset.shadows}
        shadow-mapSize={[preset.shadowSize, preset.shadowSize]}
        shadow-camera-left={-15}
        shadow-camera-right={15}
        shadow-camera-top={30}
        shadow-camera-bottom={-15}
        shadow-camera-far={50}
        shadow-bias={-0.001}
      />

      {/* Full-detail review override selects High GLB assets while graphics quality
          continues to control DPR and shadows independently. */}
      <StructuralShell />
      
      <RuntimeGlbAssets quality={assetQuality} />

      {/*
        Keep each Rapier collider as a direct child of the fixed body.
        This avoids relying on intermediate Three.js group transforms for
        collision placement; the layout manifest remains the single source
        for collider centres and dimensions.
      */}
      <RigidBody type="fixed" colliders={false} name="deddrop-world-colliders">
        {worldBoxes.map((box) =>
          box.collision ? (
            <CuboidCollider
              key={box.id}
              position={box.position}
              args={[
                box.size[0] / 2,
                box.size[1] / 2,
                box.size[2] / 2,
              ]}
            />
          ) : null,
        )}
      </RigidBody>

      <SecretShelf />
      <IdentityWall />

      {[3.6, 9, 14.8].map((z) => (
        <group key={z} position={[0, 3.55, z]}>
          <mesh>
            <cylinderGeometry args={[0.35, 0.52, 0.16, 16]} />
            <meshStandardMaterial
              color="#b79a61"
              metalness={0.6}
              roughness={0.35}
            />
          </mesh>
          <mesh position={[0, 0.22, 0]}>
            <cylinderGeometry args={[0.025, 0.025, 0.45, 8]} />
            <meshStandardMaterial color="#63513c" />
          </mesh>
          <pointLight color="#ffd39a" intensity={42} distance={8} decay={2} />
        </group>
      ))}

      {[20, 24.8].map((z, i) => (
        <group key={z} position={[-5.38, i === 0 ? 1 : -0.6, z]}>
          <mesh>
            <boxGeometry args={[0.08, 0.16, 0.6]} />
            <meshStandardMaterial
              color="#e9dac0"
              emissive="#f4c99b"
              emissiveIntensity={2}
            />
          </mesh>
          <pointLight
            color={i === 0 ? "#ffe0b2" : "#97dce5"}
            intensity={20}
            distance={6}
          />
        </group>
      ))}

      <pointLight
        position={[-4, -1.4, 8]}
        color="#caa979"
        intensity={22}
        distance={6.5}
        decay={2}
      />
      <pointLight
        position={[7, -1.4, 10]}
        color="#91b5ba"
        intensity={18}
        distance={5.5}
        decay={2}
      />
      <pointLight
        position={[0, -1.5, 1.5]}
        color="#d0c8b7"
        intensity={18}
        distance={6}
        decay={2}
      />
      {[-8, -4, 0, 4, 8].map((x) => (
        <mesh key={x} position={[x, -1.04, 8.5]}>
          <boxGeometry args={[0.12, 0.1, 16]} />
          <meshStandardMaterial
            color="#66736e"
            emissive="#587c77"
            emissiveIntensity={0.25}
            roughness={0.7}
            metalness={0.25}
          />
        </mesh>
      ))}

      {/* Street-neighbour envelopes remain lightweight runtime geometry. */}
      {[-7.7, 7.7].map((x) => (
        <group key={x} position={[x, 3.5, 0.6]}>
          <mesh>
            <boxGeometry args={[2.7, 7, 1]} />
            <meshStandardMaterial color="#aa9f89" roughness={0.95} />
          </mesh>
          {[0, 2].map((y) => (
            <mesh key={y} position={[0, y, -0.51]}>
              <boxGeometry args={[1.1, 1.4, 0.08]} />
              <meshStandardMaterial color="#495859" />
            </mesh>
          ))}
        </group>
      ))}
    </>
  );
}
