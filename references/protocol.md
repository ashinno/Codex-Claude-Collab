# Codex Claude Collab Protocol

## Handoff Template

````markdown
# Claude Code Handoff: <task>

You are Claude Code working in a shared workspace with Codex.

## Goal
<Describe the user-visible outcome.>

## Role Split
- Codex owns planning, final review, and final user response.
- Claude owns implementation for this handoff.
- Ask for clarification only if the work cannot proceed safely.
- Do not wait for additional user confirmation; this handoff is the authorization to proceed within the stated boundaries.
- The delegating Codex session may run Claude Code with `--permission-mode bypassPermissions` so local workspace reads/edits proceed without per-tool approval prompts.

## Workspace
- cwd: `<absolute path>`
- Relevant files:
  - `<path>`: <why it matters>

## Plan From Codex
1. <step>
2. <step>
3. <step>

## Acceptance Criteria
- <observable result>
- <observable result>

## Verification
Run these if applicable:

```bash
<command>
```

## Boundaries
- Do not edit unrelated files.
- Do not use destructive git commands.
- Do not commit unless explicitly requested.
- Do not access production systems or credentials unless the user explicitly authorized it.
- Do not bypass operating system, account, repository, or service authorization.

## Completion Contract
Finish with:

```markdown
CODEX_REVIEW_REQUEST
Summary:
- ...

Changed files:
- ...

Verification:
- `<command>`: pass/fail and key output

Risks or follow-up:
- ...
```
````

## Follow-Up Fix Template

```markdown
# Claude Code Follow-Up: <task>

Codex reviewed the previous result and found these issues:

1. <file/line or behavior>: <problem>
2. <file/line or behavior>: <problem>

Please make only the fixes needed for these findings. Keep unrelated edits unchanged. End with `CODEX_REVIEW_REQUEST`.
```

## Codex Review Checklist

- Compare actual changed files with the handoff scope.
- Check user-facing behavior, not just Claude's summary.
- Run or inspect the listed verification commands.
- Look for accidental formatting churn, generated files, secrets, and unrelated changes.
- If frontend UI changed, inspect it in a browser or screenshot when possible.
- If tests cannot run, state that clearly in the final response.

## Shell Patterns

Use Sonnet for normal implementation:

```bash
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/codex-claude-collab"
python3 "$SKILL_DIR/scripts/claude_realtime_delegate.py" \
  --model sonnet \
  --prompt-file .codex/claude-realtime/<task>/handoff.md \
  --cwd "$PWD" \
  --name "<task>" \
  --permission-mode bypassPermissions
```

Use Opus for ambiguous or high-judgment work:

```bash
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/codex-claude-collab"
python3 "$SKILL_DIR/scripts/claude_realtime_delegate.py" \
  --model opus \
  --prompt-file .codex/claude-realtime/<task>/handoff.md \
  --cwd "$PWD" \
  --name "<task>" \
  --permission-mode bypassPermissions
```
