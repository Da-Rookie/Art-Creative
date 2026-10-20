import { useEffect, useMemo } from "react";
import { CuboidCollider, RigidBody } from "@react-three/rapier";
import { useTexture } from "@react-three/drei";
import {
  CanvasTexture,
  Color,
  InstancedMesh,
  BoxGeometry,
  MeshStandardMaterial,
  Object3D,
  SRGBColorSpace,
} from "three";
import { logo, worldBoxes, type Surface, type V3 } from "./layout";
import { SecretShelf } from "./SecretShelf";
import { ArtDirectionPass } from "./ArtDirectionPass";
import { useSession } from "../game/runtime";
import { qualityPresets } from "../game/config";

const palette: Record<Surface, string> = {
  stone: "#7b7b70",
  wood: "#79553b",
  plaster: "#b8aa87",
  green: "#1f4339",
  concrete: "#626b6c",
  steel: "#323d40",
  brass: "#a18a52",
  glass: "#a5c0b8",
};
function Sign({
  text,
  position,
  size,
  rotation = 0,
}: {
  text: string;
  position: V3;
  size: [number, number];
  rotation?: number;
}) {
  const texture = useMemo(() => {
    const c = document.createElement("canvas");
    c.width = 1024;
    c.height = 256;
    const ctx = c.getContext("2d")!;
    ctx.fillStyle = "#183d32";
    ctx.fillRect(0, 0, c.width, c.height);
    ctx.strokeStyle = "#bda77a";
    ctx.lineWidth = 3;
    ctx.strokeRect(18, 18, 988, 220);
    ctx.fillStyle = "#e3d4b2";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.font = "54px Georgia";
    ctx.fillText(text, 512, 130);
    const t = new CanvasTexture(c);
    t.colorSpace = SRGBColorSpace;
    return t;
  }, [text]);
  useEffect(() => () => texture.dispose(), [texture]);
  return (
    <mesh position={position} rotation={[0, rotation, 0]}>
      <planeGeometry args={size} />
      <meshBasicMaterial map={texture} toneMapped={false} />
    </mesh>
  );
}
function BookInstances() {
  const mesh = useMemo(() => {
    const items = worldBoxes.filter((b) => b.id.startsWith("bookstore.v3.LIB-"));
    const count = items.length * 4 * 16;
    const geo = new BoxGeometry(1, 1, 1),
      mat = new MeshStandardMaterial({ roughness: 0.9 });
    const m = new InstancedMesh(geo, mat, count),
      obj = new Object3D();
    let index = 0;
    for (const b of items)
      for (let row = 0; row < 4; row++)
        for (let i = 0; i < 16; i++) {
          obj.position.set(
            b.position[0] + (b.position[0] < 0 ? 0.39 : -0.39),
            0.4 + row * 0.59,
            b.position[2] - 1.13 + i * 0.145,
          );
          obj.scale.set(0.13, 0.32 + (i % 4) * 0.035, 0.11);
          obj.updateMatrix();
          m.setMatrixAt(index, obj.matrix);
          m.setColorAt(
            index,
            new Color(
              ["#665a3f", "#75463b", "#456052", "#344a56", "#a18c6d"][
                (index * 7) % 5
              ],
            ),
          );
          index++;
        }
    m.instanceMatrix.needsUpdate = true;
    if (m.instanceColor) m.instanceColor.needsUpdate = true;
    m.castShadow = true;
    return m;
  }, []);
  useEffect(
    () => () => {
      mesh.geometry.dispose();
      (mesh.material as MeshStandardMaterial).dispose();
    },
    [mesh],
  );
  return <primitive object={mesh} />;
}
/**
 * ARCH-01 is the approved rare-book archive fixture, NOT an empty room.
 * The previous solid transparent 3.3×2.78×0.6m proxy looked like a floating
 * white block on mobile. Dress its SAME collision envelope as a readable
 * low-poly cabinet, with thin front panes rather than a filled glass cuboid.
 * High-detail book variants and final materials remain M4 work.
 */
