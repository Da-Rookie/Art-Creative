# Mobile controls validation — before M4

Requested by the Product Owner on 2026-10-20 for mobile-browser review. This activates
previously P2 touch controls on `feat/engine-foundation`; it does not approve dimensions,
final character/art, Function/Form/Runtime gates, a main merge or production release.

## Controls

- **Left joystick:** camera-relative analog movement. Small movement stays within a radial
  dead zone; drag farther for full walking speed. Releasing stops input with physical braking.
- **Right swipe area:** orbit camera using a second independent finger while moving.
- **Run:** toggles running; release the joystick to stop even while Run is ON.
- **Interact / Inspect book:** becomes enabled near the unusual book, using the same range,
  facing, line-of-sight and deterministic mechanism guards as keyboard E.
- **+ / −:** zoom in/out with the same camera collision protection.
- **Pause:** opens settings and recovery. Pause, lost focus, hidden tab or rotation clears
  input and resets running; resume requires a new touch.

Touch-capable devices enable the controls automatically and start at Low graphics.
The menu's **Touch controls** checkbox supports hybrids or manual opt-in/out. A small
window alone does not enable touch controls on a mouse-only desktop.
Landscape is recommended; portrait works. Safe-area spacing and scrollable short-screen
menus keep controls accessible. Browser page zoom is not disabled globally.

## Engineering

`src/game/input-state.ts` combines keyboard and analog touch into one bounded movement
intent. `Player.tsx` passes it to the existing fixed-step Rapier controller. No control
writes player transforms. `TouchControls.tsx` owns each active pointer independently,
using capture/release/cancel handling and direct knob positioning without per-move React
renders. Camera gestures use client-coordinate deltas through `camera-input.ts`, avoiding
mobile `movementX/Y` assumptions. Native mouse camera input also uses pointer ownership.

API reference consulted: [MDN Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events).
No new dependency, generated asset, paid service or source logo modification.

## Validation and practical limits

The test suite drives Chromium's actual emulated touch input through visible controls,
including simultaneous fingers and cancellation. Telemetry is read-only and stripped
from production; no gameplay setters are available to the tests.

This environment provides desktop Chromium 133 with SwiftShader software rendering.
Mobile viewport/touch emulation is not a physical Android/iOS device or Safari test and
provides no real mobile GPU FPS guarantee. The existing world/character are still
engineering proxies. Device acceptance remains pending the owner's mobile-browser review.

## Observed evidence

- `npm run lint`, TypeScript/build and immutable-logo verification pass.
- `npm test`: 18/18 pass, including radial dead zone, bounded combined input and reset behavior.
- Mobile browser suite: 2/2 pass. Simultaneous move/look fingers, independent release,
  cancellation, zoom, run toggle, focus loss and orientation pause were checked at
  390×844 portrait and 844×390 landscape.
- Full touch-only round trip: street → shelf → stairs → HQ → street; one Canvas,
  zero recoveries, one accepted shelf command, zero browser errors.
- The automated joystick driver slows near corners and waits for actual velocity to
  settle at waypoints; real acceleration/braking and colliders stay active throughout.

[Mobile test results](evidence/mobile/browser-tests.json) ·
[Raw touch journey](evidence/mobile/touch-journey.json) ·
[Portrait controls](evidence/mobile/portrait-controls.png) ·
[Landscape controls](evidence/mobile/landscape-controls.png) ·
[HQ arrival](evidence/mobile/hq-touch-arrival.png)

Desktop regression also passes 3/3 after the input refactor, including the full
keyboard route, camera orbit/zoom, focus/recovery and failed-asset UI. See
[desktop regression summary](evidence/mobile/desktop-regression-tests.json) and
[raw regression journey](evidence/mobile/desktop-journey.json). Initial foundation
benchmark evidence remains unchanged; these tests do not approve production FPS.

Production `dist` smoke also passes: mobile controls auto-enable, Run toggles,
pause/resume resets it, and no development hook or runtime error is present.
[Production smoke evidence](evidence/runtime/production-smoke.json).
