import { useEffect } from "react";
import { pause, resume, runtime, useSession } from "./runtime";
import { clearInput, keys } from "./input-state";
const movement = new Set([
  "KeyW",
  "KeyA",
  "KeyS",
  "KeyD",
  "ShiftLeft",
  "ShiftRight",
]);
export function useInput() {
  useEffect(() => {
    const down = (event: KeyboardEvent) => {
      const editing =
        event.target instanceof HTMLElement &&
        /INPUT|SELECT|TEXTAREA|BUTTON/.test(event.target.tagName);
      if (event.code === "Escape" && !event.repeat) {
        event.preventDefault();
        if (useSession.getState().mode === "playing") pause();
        else if (useSession.getState().mode === "paused") resume();
        return;
      }
      if (useSession.getState().mode !== "playing" || editing) return;
      if (movement.has(event.code)) {
        event.preventDefault();
        keys.add(event.code);
      }
      if (event.code === "KeyE" && !event.repeat) {
        event.preventDefault();
        runtime.requestedInteraction++;
      }
    };
    const up = (event: KeyboardEvent) => {
      keys.delete(event.code);
    };
    const visibility = () => {
      if (document.hidden) pause();
    };
    addEventListener("keydown", down);
    addEventListener("keyup", up);
    addEventListener("blur", pause);
    addEventListener("orientationchange", pause);
    document.addEventListener("visibilitychange", visibility);
    return () => {
      removeEventListener("keydown", down);
      removeEventListener("keyup", up);
      removeEventListener("blur", pause);
      removeEventListener("orientationchange", pause);
      document.removeEventListener("visibilitychange", visibility);
      clearInput();
    };
  }, []);
}