function ArchiveCabinetBlockout({ size }: { size: V3 }) {
  const [w, h, d] = size;
  const rail = 0.085;
  const glassWidth = (w - 3 * rail) / 2;
  const casing = "#553b2a";
  const interior = "#342d25";
  return (
    <group
      name="bookstore.v3.ARCH-01.framed-cabinet"
      userData={{ approvedFixtureId: "ARCH-01", blockoutNotFinalArt: true }}
    >
      <mesh position={[0, 0, d / 2 - 0.025]} castShadow>
        <boxGeometry args={[w - rail, h - rail, 0.05]} />
        <meshStandardMaterial color={interior} roughness={0.91} />
      </mesh>
      {[-1, 1].map((side) => (
        <mesh key={side} position={[side * (w / 2 - rail / 2), 0, 0]} castShadow>
          <boxGeometry args={[rail, h, d]} />
          <meshStandardMaterial color={casing} roughness={0.76} />
        </mesh>
      ))}
      {[-1, 1].map((end) => (
        <mesh key={end} position={[0, end * (h / 2 - rail / 2), 0]} castShadow>
          <boxGeometry args={[w, rail, d]} />
          <meshStandardMaterial color={casing} roughness={0.76} />
        </mesh>
      ))}
      <mesh position={[0, 0, -d / 2 - 0.01]} castShadow>
        <boxGeometry args={[rail, h - rail, rail]} />
        <meshStandardMaterial color="#8a704c" metalness={0.55} roughness={0.4} />
      </mesh>
      {[-1, 0, 1].map((row) => (
        <group key={row} position={[0, row * 0.62 - 0.13, 0]}>
          <mesh position={[0, -0.12, 0]} castShadow>
            <boxGeometry args={[w - rail * 2, 0.06, d - rail]} />
            <meshStandardMaterial color={casing} roughness={0.77} />
          </mesh>
          {Array.from({ length: 14 }, (_, i) => (
            <mesh
              key={i}
              position={[
                -w / 2 + 0.24 + i * ((w - 0.48) / 13),
                0.13 + (i % 3) * 0.025,
                -0.045,
              ]}
            >
              <boxGeometry args={[0.12 + (i % 2) * 0.035, 0.36 + (i % 3) * 0.05, 0.19]} />
              <meshStandardMaterial
                color={["#81704d", "#465e4c", "#67453b", "#57514a"][i % 4]}
                roughness={0.91}
              />
            </mesh>
          ))}
        </group>
      ))}
      {[-1, 1].map((side) => (
        <mesh
          key={side}
          name="archive.cabinet.thin-front-pane"
          position={[side * (glassWidth / 2 + rail / 2), 0, -d / 2 - 0.015]}
        >
          <boxGeometry args={[glassWidth, h - rail * 2, 0.012]} />
          <meshStandardMaterial
            color="#a3b9a9"
            transparent
            opacity={0.11}
            depthWrite={false}
            roughness={0.12}
            metalness={0.02}
          />
        </mesh>
      ))}
    </group>
  );
}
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
  const quality = useSession((s) => s.quality),
    preset = qualityPresets[quality];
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
      <RigidBody type="fixed" colliders={false}>
        {worldBoxes.map((b) => (
          <group key={b.id} position={b.position}>
            {b.id === "bookstore.v3.ARCH-01" ? (
              <ArchiveCabinetBlockout size={b.size} />
            ) : (
              <mesh
                name={b.id}
                receiveShadow
                castShadow={b.role !== "floor" && b.surface !== "glass"}
              >
                <boxGeometry args={b.size} />
                <meshStandardMaterial
                  color={palette[b.surface]}
                  roughness={b.surface === "steel" ? 0.5 : 0.88}
                  metalness={b.surface === "steel" ? 0.45 : 0}
                  transparent={b.surface === "glass"}
                  opacity={b.surface === "glass" ? 0.24 : 1}
                />
              </mesh>
            )}
            {b.collision && (
              <CuboidCollider
                args={[b.size[0] / 2, b.size[1] / 2, b.size[2] / 2]}
              />
            )}
          </group>
        ))}
      </RigidBody>
      <BookInstances />
      <ArtDirectionPass quality={quality} />
      <SecretShelf />
      <IdentityWall />
      <Sign
        text="BOOKS · RARE & SECONDHAND"
        position={[0, 3.22, -0.17]}
        size={[8.3, 0.83]}
        rotation={Math.PI}
      />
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
        color="#72e0e5"
        intensity={95}
        distance={17}
      />
      <pointLight
        position={[7, -1.4, 10]}
        color="#d693c3"
        intensity={75}
        distance={15}
      />
      <pointLight
        position={[0, -1.5, 1.5]}
        color="#b9cdd2"
        intensity={45}
        distance={10}
      />
      {[-8, -4, 0, 4, 8].map((x) => (
        <mesh key={x} position={[x, -1.04, 8.5]}>
          <boxGeometry args={[0.12, 0.1, 16]} />
          <meshStandardMaterial
            color="#72898b"
            emissive="#6db2ba"
            emissiveIntensity={0.8}
          />
        </mesh>
      ))}
      {worldBoxes
        .filter((b) => b.id.startsWith("hq.v2.WORK-") || b.id === "hq.v2.CMD-01" || b.id === "hq.v2.CMD-02")
        .map((b) => (
          <group
            key={b.id}
            position={[b.position[0], -4.06, b.position[2] + 0.22]}
          >
            <mesh>
              <boxGeometry args={[0.9, 0.51, 0.07]} />
              <meshStandardMaterial
                color="#17262b"
                emissive="#397578"
                emissiveIntensity={0.6}
              />
            </mesh>
            <mesh position={[0, -0.32, 0]}>
              <boxGeometry args={[0.06, 0.17, 0.07]} />
              <meshStandardMaterial color="#303d40" />
            </mesh>
          </group>
        ))}
      {/* Six rack fronts now follow the OWNER-APPROVED positions (not old four proxies). */}
      {worldBoxes
        .filter((b) => b.id.startsWith("hq.v2.SRV-"))
        .map((b) => (
          <group key={b.id} position={b.position}>
            {Array.from({ length: 9 }, (_, i) => (
              <mesh key={i} position={[-b.size[0] / 2 - 0.024, -0.82 + i * 0.2, 0]}>
                <boxGeometry args={[0.04, 0.075, b.size[2] * 0.84]} />
                <meshStandardMaterial
                  color="#678180"
                  emissive="#59a7ad"
                  emissiveIntensity={i % 3 === 0 ? 0.8 : 0.1}
                />
              </mesh>
            ))}
          </group>
        ))}
      {/* Unnamed neighbour facade envelopes: readable containment, no playable false doors. */}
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
