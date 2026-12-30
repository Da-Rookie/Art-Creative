# Local IDE Workspace — Art Creative / DedDrop

**Purpose:** Make this project independently usable from its local folder in an IDE or coding agent.

## Operating principle

The checked-out project folder is the complete working context. Read and edit the files that are present in that folder. Do not resolve the project through a hosted repository, remote account, branch name, PR, or web-based source.

This project may be opened from a ZIP, copied folder, external drive, local Git checkout, or another IDE workspace. All are valid. The agent must not assume how the folder arrived.

## Hard boundaries

- Do not run `git clone`, `git fetch`, `git pull`, `git push`, `git switch`, `git checkout`, or any remote/branch synchronization command.
- Do not add, change, inspect, or rely on Git remotes.
- Do not open or navigate to a hosted repository, create PRs, or use a remote branch as a source of truth.
- Do not infer that the local folder is connected to any particular Git account.
- Do not require Git to inspect, edit, run, build, or test the project.
- Local Git commands that inspect or preserve local work are optional only when the user explicitly asks. Never rewrite history, reset, clean, or discard changes.
- Never overwrite an existing user file or local modification without first inspecting it and preserving a recoverable copy.
- Do not delete production assets, Blender files, GLBs, evidence, receipts, manifests, or historical records merely because they appear unused.

## Source-of-truth order

1. The latest explicit Product Owner decision recorded in the project files.
2. Current active source files and machine-readable manifests identified by `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`.
3. Current status and handoff documents: `PROJECT_STATUS.md`, `AGENTS.md`, and this file.
4. Domain specifications and decision register under `docs/`.
5. Historical journals and evidence, which explain prior work but do not automatically define current instructions.

If a path listed by a document does not exist in the opened folder, report the missing local file. Do not retrieve it from a remote service or invent its contents.

## Start-up sequence in an IDE

1. Confirm the opened workspace root and inspect its top-level files.
2. Read `README.md`, `LOCAL_WORKSPACE.md`, `AGENTS.md`, and `PROJECT_STATUS.md`.
3. Read `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` before any geometry or Blender task.
4. Read the relevant decision and domain documents before changing implementation.
5. Inspect local modifications before editing. Preserve user work.
6. Check locally available Node.js, npm, Python, and Blender versions. Do not install or download tools without permission.
7. Run only commands supported by the local files and installed tools. Record exact commands, environment, outputs, and limitations.

## Local development

Use the project scripts declared in `package.json` and the lockfile already present in the folder. Prefer `npm ci` when dependencies need to be installed and the user has authorized package installation; otherwise inspect the existing dependency state first.

Typical commands:

```sh
npm run dev
npm run verify:m4-source
npm run verify:brand
npm run verify:runtime-assets
npm run typecheck
npm run lint
npm test
npm run build
npm run test:production
npm run test:e2e
```

For Blender, first verify the local executable and version. Use only the active driver and paths declared in the geometry authority. Do not use retired standalone entry points.

## Reporting

Report local file paths, what changed, what was preserved, commands actually executed, observed results, and blockers. Do not report a test as passed unless it was run successfully in this workspace. Do not claim browser visual approval, Form Gate, Runtime Gate, or release readiness from static checks alone.

## User-owned handoff

The next agent should be able to open this folder in an IDE and continue without any hosted repository context. The project folder and its files—not a remote branch—are the handoff artifact.
