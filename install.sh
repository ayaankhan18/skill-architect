#!/usr/bin/env bash
# install.sh - install all 7 Tier A skills (or 1 specific standalone skill via --only <name>) where your AI agent looks for skills.
#
#   bash install.sh                          # default: ~/.agents/skills  (Codex, Cursor, Gemini CLI)
#   bash install.sh claude                   # Claude Code        -> ~/.claude/skills
#   bash install.sh antigravity              # Antigravity        -> ~/.gemini/config/skills
#   bash install.sh --all                    # every global folder above
#   bash install.sh claude --only skill-audit # install just 1 standalone skill
#   bash install.sh --project                # this folder only   -> ./.agents/skills
#   add --link to symlink instead of copy (a git pull then updates every agent)
set -euo pipefail

SKILLS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/skills" && pwd)"
ALL_SKILLS=(skill-planner skill-creator skill-edit skill-docs skill-evals skill-audit skill-packager)
MODE=copy
TARGETS=()
ONLY_SKILL=""

usage() { sed -n '2,10p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }

while [ $# -gt 0 ]; do
  case "$1" in
    --link) MODE=link ;;
    --all) TARGETS=(agents claude antigravity gemini cursor) ;;
    --project) TARGETS+=(project) ;;
    --only) shift; ONLY_SKILL="${1:-}"; [ -z "$ONLY_SKILL" ] && { echo "Missing skill name after --only"; exit 1; } ;;
    agents|claude|antigravity|gemini|cursor) TARGETS+=("$1") ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1"; echo; usage; exit 1 ;;
  esac
  shift
done
[ ${#TARGETS[@]} -eq 0 ] && TARGETS=(agents)

if [ -n "$ONLY_SKILL" ]; then
  [ -f "$SKILLS_ROOT/$ONLY_SKILL/SKILL.md" ] || { echo "Unknown skill: $ONLY_SKILL (available: ${ALL_SKILLS[*]})"; exit 1; }
  INSTALL_LIST=("$ONLY_SKILL")
else
  INSTALL_LIST=("${ALL_SKILLS[@]}")
fi

dest_for() {
  case "$1" in
    agents)      echo "$HOME/.agents/skills" ;;
    claude)      echo "$HOME/.claude/skills" ;;
    antigravity) echo "$HOME/.gemini/config/skills" ;;
    gemini)      echo "$HOME/.gemini/skills" ;;
    cursor)      echo "$HOME/.cursor/skills" ;;
    project)     echo "$PWD/.agents/skills" ;;
  esac
}

for t in "${TARGETS[@]}"; do
  base="$(dest_for "$t")"
  mkdir -p "$base"
  for s in "${INSTALL_LIST[@]}"; do
    src="$SKILLS_ROOT/$s"
    dest="$base/$s"
    if [ -e "$dest" ] || [ -L "$dest" ]; then
      if [ -L "$dest" ] || grep -q "^name: $s" "$dest/SKILL.md" 2>/dev/null; then
        rm -rf "$dest"
      else
        echo "!! $dest exists and is not $s. Not touching it."; continue
      fi
    fi
    if [ "$MODE" = link ]; then ln -s "$src" "$dest"; else cp -R "$src" "$dest"; fi
    echo "installed ($MODE) -> $dest"
  done
done

cat <<MSG

Done. Open your agent and try:
  "/plan-skill Plan a new cross-agent skill for ..."
  "/new-skill Build a new skill from scratch ..."
  "/audit-skill Run a harsh audit and crash test on this repo."
  "/package-skill Build verified .skill and dot-file-safe .zip archives."
MSG
