import { useEffect, useRef } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import { fatal, runtime, useSession } from "./runtime";

export function RuntimeTelemetry() {
  const samples = useRef<number[]>([]),
    elapsed = useRef(0);
  const { gl } = useThree();
  useEffect(() => {
    runtime.canvasMounts++;
    const lost = (e: Event) => {
      e.preventDefault();
      fatal(
        "The graphics context was lost. Reload to safely restore the world.",
      );
    };
    gl.domElement.addEventListener("webglcontextlost", lost);
    return () => gl.domElement.removeEventListener("webglcontextlost", lost);
  }, [gl]);
  useFrame((_, dt) => {
    if (!runtime.ready && runtime.simulationTicks > 2) {
      runtime.ready = true;
      useSession.setState({ mode: "ready" });
    }
    if (useSession.getState().mode !== "playing") return;
    if (dt > 0 && dt < 2) samples.current.push(dt * 1000);
    if (samples.current.length > 600) samples.current.shift();
    elapsed.current += dt;
    if (elapsed.current > 1) {
      elapsed.current = 0;
      const s = [...samples.current].sort((a, b) => a - b);
      runtime.stats = {
        fps: 1000 / (s.reduce((a, b) => a + b, 0) / s.length),
        p50: s[Math.floor(s.length * 0.5)] ?? 0,
        p95: s[Math.floor(s.length * 0.95)] ?? 0,
        drawCalls: gl.info.render.calls,
        triangles: gl.info.render.triangles,
        geometries: gl.info.memory.geometries,
        textures: gl.info.memory.textures,
      };
    }
  });
  return null;
}
