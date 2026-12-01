#!/usr/bin/env bash
set -euo pipefail

# Claude Code sends the proposed tool input as JSON on stdin. Reject prohibited
# Playwright patterns before an Edit/Write is applied.
payload="$(cat)"
content="$(printf '%s' "$payload" | jq -r '[.tool_input.content // "", .tool_input.new_string // ""] | join("\n")')"

if printf '%s' "$content" | rg -n 'waitForTimeout\s*\(' >/dev/null; then
  echo "Blocked: use locator/web-first assertions instead of page.waitForTimeout()." >&2
  exit 2
fi

if printf '%s' "$content" | rg -n 'force\s*:\s*true' >/dev/null; then
  echo "Blocked: do not use { force: true } in Playwright tests." >&2
  exit 2
fi

if printf '%s' "$content" | rg -n '\btest\.only\s*\(' >/dev/null; then
  echo "Blocked: do not add test.only; use a focused CLI run instead." >&2
  exit 2
fi
