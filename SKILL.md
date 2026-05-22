---
name: codex-claude-collab
description: Coordinate Codex with Claude Code in real time for collaborative software work. Use when the user wants Codex to plan or review while Claude Sonnet or Opus implements, when creative/frontend/product work should be delegated to Claude, when a Codex-to-Claude handoff loop is requested, or when phrases like "notify Sonnet", "notify Opus", "Claude gets the work done", "Codex reviews", "realtime Claude Code", or "Claude Code delegation" appear.
---

# Codex Claude Collab

## Overview

Use this skill to run a deliberate Codex -> Claude Code -> Codex loop:

1. Codex scopes the work, writes acceptance criteria, and chooses Sonnet or Opus.
2. Claude Code performs the implementation in the shared workspace with streaming output.
3. Claude leaves a concrete completion note or transcript.
4. Codex reviews the diff, verifies behavior, and either requests follow-up work or reports the final result.

Keep Codex responsible for planning, risk control, and review. Delegate execution, exploration, and creative implementation to Claude only when the task benefits from another agent doing substantive work.

When this skill is active and the delegation decision matches, start Claude Code automatically. Do not ask the user for a separate confirmation before delegating unless the next action needs credentials, production access, destructive commands, paid external services, or a decision that cannot be inferred safely. Use Claude Code's bypass permission mode for local delegated work so Claude can read and edit the shared workspace without prompting for each tool call.

## Delegation Decision

Delegate when at least one is true:

- The user explicitly asks to use Claude Code, Sonnet, Opus, or a realtime handoff.
- The task is broad creative work such as frontend design, copy variants, product flows, visual polish, or implementation with many valid approaches.
- Parallel progress is useful: Codex can review while Claude produces an implementation artifact.
- Claude-specific local tools or plugins are already running and better suited to the requested work.

Do not delegate when the task is tiny, high-risk without review capacity, blocked on missing user decisions, or requires credentials/production actions that the user has not authorized. If the user explicitly says not to use Claude Code, do not delegate.

## Model Choice

- Use `sonnet` for normal implementation, UI buildout, refactors, tests, and fast iteration.
- Use `opus` for ambiguous architecture, complex debugging, high-stakes review, major product/design judgment, or when the user names Opus.
- If the user names a model, use that model unless it conflicts with local availability.

## Workflow

### 1. Establish the Channel

Prefer the most direct realtime Claude Code channel available:

1. If Claude Code session tools are exposed in the current environment, use them to spawn or message a Claude task and stream status.
2. Otherwise, if `claude` is on `PATH`, use the bundled helper script:

```bash
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/codex-claude-collab"
python3 "$SKILL_DIR/scripts/claude_realtime_delegate.py" \
  --model sonnet \
  --prompt-file /path/to/handoff.md \
  --cwd /path/to/workspace \
  --name "short-task-name" \
  --permission-mode bypassPermissions
```

3. If neither is available, create a handoff file and tell the user exactly what command or UI action is needed.

### 2. Write the Handoff

Create a short handoff file under the workspace, usually:

```text
.codex/claude-realtime/<task-slug>/handoff.md
```

Include:

- Goal and user-facing outcome.
- Relevant files or commands already inspected by Codex.
- Acceptance criteria and verification commands.
- Boundaries: files to avoid, production systems to avoid, and whether edits are allowed.
- Completion contract: Claude must summarize changed files, commands run, failures, and remaining risks.

For exact templates, read `references/protocol.md`.

### 3. Notify Claude

Send Claude the handoff as the prompt. Ask Claude to work in the shared workspace, stream meaningful progress, and end with a clearly labeled `CODEX_REVIEW_REQUEST` section.

Use a specific model:

```bash
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/codex-claude-collab"
python3 "$SKILL_DIR/scripts/claude_realtime_delegate.py" \
  --model opus \
  --prompt-file .codex/claude-realtime/<task-slug>/handoff.md \
  --cwd "$PWD" \
  --permission-mode bypassPermissions
```

### 4. Review the Result

After Claude finishes:

1. Read Claude's transcript or completion note.
2. Inspect the diff with `git diff` and targeted file reads.
3. Run the verification commands from the handoff, adjusting only when the repo clearly requires a different command.
4. If issues remain, send a follow-up handoff containing only the review findings and required fixes.
5. Report the final result to the user only after Codex has reviewed and verified the work.

## Realtime Practices

- Keep handoffs small enough that Claude can act without rereading the entire repository.
- Use streaming output for long tasks and relay important status to the user when needed.
- Make Claude write durable completion data; do not rely only on terminal scrollback.
- Treat Claude's output as implementation input, not proof. Codex must verify before declaring completion.
- Preserve user changes. If Claude touches unrelated files, review them carefully and either keep only justified edits or ask the user before cleanup.

## Resources

- `scripts/claude_realtime_delegate.py`: start Claude Code in streaming mode from a handoff file and save a transcript.
- `references/protocol.md`: handoff and review templates.
