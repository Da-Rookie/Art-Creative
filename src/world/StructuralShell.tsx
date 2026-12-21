import { useMemo } from "react";
import { useTexture } from "@react-three/drei";
import {
  BoxGeometry,
  MeshPhysicalMaterial,
  MeshStandardMaterial,
  NoColorSpace,
  RepeatWrapping,
  SRGBColorSpace,
  type Texture,
} from "three";
import concreteBaseUrl from "../../production/authoring/m4/textures/concrete-v2-base.png";
import concreteNormalUrl from "../../production/authoring/m4/textures/concrete-v2-normal.png";
import concreteRoughUrl from "../../production/authoring/m4/textures/concrete-v2-rough.png";
import oakBaseUrl from "../../production/authoring/m4/textures/oak-v2-base.png";
import oakNormalUrl from "../../production/authoring/m4/textures/oak-v2-normal.png";
import oakRoughUrl from "../../production/authoring/m4/textures/oak-v2-rough.png";
import parquetBaseUrl from "../../production/authoring/m4/textures/parquet-base.png";
import parquetNormalUrl from "../../production/authoring/m4/textures/parquet-normal.png";
import parquetRoughUrl from "../../production/authoring/m4/textures/parquet-rough.png";
import plasterBaseUrl from "../../production/authoring/m4/textures/plaster-v2-base.png";
import plasterNormalUrl from "../../production/authoring/m4/textures/plaster-v2-normal.png";
import plasterRoughUrl from "../../production/authoring/m4/textures/plaster-v2-rough.png";
import { structuralShellBoxes } from "./structural-shell";
import type { Box, Surface } from "./layout";

type PbrSet = { base: Texture; normal: Texture; rough: Texture };
type TextureSets = { concrete: PbrSet; oak: PbrSet; parquet: PbrSet; plaster: PbrSet };

function tileTexture(source: Texture, color: boolean): Texture {
  const texture = source.clone();
  texture.wrapS = RepeatWrapping;
  texture.wrapT = RepeatWrapping;
  texture.repeat.set(1, 1);
  texture.colorSpace = color ? SRGBColorSpace : NoColorSpace;
  texture.needsUpdate = true;
  return texture;
}

function StructuralBox({
  box,
  textures,
}: {
  box: Box;
  textures: TextureSets;
}) {
  const geometry = useMemo(() => {
    const [width, height, depth] = box.size;
    const result = new BoxGeometry(width, height, depth);
    const positions = result.attributes.position;
    const normals = result.attributes.normal;
    const uvs = result.attributes.uv;
    const tile = 2.4;

    // Use world-sized UVs per face so a 18m wall does not stretch one tiny tile.
    for (let i = 0; i < positions.count; i += 1) {
      const x = positions.getX(i);
      const y = positions.getY(i);
      const z = positions.getZ(i);
      const nx = Math.abs(normals.getX(i));
      const ny = Math.abs(normals.getY(i));
      let u: number;
      let v: number;
      if (ny > 0.5) {
        u = (x + width / 2) / tile;
        v = (z + depth / 2) / tile;
      } else if (nx > 0.5) {
        u = (z + depth / 2) / tile;
        v = (y + height / 2) / tile;
      } else {
        u = (x + width / 2) / tile;
        v = (y + height / 2) / tile;
      }
      uvs.setXY(i, u, v);
    }
    uvs.needsUpdate = true;
    result.computeBoundingSphere();
    return result;
  }, [box]);

  const material = useMemo(() => {
    const source =
      box.surface === "wood"
        ? textures.parquet
        : box.surface === "plaster" || box.surface === "green"
          ? textures.plaster
          : box.surface === "steel" || box.surface === "brass"
            ? textures.oak
            : textures.concrete;
    const map = tileTexture(source.base, true);
    const normalMap = tileTexture(source.normal, false);
    const roughnessMap = tileTexture(source.rough, false);
    const color =
      box.surface === "green"
        ? "#365b4b"
        : box.surface === "steel"
          ? "#76817d"
          : box.surface === "brass"
            ? "#b08a4e"
            : "#ffffff";
    return new MeshStandardMaterial({
      map,
      normalMap,
      roughnessMap,
      color,
      roughness: box.surface === "wood" ? 0.72 : 0.88,
      metalness: box.surface === "steel" ? 0.5 : box.surface === "brass" ? 0.62 : 0.03,
      polygonOffset: true,
      polygonOffsetFactor: -1,
      polygonOffsetUnits: -1,
    });
  }, [box.surface, textures]);

  if (box.surface === "glass") {
    return (
      <mesh
        name={box.id}
        position={box.position}
        geometry={geometry}
        receiveShadow
      >
        <meshPhysicalMaterial
          color="#bed5cf"
          transparent
          opacity={0.28}
          roughness={0.16}
          metalness={0.04}
          transmission={0.12}
          depthWrite={false}
        />
      </mesh>
    );
  }

  return (
    <mesh
      name={box.id}
      position={box.position}
      geometry={geometry}
      material={material}
      castShadow
      receiveShadow
    />
  );
}

function BookstoreFinish() {
  const wood = useMemo(
    () =>
      new MeshStandardMaterial({
        color: "#69482d",
        roughness: 0.58,
        metalness: 0.04,
      }),
    [],
  );
  return (
    <group name="deddrop-bookstore-architectural-finish">
      {([-1, 1] as const).map((side) => (
        <group key={side} position={[side * 5.96, 0, 0]}>
          <mesh position={[0, 0.095, 9]} material={wood}>
            <boxGeometry args={[0.09, 0.19, 17.72]} />
          </mesh>
          <mesh position={[0, 3.91, 9]} material={wood}>
            <boxGeometry args={[0.09, 0.13, 17.72]} />
          </mesh>
        </group>
      ))}
      {/* Timber reveal around the concealed rear passage; the moving shelf
          remains the only door leaf and keeps its existing Rapier state. */}
      <mesh position={[-5.43, 1.2, 17.78]} material={wood}>
        <boxGeometry args={[0.09, 2.5, 0.12]} />
      </mesh>
      <mesh position={[-3.67, 1.2, 17.78]} material={wood}>
        <boxGeometry args={[0.09, 2.5, 0.12]} />
      </mesh>
      <mesh position={[-4.55, 2.45, 17.78]} material={wood}>
        <boxGeometry args={[1.85, 0.12, 0.12]} />
      </mesh>
    </group>
  );
}

export function StructuralShell() {
  const source = useTexture([
    concreteBaseUrl,
    concreteNormalUrl,
    concreteRoughUrl,
    oakBaseUrl,
    oakNormalUrl,
    oakRoughUrl,
    parquetBaseUrl,
    parquetNormalUrl,
    parquetRoughUrl,
    plasterBaseUrl,
    plasterNormalUrl,
    plasterRoughUrl,
  ]) as Texture[];

  const textures = useMemo<TextureSets>(
    () => ({
      concrete: { base: source[0], normal: source[1], rough: source[2] },
      oak: { base: source[3], normal: source[4], rough: source[5] },
      parquet: { base: source[6], normal: source[7], rough: source[8] },
      plaster: { base: source[9], normal: source[10], rough: source[11] },
    }),
    [source],
  );

  return (
    <group name="deddrop-visible-structural-shell">
      {structuralShellBoxes.map((box) => (
        <StructuralBox key={box.id} box={box} textures={textures} />
      ))}
      <BookstoreFinish />
    </group>
  );
}
