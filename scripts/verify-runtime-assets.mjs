import { createHash } from "node:crypto";
import { readFileSync, statSync } from "node:fs";
import { isAbsolute, relative, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const publicRoot = resolve(root, "public");
const manifestPath = resolve(
  publicRoot,
  "assets/deddrop/runtime/manifest.json",
);
const runtimeSourcePath = resolve(
  root,
  "src/world/RuntimeGlbAssets.tsx",
);

const manifest = JSON.parse(readFileSync(manifestPath, "utf8"));
const runtimeSource = readFileSync(runtimeSourcePath, "utf8");
const expectedIds = ["bookstore", "facade", "hq", "shelf", "stairs"];
const expectedTiers = ["low", "medium", "high"];
const expectedCount = expectedIds.length * expectedTiers.length;

if (!Array.isArray(manifest.assets) || manifest.assets.length !== expectedCount) {
  throw new Error(
    `Runtime GLB manifest must contain exactly ${expectedCount} entries`,
  );
}

const wiredUris = new Set(
  [...runtimeSource.matchAll(/"[^"]+"/g)]
    .map((match) => match[0].slice(1, -1))
    .filter(
      (uri) =>
        uri.startsWith("/assets/deddrop/runtime/") && uri.endsWith(".glb"),
    ),
);
if (wiredUris.size !== expectedCount) {
  throw new Error(
    `Runtime GLB source must wire ${expectedCount} unique URLs; found ${wiredUris.size}`,
  );
}

const seenUris = new Set();
const seenPairs = new Set();
for (const asset of manifest.assets) {
  const pair = `${asset.id}:${asset.tier}`;
  if (!expectedIds.includes(asset.id) || !expectedTiers.includes(asset.tier)) {
    throw new Error(`Unexpected runtime asset identity: ${pair}`);
  }
  if (seenPairs.has(pair)) throw new Error(`Duplicate manifest tier: ${pair}`);
  seenPairs.add(pair);

  const expectedUri = `/assets/deddrop/runtime/${asset.id}-${asset.tier}.glb`;
  if (
    typeof asset.uri !== "string" ||
    asset.uri !== expectedUri ||
    asset.uri.includes("..") ||
    asset.uri.includes("//")
  ) {
    throw new Error(`Invalid local GLB URI for ${pair}`);
  }
  if (seenUris.has(asset.uri)) throw new Error(`Duplicate GLB URI: ${asset.uri}`);
  seenUris.add(asset.uri);

  const filePath = resolve(publicRoot, asset.uri.slice(1));
  const relativePath = relative(publicRoot, filePath);
  if (isAbsolute(relativePath) || relativePath.startsWith("..")) {
    throw new Error(`GLB path escapes the public asset directory: ${asset.uri}`);
  }

  const stats = statSync(filePath);
  if (!stats.isFile() || stats.size !== asset.bytes) {
    throw new Error(
      `GLB byte-size mismatch for ${asset.uri}: expected ${asset.bytes}, found ${stats.size}`,
    );
  }
  const actualSha = createHash("sha256")
    .update(readFileSync(filePath))
    .digest("hex");
  if (actualSha !== asset.sha256) {
    throw new Error(`GLB SHA-256 mismatch for ${asset.uri}`);
  }
}

if (seenPairs.size !== expectedCount || seenUris.size !== wiredUris.size) {
  throw new Error("Runtime GLB tier coverage is incomplete");
}
for (const uri of seenUris) {
  if (!wiredUris.has(uri)) {
    throw new Error(`Manifest GLB is not wired into RuntimeGlbAssets: ${uri}`);
  }
}
for (const uri of wiredUris) {
  if (!seenUris.has(uri)) {
    throw new Error(`Runtime GLB URL is missing from the manifest: ${uri}`);
  }
}

console.log(
  `Runtime GLB integrity verified: ${seenUris.size} files, all sizes and SHA-256 hashes match.`,
);
