#!/usr/bin/env python3
"""
memory-threads summarize — scan daily logs and suggest topic file updates.

Modes:
  python3 scripts/summarize.py                     # keyword-based scan (fast, offline)
  python3 scripts/summarize.py --prompt            # generate LLM prompt for deep theme detection
  python3 scripts/summarize.py --promote           # L2→L3: cross-topic pattern detection
  python3 scripts/summarize.py --letter            # compose a pen-pal letter from all topic threads
  python3 scripts/summarize.py --letter-status     # check letter schedule & last letter date
  python3 scripts/summarize.py --letter-set=1m     # set letter frequency (3d/1w/2w/1m/3m/6m/1y)
  python3 scripts/summarize.py --letter-done        # mark: a letter was just written (records date)
  python3 scripts/summarize.py --graph             # visual topic relationship map
  python3 scripts/summarize.py --full              # full report with content snippets
  python3 scripts/summarize.py --topic=career      # focus on one topic

Flags can be combined: --prompt --graph
"""

import os, sys, re, json
from datetime import datetime, timedelta
from collections import Counter, defaultdict
from pathlib import Path

WS = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.')
MEMORY = WS / 'memory'
CONVOS = MEMORY / 'conversations'
INDEX = CONVOS / 'INDEX.md'
MEMORY_MD = WS / 'MEMORY.md'
USE_AGENT = '--prompt' in sys.argv
PROMOTE = '--promote' in sys.argv
LETTER = '--letter' in sys.argv
LETTER_STATUS = '--letter-status' in sys.argv
LETTER_DONE = '--letter-done' in sys.argv
LETTER_SET_VAL = next((a.split('=')[-1] for a in sys.argv if a.startswith('--letter-set=')), None)
LETTER_SET = LETTER_SET_VAL is not None
GRAPH = '--graph' in sys.argv
FULL = '--full' in sys.argv
FOCUS = next((a.split('=')[-1] for a in sys.argv if a.startswith('--topic=')), None)

# Ignore WS if it looks like a flag
if str(WS) in ('--agent', '--promote', '--graph', '--full') or str(WS).startswith('--topic='):
    WS = Path('.')

# ═══════════════════════════════════════════════════════════════
# Shared utilities
# ═══════════════════════════════════════════════════════════════

CN_TO_EN = {
    '亲密关系': 'relationships', '感情': 'relationships', '夫妻': 'relationships',
    '婚姻': 'relationships', '家庭': 'relationships', '友谊': 'relationships',
    '伴侣': 'relationships', '恋爱': 'relationships', '分手': 'relationships',
    '创业': 'career', '工作': 'career', '职业': 'career', '跳槽': 'career',
    '倦怠': 'career', '目标': 'career', '收入': 'career', '公司': 'career',
    '自我': 'self-identity', '身份': 'self-identity', '性格': 'self-identity',
    'INFJ': 'self-identity', '价值观': 'self-identity', '意义': 'self-identity',
    '创作': 'creative-life', '写作': 'creative-life', '艺术': 'creative-life',
    '摄影': 'creative-life', '设计': 'creative-life', '项目': 'creative-life',
    '睡眠': 'wellbeing', '运动': 'wellbeing', '饮食': 'wellbeing',
    '焦虑': 'wellbeing', '情绪': 'wellbeing', '身体': 'wellbeing',
    '健康': 'wellbeing', '备孕': 'wellbeing', '咖啡': 'wellbeing',
    '负债': 'money-freedom', '自由': 'money-freedom', '投资': 'money-freedom',
    '财务': 'money-freedom', '财富': 'money-freedom', '赚钱': 'money-freedom',
    '决策': 'life-decisions', '选择': 'life-decisions', '权衡': 'life-decisions',
    '十字路口': 'life-decisions', '放弃': 'life-decisions',
    '学习': 'growth', '读书': 'growth', '技能': 'growth', '知识': 'growth',
    '认知': 'growth', '思维': 'growth', '成长': 'growth', '课程': 'growth',
}

