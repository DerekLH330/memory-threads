#!/usr/bin/env bash
# memory-threads init — bootstrap the three-layer memory structure
# Usage:
#   bash scripts/init.sh [workspace_path]
#   bash scripts/init.sh --install [workspace_path]   # also inject into AGENTS.md
set -e

INSTALL=false
for arg in "$@"; do
  case "$arg" in
    --install) INSTALL=true ;;
    *) WS="${arg:-.}" ;;
  esac
done
WS="${WS:-.}"

MEMORY_DIR="$WS/memory"
CONVOS_DIR="$MEMORY_DIR/conversations"

echo ""
echo "  memory-threads v1.0 — init"
echo "  ─────────────────────────"
echo ""

# 1. Create directories
mkdir -p "$CONVOS_DIR"
echo "  ✅ memory/"
echo "  ✅ memory/conversations/"

# 2. INDEX.md
INDEX="$CONVOS_DIR/INDEX.md"
if [ ! -f "$INDEX" ]; then
  cat > "$INDEX" << 'INDEXEOF'
# Conversation Thread Index

Track long-running topics alongside daily logs.
Status: 🟢 active / 🟡 paused / ⚪ closed.

## Active

| Topic | Status | Started | Last | Summary |
|-------|--------|---------|------|---------|
| _(no topics yet)_ | — | — | — | — |

## Paused

_(none)_

## Closed

_(none)_

## Usage

- Daily logs record facts; topic files track meaning
- Read INDEX on every startup, load active topic files
- Close topics when resolved or dormant — never delete
INDEXEOF
  echo "  ✅ memory/conversations/INDEX.md (new)"
else
  echo "  ⏭️  memory/conversations/INDEX.md (exists)"
fi

# 3. Today's daily log
TODAY=$(date +%Y-%m-%d)
DAILY="$MEMORY_DIR/$TODAY.md"
if [ ! -f "$DAILY" ]; then
  cat > "$DAILY" << LOGEOF
# $TODAY

## 发生了什么

_(写在这里)_

## 想法 / 情绪

## 对话中浮现的模式

## 明天 / 待办
LOGEOF
  echo "  ✅ memory/$TODAY.md (new)"
else
  echo "  ⏭️  memory/$TODAY.md (exists)"
fi

# 4. MEMORY.md (long-term)
MEMORY="$WS/MEMORY.md"
if [ ! -f "$MEMORY" ]; then
  cat > "$MEMORY" << 'MEMEOF'
# MEMORY.md — Long-Term Memory

Distilled wisdom, key decisions, permanent lessons.
Updated sparingly — only when patterns crystallize.

## 索引

> `memory/` 下的文件索引。新建文件时在此添加条目。

- YYYY-MM-DD.md: Daily logs
- conversations/INDEX.md: Topic index
- learnings/: Self-improvement logs

## 用户画像

_(to be filled)_

## 关键决策

_(to be filled)_

## 经验教训

_(to be filled)_
MEMEOF
  echo "  ✅ MEMORY.md (new)"
else
  echo "  ⏭️  MEMORY.md (exists)"
fi

# 5. AGENTS.md auto-injection (--install flag)
if [ "$INSTALL" = true ]; then
  AGENTS="$WS/AGENTS.md"
  INTEGRATION_LINE="5. 读 \`memory/conversations/INDEX.md\`，若有关联话题则读对应主题文件，保持对话纵深感。"

  if [ -f "$AGENTS" ]; then
    if grep -q "memory/conversations/INDEX.md" "$AGENTS" 2>/dev/null; then
      echo "  ⏭️  AGENTS.md already has memory-threads integration"
    else
      # Append after the startup sequence section or at end
      echo "" >> "$AGENTS"
      echo "$INTEGRATION_LINE" >> "$AGENTS"
      echo "  ✅ AGENTS.md — startup step injected"
    fi
  else
    echo "  ⚠️  AGENTS.md not found — add manually:"
    echo "     $INTEGRATION_LINE"
  fi
fi

echo ""
echo "  ─────────────────────────"
echo ""
echo "  🗺️  Two paths from here:"
echo ""
echo "  Path A (Preset): Pick 3-5 tags from the 8 universal themes,"
echo "     create topic files, and start chatting."
echo ""
echo "  Path B (Organic): Chat for 5-7 days. Then run:"
echo "     python3 scripts/summarize.py"
echo "     Let the system discover what matters."
echo ""

if [ "$INSTALL" != true ]; then
  echo "  💡 Re-run with --install to auto-inject into AGENTS.md:"
  echo "     bash scripts/init.sh --install"
  echo ""
fi

echo "  Done. Your agent now has a memory."
echo ""
