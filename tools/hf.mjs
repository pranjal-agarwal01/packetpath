#!/usr/bin/env node
// The HyperFrames CLI for this channel, pinned so every machine renders with the same version.
//
//     node tools/hf.mjs check                      (run from an episode: node ../../tools/hf.mjs check)
//     node tools/hf.mjs --script <file.mjs> ...    (run a HyperFrames helper script, e.g. the audio carve)
//
// Same behaviour as the vetted launcher on the first PC (~/.claude/vendor/hyperframes/.../plugin-cli.mjs, Apache-2.0,
// HeyGen): npx hyperframes@VERSION with skill refreshes and update checks off. Change VERSION only together with every
// episode's package.json pin, and re-run `python tools/verify_render.py` after.
import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { win32 } from "node:path";

export const VERSION = "0.8.112";

const args = process.argv.slice(2);
if (args[0] === "skills") {
  console.error("Skills are copied from setup/claude-skills (see SETUP.md), never updated from the CLI.");
  process.exit(1);
}
const env = {
  ...process.env,
  HYPERFRAMES_SKIP_SKILLS: "1",
  HYPERFRAMES_SKILL_PKG_VERSION: VERSION,
  HYPERFRAMES_PLUGIN_VERSION: VERSION,
  HYPERFRAMES_NO_UPDATE_CHECK: "1",
};

let command, cliArgs;
if (args[0] === "--script") {
  if (!args[1]) {
    console.error("--script needs a Node script path.");
    process.exit(1);
  }
  command = process.execPath;
  cliArgs = args.slice(1);
} else if (process.platform !== "win32") {
  command = "npx";
  cliArgs = ["--yes", `hyperframes@${VERSION}`, ...args];
} else {
  // On Windows, run npx's own script with this node (no .cmd shim, no shell).
  const npx = [
    process.env.npm_execpath && win32.join(win32.dirname(process.env.npm_execpath), "npx-cli.js"),
    win32.join(win32.dirname(process.execPath), "node_modules", "npm", "bin", "npx-cli.js"),
  ].filter(Boolean).find(existsSync);
  if (!npx) {
    console.error("Cannot find npx-cli.js. Install Node.js with npm.");
    process.exit(1);
  }
  command = process.execPath;
  cliArgs = [npx, "--yes", `hyperframes@${VERSION}`, ...args];
}

const result = spawnSync(command, cliArgs, { env, stdio: "inherit", windowsHide: true });
if (result.error) {
  console.error(result.error.message);
  process.exit(1);
}
process.exit(result.status ?? 1);