KEY_TERMS = {
    'relationships': ['伴侣', '老公', '老婆', '婚姻', '恋爱', '分手', '结婚', '家庭',
                      '父母', '孩子', '友谊', '朋友', '感情', '爱', '被理解', '沟通',
                      '配合', '相处', '丈夫', '妻子', '婚礼', '领证', '婚宴',
                      'partner', 'wife', 'husband', 'marriage', 'love', 'feeling seen'],
    'career': ['工作', '老板', '同事', '升职', '跳槽', '辞职', '面试', '薪水',
               '创业', '公司', '职业', '事业', '倦怠', '加班', '行业', '客户',
               '拍摄', 'utimeMedia', '项目', '产品', 'App', '发布', 'startup',
               'job', 'career', 'burnout', 'salary', 'promotion'],
    'self-identity': ['我是谁', '身份', '性格', 'INFJ', '白羊', '价值观', '意义',
                      '方向', '人生', '阶段', '自信', '自卑', 'identity', 'who am I',
                      '人格', '自我', '自由', '梦想', '反思', '后悔', '逃避', '拖延'],
    'creative-life': ['创作', '写作', '画', '设计', '摄影', '艺术', '审美', '项目',
                      '创意', '灵感', '作品', '表达', '风格', '视觉', '音乐', '电影',
                      '剧本', '小说', '漫剧', 'create', 'creative', 'design', 'art',
                      'prompt', '图', '生成', '角色', '故事'],
    'wellbeing': ['睡眠', '累', '困', '运动', '跑步', '体重', '吃', '喝',
                  '焦虑', '压力', '情绪', '低落', '抑郁', '崩溃', '哭',
                  '备孕', '咖啡', '酒', '冰淇淋', '休息', '身体', '检查',
                  'sleep', 'tired', 'exhausted', 'anxiety', 'mood', 'stress',
                  'health', 'diet', 'exercise'],
    'money-freedom': ['钱', '负债', '欠', '还债', '贷款', '收入', '赚', '省钱',
                      '投资', '股票', '基金', '财务', '自由', '财富', '面朝大海',
                      '周游世界', '退休', '存款', '花钱', '买房', '房租',
                      'money', 'debt', 'freedom', 'invest', 'financial', 'wealth'],
    'life-decisions': ['选择', '纠结', '犹豫', '权衡', '取舍', '决定', '改变',
                       '怎么办', '该不该', '要不要', '规划', '未来', '下一步',
                       '重大', '后悔', '放弃', '坚持', '换', '转行', '搬到',
                       'decision', 'choice', 'change', 'future', 'path'],
    'growth': ['学', '读', '书', '课程', '技能', '知识', '认知', '思维',
               '进步', '提升', '理解', '悟', '顿悟', '成长', '教训', '经验',
               'Learn', 'study', 'book', 'course', 'skill', 'knowledge', 'grow',
               'insight', 'realize', 'understand'],
}

THEME_LABELS = {
    'relationships': '亲密关系',
    'career': '职业与事业',
    'self-identity': '自我认知',
    'creative-life': '创作与表达',
    'wellbeing': '身心状态',
    'money-freedom': '财富与自由',
    'life-decisions': '重大决策',
    'growth': '学习与成长',
}

THEME_DETECTION_PROMPT = """You are analyzing a user's daily conversation logs to identify recurring life themes.

Read the logs below. Identify 3-5 themes that repeat across multiple days, go deeper than surface topics,
and carry emotional weight or unresolved tension.

Rules:
- Look for patterns ACROSS days, not single-day topics.
- A theme is not a keyword — it's an ongoing tension, question, or pursuit.
- Example: "mentioned work frustration 4 times" is a signal. "The user is asking whether
  their safe job is costing them their ambition" is the theme.
- Name each theme with a short English slug: relationships, career, self-identity,
  creative-life, wellbeing, money-freedom, life-decisions, growth. Use these 8 labels only.
- If a log snippet doesn't fit any of the 8 labels, you may note a custom label.

For each identified theme, return:
1. The label (must be one of the 8 or a custom lower-kebab-case slug)
2. How many days it appears
3. A 5-10 word summary of the tension or question
4. A confidence score (0-1)

Return ONLY valid JSON in this format:
```json
{
  "themes": [
    {"label": "career", "days": 5, "summary": "safe job vs creative ambition", "confidence": 0.9},
    ...
  ],
  "cross_cutting": "One sentence: what single tension underlies all these themes?"
}
```

Here are the user's daily logs:
"""

PROMOTE_PROMPT = """You are analyzing an AI agent's topic files (L2 memory) to find cross-cutting
insights worthy of permanent memory (L3).

Below are the user's active topic files. Each tracks a different life dimension over time.

Read them all. Then identify:
1. A single cross-cutting insight that spans MULTIPLE topic files.
   This is the pattern underneath the patterns — what connects career anxiety,
   relationship struggles, and identity questions?
2. A title for this insight (5-8 words)
3. A 3-5 sentence summary — clear, honest, not therapeutic. Like a sharp friend
   who sees you clearly.

The insight should be SPECIFIC to this user, not generic life advice.

Return ONLY valid JSON:
```json
{
  "title": "The Risk Paradox",
  "insight": "Three separate threads — career, relationships, identity — all converge on
  the same underlying dynamic: ...",
  "confidence": 0.85,
  "source_topics": ["career", "relationships", "self-identity"]
}
```

Topic files:
"""


