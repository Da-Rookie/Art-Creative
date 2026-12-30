import { createRoot } from "react-dom/client";
import App from "./app/App";
import "./app/styles.css";
import { touchInput } from "./game/input-state";
import { runtime, useSession } from "./game/runtime";
// Read-only test telemetry; tree-shaken from production builds. No teleport/control backdoor.
if (import.meta.env.DEV) {
  Object.defineProperty(window, "__DEDDROP__", {
    configurable: true,
    value: {
      snapshot: () =>
        JSON.parse(
          JSON.stringify({
            ...runtime,
            touchInput,
            session: useSession.getState(),
          }),
        ),
    },
  });
}
createRoot(document.getElementById("root")!).render(<App />);
