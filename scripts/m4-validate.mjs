/** Persist observed engineering checks; does not approve artistic/runtime gates. */
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
const out = 'production/generated/m4-production/review/validation-results.json';
const checks = [
  ['source-authority', 'node', ['scripts/verify-m4-source-authority.mjs']],
  ['typecheck', 'npm', ['run', 'typecheck']],
  ['lint', 'npm', ['run', 'lint']],
  ['vitest', 'npm', ['test']],
  ['python-regressions', 'python', ['-m', 'unittest', 'discover', '-s', 'tests/python', '-v']],
  ['production-build', 'npm', ['run', 'build']],
];
if (process.env.BLENDER_EXECUTABLE_PATH) checks.push([
  'native-text-transform', process.env.BLENDER_EXECUTABLE_PATH,
  ['-b', '-t', '1', '--python-exit-code', '1', '--python', 'tests/blender/test_m4_text_transform.py'],
]);
const results = [];
for (const [id, command, args] of checks) {
  const start = performance.now();
  const result = spawnSync(command, args, { encoding: 'utf8', maxBuffer: 5 * 1024 * 1024 });
  const text = (result.stdout ?? '') + (result.stderr ?? '');
  results.push({ id, command: [command, ...args], exitCode: result.status,
    status: result.status === 0 ? 'PASS' : 'FAIL', seconds: (performance.now() - start) / 1000,
    output: text.trim(), error: result.error?.message ?? null });
  console.log(id, result.status === 0 ? 'PASS' : 'FAIL');
  if (result.status !== 0) break;
}
const protectedFiles = ['src/world/layout.ts', 'public/assets/brand/deddrop/deddrop-logo-original.jpeg'];
writeFileSync(out, JSON.stringify({ schema: 'deddrop.m4.engineering-validation.v1',
  observedAt: new Date().toISOString(), status: results.length === checks.length && results.every(x => x.status === 'PASS') ? 'PASS_ENGINEERING_ONLY' : 'FAIL',
  protectedFiles: Object.fromEntries(protectedFiles.map(p => [p, createHash('sha256').update(readFileSync(p)).digest('hex')])),
  checks: results, notProven: ['M4 artistic acceptance', 'Full gameplay E2E with M4 assets', 'Device FPS', 'Owner Form/Runtime approval'],
}, null, 2) + '\n');
if (results.some(r => r.status !== 'PASS')) process.exitCode = 1;
