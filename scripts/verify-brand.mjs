import { createHash } from "node:crypto";
import { readFileSync, readdirSync } from "node:fs";
const path = "public/assets/brand/deddrop";
const expected =
  "b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f";
const actual = createHash("sha256")
  .update(readFileSync(path + "/deddrop-logo-original.jpeg"))
  .digest("hex");
if (actual !== expected) throw new Error("Original logo integrity violation");
if (readdirSync(path).filter((f) => f.startsWith("deddrop-logo-")).length !== 1)
  throw new Error("Unauthorized logo variant");
console.log("Original DedDrop JPEG verified byte for byte: " + actual);
