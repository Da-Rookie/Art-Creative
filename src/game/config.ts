export const controllerConfig = {
  dt: 1 / 60,
  height: 1.8,
  radius: 0.3,
  halfHeight: 0.6,
  offset: 0.015,
  walkSpeed: 1.9,
  runSpeed: 3.7,
  acceleration: 8,
  deceleration: 10,
  gravity: 9.81,
  stepHeight: 0.23,
  stepWidth: 0.08,
  groundSnap: 0.3,
};
export const cameraConfig = {
  fov: 60,
  anchorHeight: 1.45,
  distance: 3.25,
  min: 1.5,
  max: 4.5,
  padding: 0.22,
};
export const qualityPresets = {
  low: { dpr: 1, shadows: false, shadowSize: 512 },
  medium: { dpr: 1.25, shadows: true, shadowSize: 1024 },
  high: { dpr: 1.75, shadows: true, shadowSize: 2048 },
} as const;
export type Quality = keyof typeof qualityPresets;