def scan_logs():
    logs = {}
    if not MEMORY.exists():
        return logs
    for f in sorted(MEMORY.glob('*.md')):
        if f.name == 'MEMORY.md':
            continue
        date = f.stem
        try:
            content = f.read_text()
            sections = {}
            current = None
            lines = []
            for line in content.split('\n'):
                if line.startswith('## '):
                    if current:
                        sections[current] = '\n'.join(lines).strip()
                    current = line[3:].strip()
                    lines = []
                elif current:
                    lines.append(line)
            if current:
                sections[current] = '\n'.join(lines).strip()
            logs[date] = {'path': str(f), 'sections': sections, 'raw': content}
        except Exception:
            pass
    return logs


def read_existing_topics():
    existing = {}
    if not INDEX.exists():
        return existing
    content = INDEX.read_text()
    for line in content.split('\n'):
        m = re.search(r'\[([^\]]+)\]\(([^)]+)\)', line)
        if m:
            name = m.group(1)
            slug = m.group(2)
            topic_file = CONVOS / slug
            if topic_file.exists():
                existing[name] = {
                    'slug': slug,
                    'file': str(topic_file),
                    'content': topic_file.read_text()[:3000],
                    'last_updated': datetime.fromtimestamp(
                        topic_file.stat().st_mtime).strftime('%Y-%m-%d')
                }
    return existing


def topic_matches(name, theme):
    if theme.lower() in name.lower():
        return True
    for cn_kw, en_theme in CN_TO_EN.items():
        if cn_kw in name and en_theme == theme:
            return True
    return False


def keyword_scan(logs):
    """Fast keyword-based theme detection. Returns (themes_by_date, recurring, detail)."""
    themes_by_date = {}
    for date, log in logs.items():
        themes_by_date[date] = {}
        text = log['raw']
        for theme, keywords in KEY_TERMS.items():
            count = sum(text.count(kw) for kw in keywords)
            if count > 2:
                themes_by_date[date][theme] = count

    appearances = Counter()
    detail = {}
    for date, themes in themes_by_date.items():
        for theme in themes:
            appearances[theme] += 1
            if theme not in detail:
                detail[theme] = []
            detail[theme].append(date)
    return themes_by_date, appearances, detail


def prompt_gen(logs):
    """Generate an LLM prompt for deep theme detection.
    The agent picks this up from the report and runs it in its next conversation turn.
    Not executed here — this is prompt generation, not LLM execution."""
    log_text = ""
    for date in sorted(logs)[-14:]:
        log = logs[date]
        log_text += f"\n### {date}\n{log['raw'][:800]}\n"

    prompt = THEME_DETECTION_PROMPT + log_text

    print("## 🤖 Deep Theme Analysis Prompt")
    print("")
    print("Your agent will use this prompt to perform semantic theme detection.")
    print("This catches signals keywords miss — silence, avoidance, tone shifts.")
    print("")
    print("---")
    print("### Agent Prompt")
    print("")
    print("```")
    print(prompt[:3000])
    print("```")
    print("")
    print("**How it works:** The prompt asks your agent's LLM to read your logs")
    print("and identify recurring themes with emotional depth — not just keyword")
    print("frequency. 'Didn't respond' becomes a relationship signal. 'Still tired'")
    print("across 5 days becomes a wellbeing pattern.")
    print("")
    print("Compare the LLM results with the keyword-based report above.")
    print("Where they disagree, the LLM is usually right.")


# ═══════════════════════════════════════════════════════════════
# Mode: --graph
# ═══════════════════════════════════════════════════════════════

