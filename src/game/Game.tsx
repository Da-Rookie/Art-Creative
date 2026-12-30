import { Suspense } from "react";
import { Canvas } from "@react-three/fiber";
import { Physics } from "@react-three/rapier";
import { World } from "../world/World";
import { Player } from "./Player";
import { FollowCamera } from "./Camera";
import { RuntimeTelemetry } from "./Telemetry";
import { useSession } from "./runtime";
import { cameraConfig, qualityPresets } from "./config";
import { PCFShadowMap } from "three";
export default function Game() {
  const quality = useSession((s) => s.quality),
    mode = useSession((s) => s.mode),
    debug = useSession((s) => s.debug);
  const preset = qualityPresets[quality];
  return (
    <Canvas
      shadows={preset.shadows ? { type: PCFShadowMap } : false}
      dpr={preset.dpr}
      camera={{
        position: [0, 2, -9],
        fov: cameraConfig.fov,
        near: 0.04,
        far: 90,
      }}
      gl={{ antialias: true, powerPreference: "high-performance" }}
      fallback={
        <p className="gpu-fallback">
          WebGL2 is unavailable. Enable hardware acceleration and reload.
        </p>
      }
    >
      <color attach="background" args={["#8c998e"]} />
      <Suspense fallback={null}>
        <Physics
          gravity={[0, -9.81, 0]}
          timeStep={1 / 60}
          paused={mode === "paused" || mode === "error"}
          debug={import.meta.env.DEV && debug}
        >
          <World />
          <Player />
          <FollowCamera />
          <RuntimeTelemetry />
        </Physics>
      </Suspense>
    </Canvas>
  );
}
