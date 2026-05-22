#!/usr/bin/env node

const fs = require("fs");
const os = require("os");
const path = require("path");

const skillName = "codex-claude-collab";
const sourceRoot = path.resolve(__dirname, "..");
const codexHome = process.env.CODEX_HOME || path.join(os.homedir(), ".codex");
const skillsRoot = path.join(codexHome, "skills");
const targetRoot = path.join(skillsRoot, skillName);

const files = [
  ["SKILL.md"],
  ["agents", "openai.yaml"],
  ["references", "protocol.md"],
  ["scripts", "claude_realtime_delegate.py"],
];

function copyFile(relativeParts) {
  const source = path.join(sourceRoot, ...relativeParts);
  const target = path.join(targetRoot, ...relativeParts);

  if (!fs.existsSync(source)) {
    throw new Error(`Missing installer source file: ${source}`);
  }

  fs.mkdirSync(path.dirname(target), { recursive: true });
  fs.copyFileSync(source, target);

  if (relativeParts.join("/") === "scripts/claude_realtime_delegate.py") {
    fs.chmodSync(target, 0o755);
  }
}

fs.mkdirSync(targetRoot, { recursive: true });

for (const relativeParts of files) {
  copyFile(relativeParts);
}

console.log(`Installed ${skillName} to ${targetRoot}`);
console.log("");
console.log("Restart Codex if it is already running, then use:");
console.log(`  Use $${skillName} to coordinate a Codex plan, Claude implementation, and Codex review loop.`);