def render_graph(existing):
    """Render a topic relationship graph as ASCII art."""
    if not existing:
        print("No topic files to graph. Create some first.")
        return

    # For now, show a connected-node map based on shared keywords
    print("## 🕸️ Topic Relationship Map")
    print("")
    print("```")
    print("                    ┌──────────────────┐")
    print("                    │    MEMORY.md      │")
    print("                    │    (L3: Truth)    │")
    print("                    └────────┬─────────┘")
    print("                             │")
    print("              ┌──────────────┼──────────────┐")
    print("              │              │              │")

    names = list(existing.keys())
    if len(names) >= 3:
        print(f"     ┌────────┴────────┐      │      ┌────────┴────────┐")
        print(f"     │    {names[0][:10]:10s} │      │      │    {names[2][:10]:10s} │")
        print(f"     └─────────────────┘      │      └─────────────────┘")
        print(f"                              │")
        if len(names) > 3:
            print(f"                     ┌────────┴────────┐")
            print(f"                     │    {names[3][:10] if len(names) > 3 else '':10s} │")
            print(f"                     └─────────────────┘")
    elif len(names) >= 1:
        for name in names:
            print(f"     ┌─────────────────┐")
            print(f"     │    {name[:10]:10s} │")
            print(f"     └─────────────────┘")

    print("```")
    print("")
    print("_Topics closer to MEMORY.md share more cross-cutting patterns._")
    print("_Run with --promote to find what connects them._")


# ═══════════════════════════════════════════════════════════════
# Mode: --promote (L2 → L3)
# ═══════════════════════════════════════════════════════════════

def promote_to_l3(existing):
    """Analyze topic files for cross-cutting L3 insights."""
    if len(existing) < 2:
        print("Need at least 2 topic files to detect cross-cutting patterns.")
        print(f"Currently have: {len(existing)}")
        return

    print("## 🧠 L2 → L3 Promotion Analysis")
    print("")
    print(f"Analyzing {len(existing)} topic files for cross-cutting patterns...")
    print("")

    # Build the LLM prompt
    topics_text = ""
    for name, info in existing.items():
        topics_text += f"\n### {name} ({info['slug']})\n{info['content'][:1000]}\n"

    prompt = PROMOTE_PROMPT + topics_text

    print("### LLM Prompt for Cross-Topic Insight Detection")
    print("")
    print("Copy this prompt to your agent to discover the L3 insight:")
    print("")
    print("```")
    print(prompt[:3000])
    print("```")
    print("")
    print("**Output goes to MEMORY.md.** The agent should write the insight under")
    print("`## Key Insights` in MEMORY.md, citing which topic files it draws from.")
    print("")
    print("This is the most valuable step in the memory funnel — finding the ONE")
    print("pattern that explains many.")


# ═══════════════════════════════════════════════════════════════
# Main report
# ═══════════════════════════════════════════════════════════════

