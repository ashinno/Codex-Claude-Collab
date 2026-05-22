# Codex Claude Collab

A Codex skill for coordinating a real-time Codex and Claude Code workflow.

Codex plans the work, delegates implementation to Claude Code Sonnet or Opus, then reviews the diff and verifies the result before responding to the user.

## What It Does

- Automatically starts Claude Code when delegation criteria match.
- Uses Claude Code streaming output and transcript capture.
- Defaults local delegated work to `bypassPermissions` so Claude can edit the shared workspace without per-tool approval prompts.
- Keeps Codex responsible for final review, verification, and user response.
- Provides handoff and follow-up templates for Codex -> Claude -> Codex loops.

## Install

Clone this repo into your Codex skills directory:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/ashinno/Codex-Claude-Collab.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/codex-claude-collab"
```

Then invoke it in Codex:

```text
Use $codex-claude-collab to coordinate a Codex plan, Claude implementation, and Codex review loop.
```

## Requirements

- Codex with local skills support.
- Claude Code installed and available as `claude` on `PATH`.

## Safety Boundary

The skill bypasses local Claude Code approval prompts for delegated workspace edits. It still instructs agents not to bypass operating system, account, repository, service authorization, credentials, production access, destructive commands, or explicit user instructions not to use Claude.
