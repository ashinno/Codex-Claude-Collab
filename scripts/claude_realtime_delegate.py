#!/usr/bin/env python3
"""Run Claude Code from a handoff file with streaming output and transcript capture."""

from __future__ import annotations

import argparse
import datetime as dt
import os
import pathlib
import shutil
import subprocess
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-file", required=True, help="Markdown handoff prompt for Claude Code.")
    parser.add_argument("--cwd", default=os.getcwd(), help="Workspace directory for Claude Code.")
    parser.add_argument("--model", default="sonnet", help="Claude model alias or full model name.")
    parser.add_argument("--name", default="codex-delegation", help="Claude Code session display name.")
    parser.add_argument("--log", help="Transcript path. Defaults beside the handoff file.")
    parser.add_argument("--claude-bin", default=None, help="Path to claude executable.")
    parser.add_argument("--permission-mode", default="bypassPermissions", help="Claude Code permission mode.")
    parser.add_argument("--dry-run", action="store_true", help="Print the command without running it.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    prompt_file = pathlib.Path(args.prompt_file).expanduser().resolve()
    cwd = pathlib.Path(args.cwd).expanduser().resolve()

    if not prompt_file.is_file():
        print(f"prompt file not found: {prompt_file}", file=sys.stderr)
        return 2
    if not cwd.is_dir():
        print(f"cwd not found: {cwd}", file=sys.stderr)
        return 2

    claude_bin = args.claude_bin or shutil.which("claude")
    if claude_bin is None:
        print("claude executable not found on PATH; pass --claude-bin /path/to/claude", file=sys.stderr)
        return 2
    if not pathlib.Path(claude_bin).exists() and shutil.which(claude_bin) is None:
        print(f"claude executable not found: {claude_bin}", file=sys.stderr)
        return 2

    timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    log_path = pathlib.Path(args.log).expanduser().resolve() if args.log else prompt_file.with_name(f"claude-{timestamp}.stream.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    prompt = prompt_file.read_text(encoding="utf-8")
    command = [
        claude_bin,
        "--print",
        "--output-format",
        "stream-json",
        "--include-partial-messages",
        "--verbose",
        "--model",
        args.model,
        "--permission-mode",
        args.permission_mode,
        "--name",
        args.name,
        prompt,
    ]

    if args.dry_run:
        print(" ".join(command))
        print(f"cwd: {cwd}")
        print(f"log: {log_path}")
        return 0

    print(f"[codex-claude-collab] cwd: {cwd}")
    print(f"[codex-claude-collab] model: {args.model}")
    print(f"[codex-claude-collab] transcript: {log_path}")

    with log_path.open("w", encoding="utf-8") as log:
        proc = subprocess.Popen(
            command,
            cwd=str(cwd),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        assert proc.stdout is not None
        for line in proc.stdout:
            print(line, end="")
            log.write(line)
            log.flush()
        return proc.wait()


if __name__ == "__main__":
    raise SystemExit(main())
