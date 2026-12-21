# DedDrop runtime GLB HTTP smoke check — 21 Dec 2026

## Scope

Read-only smoke check against the Vercel Preview deployment for branch `feat/engine-foundation`, commit `a79b20f7355a0a08561775b8f439b0b062012d55`.

Preview: https://deddrop-fseaajpqi-darookies-projects.vercel.app

## Result

**PASS — 15/15 runtime GLB endpoints returned HTTP 200 with content type `model/gltf-binary`.**

| Asset | Low | Medium | High |
|---|---:|---:|---:|
| Bookstore | 200 | 200 | 200 |
| Facade | 200 | 200 | 200 |
| HQ | 200 | 200 | 200 |
| Secret shelf | 200 | 200 | 200 |
| Stairs | 200 | 200 | 200 |

The deployment root also returned HTTP 200, and the public runtime manifest returned HTTP 200 with JSON content type.

## Verification boundary

This check establishes that the deployed static files are reachable and served with the expected GLB MIME type. It does **not** establish that Three.js successfully decodes every Draco payload, that materials render correctly, that model transforms align with the collision layout, or that the player can traverse the scene. Those require an actual browser/WebGL runtime session and owner visual review.

No GLB, source geometry, collider, player spawn, or brand asset was modified. No merge to `main` or production deployment was performed.