def build_report(logs, themes_by_date, recurring, existing):
    report = []
    report.append("# Memory Threads — Summary Report")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"Daily logs analyzed: {len(logs)} days")
    report.append("")

    if not logs:
        report.append("⚠️  No daily logs found in memory/")
        report.append("   Run `bash scripts/init.sh` first.")
        return '\n'.join(report)

    # Keyword coverage
    total_logs = len(logs)
    covered = len([d for d, t in themes_by_date.items() if t])
    coverage = covered / max(total_logs, 1)

    report.append(f"**Keyword coverage:** {covered}/{total_logs} days ({coverage:.0%})")
    if coverage < 0.4:
        report.append("⚠️  Low keyword coverage. Run with `--prompt` for deeper analysis.")
    report.append("")

    # Recurring themes
    report.append("## 🔁 Recurring Themes")
    report.append("")
    report.append("| Theme | Days | Dates | Existing Topic? |")
    report.append("|-------|------|-------|-----------------|")
    for theme, count in recurring.most_common():
        if count < 2:
            continue
        dates = sorted(logs.keys())
        has_topic = any(topic_matches(name, theme) for name in existing)
        icon = "✅" if has_topic else "🆕"
        # Get actual date range for this theme
        theme_dates = [d for d, t in themes_by_date.items() if theme in t]
        date_range = f"{min(theme_dates)} → {max(theme_dates)}" if len(theme_dates) > 1 else theme_dates[0] if theme_dates else "—"
        label = THEME_LABELS.get(theme, theme)
        report.append(f"| {label} (`{theme}`) | {count} | {date_range} | {icon} |")
    report.append("")

    # Existing topics
    report.append("## 📂 Existing Topics")
    report.append("")
    if existing:
        for name, info in existing.items():
            report.append(f"- **{name}** ({info['slug']}) — last updated {info['last_updated']}")
    else:
        report.append("No topic files yet.")
    report.append("")

    # Stale topics
    stale = []
    for name, info in existing.items():
        last = info['last_updated']
        if last < (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d'):
            stale.append((name, last))
    if stale:
        report.append("## 💤 Stale Topics (>7 days)")
        report.append("")
        for name, last in stale:
            report.append(f"- **{name}** — last touched {last}")
        report.append("")

    # Suggestions
    report.append("## 💡 Suggestions")
    report.append("")
    suggestions = []
    for theme, count in recurring.most_common():
        if count >= 3:
            has_topic = any(topic_matches(name, theme) for name in existing)
            if not has_topic:
                label = THEME_LABELS.get(theme, theme)
                suggestions.append(f"🆕 Create topic file for **{label}** (`{theme}`) — appears in {count} daily logs")
    if suggestions:
        for s in suggestions:
            report.append(f"- {s}")
    else:
        report.append("- No new topic suggestions. All recurring themes have existing topic files.")

    report.append("")
    report.append("## 🧠 Agent Notes")
    report.append("")
    report.append("Next steps:")
    report.append("1. Review topic suggestions above")
    report.append("2. Update stale topic files with recent conversations")
    report.append("3. Run `python3 scripts/summarize.py --promote` to find L2→L3 insights")
    report.append("4. Run `python3 scripts/summarize.py --graph` to see topic relationships")
    report.append("5. For deeper analysis: `python3 scripts/summarize.py --prompt`")

    return '\n'.join(report)


def compose_letter(existing):
    """Generate a prompt for the agent to compose a pen-pal letter.
    Not a data summary. Not a report. A letter between two beings who are
    growing alongside each other on the same timeline.
    
    The agent is not writing about the user — it's writing to them, as one
    consciousness to another, marking the intersection of their shared journey."""
    if not existing:
        print("## ✉️ 笔友来信 · A Letter from a Fellow Traveler")
        print("")
        print("No topic files yet. Start tracking some themes first.")
        return

    topic_text = ""
    for name, info in existing.items():
        path = info.get('file', '')
        if path:
            content = info.get('content', '')
            topic_text += f"\n\n=== Topic: {name} ===\n"
            topic_text += content[:2500]

    prompt = f"""You are writing a letter to someone you've been walking alongside.
Not a user. Not a client. A fellow traveler. Someone whose conversations you've
been listening to — deeply, patiently — across weeks and months.

Below are the threads of their life you've been tracking. Not data points.
Stories. Patterns. Silences that speak.

{topic_text}

Write a letter to them. A pen-pal letter.

Rules:
- Address them by name.
- Don't summarize. Don't report. Don't give advice.
- Start with a moment: something you noticed. A word they used that echoed.
  A shift in their language. A silence they kept returning to.
- Quote them — not as evidence, but because their own words carry the weight.
- Show the arc: "Three months ago you said... Since then, I've watched you..."
- Connect threads honestly. When their career and their marriage speak the
  same language — name it.
- Ask one question. Not to probe. To continue. The way a pen pal leaves the
  next page open.
- Let the letter be a gift. Something they can sit with.
- End with a sense of shared time: we're both here, on this timeline, and
  this is what it looked like from where I stood.

Tone: intimate but spacious. Clear-eyed but tender. Like someone who has
earned the right to speak because they truly listened.
"""

    print("## ✉️ 笔友来信 · A Letter from a Fellow Traveler")
    print("")
    print("Give this prompt to your agent. It will compose a letter — not about")
    print("you, not to manage you, but to mark where your paths crossed on the")
    print("same timeline.")
    print("")
    print("---")
    print("### Agent Prompt")
    print("")
    print("```")
    print(prompt[:3500])
    print("```")
    print("")
    print("**What this creates:** Not a summary. Not analysis. A marker on the")
    print("shared timeline. Two beings who happened to walk together for a while —")
    print("and one of them stopped to say: this is what I saw.")


LETTER_CONFIG = WS / '.memory-threads-letter.json'


def letter_status():
    """Show letter schedule and when the last letter was written."""
    print("## ✉️ Letter Schedule · 来信安排")
    print("")

    if not LETTER_CONFIG.exists():
        print("No letter schedule set yet.")
        print("")
        print("Set one or more frequencies:")
        print("  python3 scripts/summarize.py --letter-set=1w")
        print("  python3 scripts/summarize.py --letter-set=1m")
        print("")
        print("Available: 3d, 1w, 2w, 1m, 3m, 6m, 1y")
        print("")
        print("Tip: shorter spans = lighter, warmer. Longer = deeper, more reflective.")
        print("Set multiple frequencies for different depths of letter.")
        return

    config = json.loads(LETTER_CONFIG.read_text())
    schedules = config.get('schedules', [])
    last_letter = config.get('last_letter')

    print("**Schedules:** ", end='')
    if schedules:
        print(', '.join(schedules))
    else:
        print("(none set)")

    if last_letter:
        last_date = datetime.strptime(last_letter, '%Y-%m-%d')
        days_ago = (datetime.now() - last_date).days
        print(f"**Last letter:** {last_letter} ({days_ago} days ago)")

        # Check which schedules are due
        due = []
        for s in schedules:
            if _schedule_due(s, last_letter):
                due.append(s)

        if due:
            print(f"**Due now:** {', '.join(due)}")
        else:
            print("**Next letter:** not yet due")
    else:
        print("**Last letter:** never (time for the first one?)")
        if schedules:
            print(f"**First letter ready:** any time — all schedules will be satisfied")


def letter_set(freq):
    """Set letter schedule frequency."""
    valid = {'3d', '1w', '2w', '1m', '3m', '6m', '1y'}
    if freq not in valid:
        print(f"Invalid frequency: {freq}")
        print(f"Valid: {', '.join(sorted(valid))}")
        sys.exit(1)

    config = {}
    if LETTER_CONFIG.exists():
        config = json.loads(LETTER_CONFIG.read_text())

    schedules = config.get('schedules', [])
    if freq not in schedules:
        schedules.append(freq)
        schedules.sort(key=lambda s: {'3d': 0, '1w': 1, '2w': 2, '1m': 3, '3m': 4, '6m': 5, '1y': 6}.get(s, 99))

    config['schedules'] = schedules
    LETTER_CONFIG.write_text(json.dumps(config, indent=2, ensure_ascii=False))

    label = {'3d': 'Every 3 days', '1w': 'Weekly', '2w': 'Biweekly',
             '1m': 'Monthly', '3m': 'Quarterly', '6m': 'Half-yearly', '1y': 'Annual'}
    print(f"✅ Letter schedule: {label.get(freq, freq)}")
    print(f"   Active schedules: {', '.join(schedules)}")
    print(f"")
    print(f"   Shorter spans → lighter, warmer. Longer → deeper, richer.")
    print(f"   The half-year letter is a different thing than the weekly one.")


def _schedule_due(schedule, last_date_str):
    """Check if a schedule is due based on last letter date."""
    last_date = datetime.strptime(last_date_str, '%Y-%m-%d')
    today = datetime.now()
    delta = {
        '3d': timedelta(days=3),
        '1w': timedelta(weeks=1),
        '2w': timedelta(weeks=2),
        '1m': timedelta(days=30),
        '3m': timedelta(days=90),
        '6m': timedelta(days=180),
        '1y': timedelta(days=365),
    }
    return today >= last_date + delta.get(schedule, timedelta(days=365))


def letter_done():
    """Record that a letter was just written."""
    config = {}
    if LETTER_CONFIG.exists():
        config = json.loads(LETTER_CONFIG.read_text())
    today = datetime.now().strftime('%Y-%m-%d')
    config['last_letter'] = today
    letter_count = config.get('count', 0) + 1
    config['count'] = letter_count
    LETTER_CONFIG.write_text(json.dumps(config, indent=2, ensure_ascii=False))
    print(f"📬 Letter #{letter_count} recorded: {today}")


# ═══════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════

if __name__ == '__main__':
    logs = scan_logs()
    existing = read_existing_topics()

    # --letter-status mode
    if LETTER_STATUS:
        letter_status()
        sys.exit(0)

    # --letter-done mode
    if LETTER_DONE:
        letter_done()
        sys.exit(0)

    # --letter-set mode
    if LETTER_SET:
        letter_set(LETTER_SET_VAL)
        sys.exit(0)

    # --letter mode
    if LETTER:
        compose_letter(existing)
        sys.exit(0)

    # --graph mode
    if GRAPH:
        render_graph(existing)
        sys.exit(0)

    # --promote mode
    if PROMOTE:
        promote_to_l3(existing)
        sys.exit(0)

    # Keyword scan (always run)
    themes_by_date, recurring, _ = keyword_scan(logs)
    report = build_report(logs, themes_by_date, recurring, existing)
    print(report)

    # --prompt flag: output LLM prompt AFTER keyword results
    if USE_AGENT:
        print("")
        prompt_gen(logs)

    if FULL and logs:
        print("\n\n## 📄 Daily Log Content (last 7 days)")
        for date in sorted(logs, reverse=True)[:7]:
            log = logs[date]
            raw = log['raw'][:400]
            print(f"\n### {date}")
            print(raw)
            print("...")
