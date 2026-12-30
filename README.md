# Art Creative — DedDrop

**Project status:** Active development / recovery and consolidation  
**Working model:** standalone local IDE workspace; project files are the source of truth.

Art Creative is a browser-native, third-person 3D exploration experience. The player enters a classic bookstore, discovers a concealed bookshelf passage, descends a physically traversable stairwell, and reaches the DedDrop headquarters directly beneath the bookstore.

## Start here

1. **[Local IDE Workspace](./LOCAL_WORKSPACE.md)** — mandatory file-first operating rules; no hosted repository or remote branch dependency.
2. **[Current Project Status](./PROJECT_STATUS.md)** — canonical current snapshot, gate truth, cleanup state and next actions.
3. **[Project Recovery & Continuation Plan](./PROJECT_RECOVERY_PLAN.md)** — recovery rationale and execution order.
4. **[Agent Handoff](./AGENT_HANDOFF.md)** — operating instructions and the handoff contract for the next agent.
5. **[Repository Cleanup Ledger](./production/REPOSITORY_CLEANUP_LEDGER.md)** — inventory and evidence-based cleanup candidates.
6. **[Documentation Governance](./docs/README.md)** — decision precedence and document ownership.
7. **[Decision Register](./docs/DECISION_REGISTER.md)** — owner decisions and their exact scope.
8. **[Active Geometry Authority](./production/M4_ACTIVE_GEOMETRY_AUTHORITY.json)** — current spatial source map.
9. **[M4 Blender Production Handoff](./production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md)** — native authoring workflow and constraints.
10. **[M5 Runtime GLB Adoption Status](./production/M5_RUNTIME_GLB_ADOPTION_STATUS.md)** — runtime GLB integration and verification boundaries.

## Product invariants

- Preserve the original DedDrop logo byte-for-byte at `public/assets/brand/deddrop/deddrop-logo-original.jpeg`.
- Preserve the connected physical route: street → bookstore → secret shelf opening → stairs → underground HQ, including reverse traversal.
- Current spatial baseline is Bookstore V3 → Stair V3 → HQ V2, subject to the active authority and decision register.
- Keep the visual direction grounded, warm and realistic; no cyberpunk reinterpretation.
- Do not claim Form, Runtime or release gates passed without current evidence and owner approval.

## Current engineering stack

React, Vite, TypeScript, Three.js, React Three Fiber, Drei, Rapier and Zustand. Exact versions are pinned in `package.json` and `package-lock.json`.

## Local development

Requires Node.js 22.12+ and npm 11.9.0 as recorded in the engineering setup.

```sh
npm ci
npm run dev
npm run typecheck
npm run lint
npm test
npm run build
```

Browser E2E and production smoke checks are separate commands documented in `ENGINEERING.md`. A command is not considered passed until it is actually run and its result recorded against the exact commit.

## Important status boundary

The repository contains a playable engineering/runtime foundation and GLB runtime integration, alongside extensive Blender production sources, checkpoints and review evidence. This does **not** by itself establish that the latest scene has passed visual review, Form Gate, Runtime Gate, target-device performance checks or release QA. See the recovery plan for the current decision path.

Historical documents and execution journals are retained as records. If they mention hosted repositories, branch names, PRs or old synchronization commands, treat those references as historical only. The current workflow is defined by [LOCAL_WORKSPACE.md](./LOCAL_WORKSPACE.md) and uses files in the opened workspace.
