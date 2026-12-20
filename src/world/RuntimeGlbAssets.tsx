import { useMemo } from "react";
import { useGLTF } from "@react-three/drei";
import type { Mesh } from "three";
import type { Quality } from "../game/config";

const runtimeAssetUrls = {
  bookstore: {
    low: "/assets/deddrop/runtime/bookstore-low.glb",
    medium: "/assets/deddrop/runtime/bookstore-medium.glb",
    high: "/assets/deddrop/runtime/bookstore-high.glb",
  },
  facade: {
    low: "/assets/deddrop/runtime/facade-low.glb",
    medium: "/assets/deddrop/runtime/facade-medium.glb",
    high: "/assets/deddrop/runtime/facade-high.glb",
  },
  hq: {
    low: "/assets/deddrop/runtime/hq-low.glb",
    medium: "/assets/deddrop/runtime/hq-medium.glb",
    high: "/assets/deddrop/runtime/hq-high.glb",
  },
  shelf: {
    low: "/assets/deddrop/runtime/shelf-low.glb",
    medium: "/assets/deddrop/runtime/shelf-medium.glb",
    high: "/assets/deddrop/runtime/shelf-high.glb",
  },
  stairs: {
    low: "/assets/deddrop/runtime/stairs-low.glb",
    medium: "/assets/deddrop/runtime/stairs-medium.glb",
    high: "/assets/deddrop/runtime/stairs-high.glb",
  },
} as const;

function RuntimeModel({ url, name }: { url: string; name: string }) {
  const { scene } = useGLTF(url);
  const instance = useMemo(() => {
    const clone = scene.clone(true);
    clone.name = name;
    clone.traverse((object) => {
      const mesh = object as Mesh;
      if (mesh.isMesh) {
        mesh.castShadow = true;
        mesh.receiveShadow = true;
      }
    });
    return clone;
  }, [name, scene]);

  return <primitive object={instance} dispose={null} />;
}

/**
 * These GLBs are authored in the connected V3/V2 world coordinate frame.
 * Structural Rapier colliders remain owned by World/layout; this component
 * supplies visual geometry only. One quality tier per asset is loaded.
 */
export function RuntimeGlbAssets({ quality }: { quality: Quality }) {
  return (
    <group name="deddrop-runtime-glb-assets">
      <RuntimeModel url={runtimeAssetUrls.facade[quality]} name="deddrop.facade" />
      <RuntimeModel url={runtimeAssetUrls.bookstore[quality]} name="deddrop.bookstore" />
      <RuntimeModel url={runtimeAssetUrls.stairs[quality]} name="deddrop.stairs" />
      <RuntimeModel url={runtimeAssetUrls.hq[quality]} name="deddrop.hq" />
    </group>
  );
}

export function RuntimeShelfGlb({ quality }: { quality: Quality }) {
  return (
    <RuntimeModel
      url={runtimeAssetUrls.shelf[quality]}
      name="deddrop.secret-shelf"
    />
  );
}

export const runtimeAssetManifest = runtimeAssetUrls;
