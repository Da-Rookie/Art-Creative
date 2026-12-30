import {
  Component,
  lazy,
  Suspense,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";
import { TouchControls } from "./TouchControls";
import { useInput } from "../game/input";
import { fatal, pause, resume, runtime, useSession } from "../game/runtime";
import type { Quality } from "../game/config";
const Game = lazy(() => import("../game/Game"));
const zoneNames = {
  street: "European street",
  bookshop: "The bookstore",
  passage: "Service stair",
  hq: "DedDrop headquarters",
};
class Boundary extends Component<{ children: ReactNode }, { error: boolean }> {
  state = { error: false };
  static getDerivedStateFromError() {
    return { error: true };
  }
  componentDidCatch(error: Error) {
    fatal(error.message);
  }
  render() {
    return this.state.error ? null : this.props.children;
  }
}
function Diagnostics() {
  const [s, set] = useState(runtime.stats);
  useEffect(() => {
    const t = setInterval(() => set({ ...runtime.stats }), 1000);
    return () => clearInterval(t);
  }, []);
  return (
    <output className="diagnostics">
      {s.fps.toFixed(0)} FPS · p95 {s.p95.toFixed(1)} ms · {s.drawCalls} calls ·{" "}
      {(s.triangles / 1000).toFixed(1)}k tris
    </output>
  );
}
function Menu() {
  const { mode, quality, reducedMotion, error, touchControls, fullDetailReview } = useSession();
  const primary = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    if (mode === "ready" || mode === "paused" || mode === "error")
      primary.current?.focus();
  }, [mode]);
  if (mode === "playing") return null;
  return (
    <div className="scrim">
      <section className="menu" aria-labelledby="menu-title">
        <p className="eyebrow">ART CREATIVE / PLAYABLE STUDY 001</p>
        <h1 id="menu-title">
          {mode === "error"
            ? "Connection interrupted"
            : mode === "paused"
              ? "Take a moment."
              : "Some stories live below."}
        </h1>
        <p className="intro">
          {mode === "error"
            ? error
            : mode === "paused"
              ? "Your place in the world is waiting."
              : "Enter the bookstore. Find what doesn’t belong. Follow the passage beneath the ordinary."}
        </p>
        {mode !== "error" && (
          <>
            {touchControls ? (
              <div className="controls-grid touch-instructions">
                <span>Left stick · Move</span>
                <span>Right swipe · Look</span>
                <span>Run · Toggle</span>
                <span>+ / − · Zoom</span>
                <span>Inspect · Interact</span>
                <span>Ⅱ · Pause</span>
              </div>
            ) : (
              <div className="controls-grid">
                <span>
                  <kbd>W A S D</kbd> Move
                </span>
                <span>
                  <kbd>SHIFT</kbd> Run
                </span>
                <span>
                  <kbd>DRAG</kbd> Orbit
                </span>
                <span>
                  <kbd>SCROLL</kbd> Zoom
                </span>
                <span>
                  <kbd>E</kbd> Interact
                </span>
                <span>
                  <kbd>ESC</kbd> Pause
                </span>
              </div>
            )}
            <label className="setting">
              <span>Touch controls</span>
              <input
                type="checkbox"
                checked={touchControls}
                onChange={(e) =>
                  useSession.setState({ touchControls: e.target.checked })
                }
              />
            </label>
            <label className="setting">
              Graphics{" "}
              <select
                aria-label="Graphics quality"
                value={quality}
                onChange={(e) =>
                  useSession.setState({ quality: e.target.value as Quality })
                }
              >
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
              </select>
            </label>
            <label className="setting">
              <span>Full-detail asset review</span>
              <input
                type="checkbox"
                checked={fullDetailReview}
                onChange={(e) =>
                  useSession.setState({ fullDetailReview: e.target.checked })
                }
              />
            </label>
            <label className="setting">
              <span>Reduced motion</span>
              <input
                type="checkbox"
                checked={reducedMotion}
                onChange={(e) =>
                  useSession.setState({ reducedMotion: e.target.checked })
                }
              />
            </label>
          </>
        )}
        <button
          ref={primary}
          className="primary"
          disabled={mode === "loading"}
          onClick={() => (mode === "error" ? location.reload() : resume())}
        >
          {mode === "loading"
            ? "Preparing the world…"
            : mode === "error"
              ? "Reload safely"
              : mode === "paused"
                ? "Resume exploration →"
                : "Enter the street →"}
        </button>
        {mode === "paused" && (
          <button
            className="secondary"
            onClick={() => {
              runtime.resetRequested = true;
              resume();
            }}
          >
            Recover to street
          </button>
        )}
        <p className="prototype-note">
          GLB asset review build · full-detail preview override {fullDetailReview ? "ON" : "OFF"}
          <br />
          This preview override loads High-detail assets; it does not certify Form or Runtime.
          <br />
          {touchControls
            ? "Touch controls · Landscape recommended"
            : "Desktop keyboard + mouse"}
          <br />
          Runtime QA and final production approval pending
        </p>
      </section>
    </div>
  );
}
export default function App() {
  useInput();
  const { zone, mode, prompt, door, touchControls } = useSession();
  useEffect(() => {
    const canvas = document.createElement("canvas");
    const context = canvas.getContext("webgl2");
    if (!context)
      fatal(
        "WebGL2 is unavailable. Enable hardware acceleration or try a browser with WebGL2 support.",
      );
    else context.getExtension("WEBGL_lose_context")?.loseContext();
    const timeout = setTimeout(() => {
      if (!runtime.ready && useSession.getState().mode === "loading")
        fatal(
          "The world could not finish loading. Check your connection, then reload.",
        );
    }, 45000);
    return () => clearTimeout(timeout);
  }, []);
  return (
    <main className={touchControls ? "touch-mode" : undefined}>
      <div className="viewport">
        <Boundary>
          <Suspense fallback={null}>
            <Game />
          </Suspense>
        </Boundary>
      </div>
      <header className="topbar">
        <a
          href="#experience"
          aria-label="Art Creative home"
          onClick={(e) => {
            e.preventDefault();
            pause();
          }}
        >
          ART <b>CREATIVE</b>
          <span className="edition">/ DEDDROP</span>
        </a>
        <span className="status">
          <i /> VALIDATION BUILD
        </span>
      </header>
      {mode === "playing" && (
        <>
          <div className="location">
            <p className="eyebrow">YOU ARE HERE</p>
            <h2>{zoneNames[zone]}</h2>
            <p>
              {zone === "street"
                ? "A quiet storefront. An unexpected story."
                : zone === "bookshop"
                  ? door === "open"
                    ? "The shelf is open. The way below is real."
                    : "There is something unusual in the rear shelf."
                  : zone === "passage"
                    ? "Follow the stairs. The return path stays open."
                    : "Under the bookstore. Welcome to DedDrop."}
            </p>
          </div>
          <button
            className="pause"
            aria-label="Pause exploration"
            onClick={pause}
          >
            Ⅱ <span>Pause</span>
          </button>
          <div className="crosshair" aria-hidden="true" />
          <div className="interaction" aria-live="polite">
            {prompt ? (
              <>
                {!touchControls && <kbd>E</kbd>}{" "}
                {touchControls ? "Tap Inspect book" : "Inspect unusual book"}
              </>
            ) : door === "opening" ? (
              "Opening the hidden passage…"
            ) : null}
          </div>
          {touchControls && <TouchControls />}
          <footer className="hud">
            <span>
              <kbd>WASD</kbd> Move <kbd>SHIFT</kbd> Run <kbd>DRAG</kbd> Look{" "}
              <kbd>E</kbd> Interact
            </span>
            <span>GLB ASSET REVIEW · RUNTIME QA PENDING</span>
          </footer>
        </>
      )}
      <Menu />
      {import.meta.env.DEV && <Diagnostics />}
    </main>
  );
}
