import { useEffect, useRef, useState, type PointerEvent } from "react";
import { clearInput, joystickAxis, touchInput } from "../game/input-state";
import { orbitCamera, zoomCamera } from "../game/camera-input";
import { runtime, useSession } from "../game/runtime";

/** Pointer ownership is per control, allowing movement and camera simultaneously. */
export function TouchControls() {
  const prompt = useSession((s) => s.prompt);
  const [running, setRunning] = useState(false);
  const stick = useRef<{
    id: number;
    x: number;
    y: number;
    radius: number;
  } | null>(null);
  const look = useRef<{ id: number; x: number; y: number } | null>(null);
  const knob = useRef<HTMLSpanElement>(null);
  useEffect(() => () => clearInput(), []);

  const moveStick = (e: PointerEvent<HTMLDivElement>) => {
    const p = stick.current;
    if (!p || p.id !== e.pointerId) return;
    const axis = joystickAxis(e.clientX - p.x, e.clientY - p.y, p.radius);
    touchInput.forward = axis.forward;
    touchInput.right = axis.right;
    if (knob.current)
      knob.current.style.transform = `translate(${axis.knobX}px, ${axis.knobY}px)`;
  };
  const releaseStick = (e: PointerEvent<HTMLDivElement>) => {
    if (stick.current?.id !== e.pointerId) return;
    stick.current = null;
    touchInput.forward = 0;
    touchInput.right = 0;
    if (knob.current) knob.current.style.transform = "translate(0, 0)";
    if (e.currentTarget.hasPointerCapture(e.pointerId))
      e.currentTarget.releasePointerCapture(e.pointerId);
  };
  const releaseLook = (e: PointerEvent<HTMLDivElement>) => {
    if (look.current?.id !== e.pointerId) return;
    look.current = null;
    if (e.currentTarget.hasPointerCapture(e.pointerId))
      e.currentTarget.releasePointerCapture(e.pointerId);
  };
  return (
    <div
      className="touch-controls"
      aria-label="Touch game controls"
      onContextMenu={(e) => e.preventDefault()}
    >
      <div
        className="touch-look"
        role="group"
        aria-label="Camera look area"
        onPointerDown={(e) => {
          if (look.current || (e.pointerType === "mouse" && e.button !== 0))
            return;
          e.preventDefault();
          look.current = { id: e.pointerId, x: e.clientX, y: e.clientY };
          e.currentTarget.setPointerCapture(e.pointerId);
        }}
        onPointerMove={(e) => {
          const p = look.current;
          if (!p || p.id !== e.pointerId) return;
          orbitCamera(e.clientX - p.x, e.clientY - p.y);
          p.x = e.clientX;
          p.y = e.clientY;
        }}
        onPointerUp={releaseLook}
        onPointerCancel={releaseLook}
        onLostPointerCapture={releaseLook}
      >
        <span>SWIPE TO LOOK</span>
      </div>
      <div className="touch-move">
        <div
          className="joystick"
          role="group"
          aria-label="Movement joystick"
          onPointerDown={(e) => {
            if (stick.current || (e.pointerType === "mouse" && e.button !== 0))
              return;
            e.preventDefault();
            const rect = e.currentTarget.getBoundingClientRect();
            stick.current = {
              id: e.pointerId,
              x: rect.left + rect.width / 2,
              y: rect.top + rect.height / 2,
              radius: rect.width * 0.32,
            };
            e.currentTarget.setPointerCapture(e.pointerId);
            moveStick(e);
          }}
          onPointerMove={moveStick}
          onPointerUp={releaseStick}
          onPointerCancel={releaseStick}
          onLostPointerCapture={releaseStick}
        >
          <span className="joystick-ring" aria-hidden="true" />
          <span ref={knob} className="joystick-knob" aria-hidden="true" />
        </div>
        <span className="touch-caption">MOVE</span>
      </div>
      <div className="touch-actions">
        <button
          className="touch-interact"
          disabled={!prompt}
          onClick={() => {
            if (
              useSession.getState().mode === "playing" &&
              useSession.getState().prompt
            )
              runtime.requestedInteraction++;
          }}
          aria-label="Inspect unusual book"
        >
          {prompt ? "Inspect book" : "Interact"}
        </button>
        <button
          aria-label="Toggle running"
          aria-pressed={running}
          onClick={() => {
            touchInput.sprint = !running;
            setRunning(!running);
          }}
        >
          {running ? "Run · ON" : "Run · OFF"}
        </button>
        <div className="touch-zoom" role="group" aria-label="Camera zoom">
          <button aria-label="Zoom camera in" onClick={() => zoomCamera(-0.4)}>
            +
          </button>
          <button aria-label="Zoom camera out" onClick={() => zoomCamera(0.4)}>
            −
          </button>
        </div>
      </div>
    </div>
  );
}
