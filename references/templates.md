# Templates

## INDEX.md template

```markdown
# Conversation Thread Index

Track long-running topics alongside daily logs. Status: 🟢 active / 🟡 paused / ⚪ closed.

## Active

| Topic | Status | Started | Last | Summary |
|-------|--------|---------|------|---------|
| [Topic Name](topic-slug.md) | 🟢 | YYYY-MM-DD | — | One-line summary |

## Paused

_(none)_

## Closed

_(none)_

## Usage

- Daily logs record facts; topic files track meaning
- Read INDEX on every startup, load active topic files
- Close topics when resolved or dormant — never delete
```

---

## Topic file template

```markdown
# Topic Name

**Status:** 🟢 active
**Started:** YYYY-MM-DD
**Background:** [1-2 sentences of context]

---

## Core Issue

[The underlying tension, question, or pattern this topic tracks]

## Key Threads

[2-5 sub-themes or dimensions within this topic]

---

## Conversation Nodes

### YYYY-MM-DD — [Brief label]

- Key insight or development
- User's stated position or feeling
- Shift from previous state (if any)

---

## Open Questions

- Unresolved questions

## Agent's Ongoing Assessment

[Evolving analysis, updated as understanding deepens]
```

---

## AGENTS.md integration snippet

Add as step 5 in the startup sequence:

```markdown
5. **主会话中**: 读 `memory/conversations/INDEX.md`，若有关联话题则读对应主题文件，保持对话纵深感。
```

---

## Universal Topic Tags (8 categories)

These cover the most common dimensions of long-form human-agent conversation.
Start here; customize as needed.

| # | Tag | Slug | Covers |
|---|-----|------|--------|
| 1 | **亲密关系** / Relationships | `relationships` | Partner, marriage, dating, family, friendships, feeling seen |
| 2 | **职业与事业** / Career | `career` | Job change, startup, burnout, purpose, ambition vs. reality |
| 3 | **自我认知** / Self-Identity | `self-identity` | Who am I, personality, confidence, life stage, values |
| 4 | **创作与表达** / Creative Life | `creative-life` | Writing, art, music, projects, creative blocks, aesthetic pursuit |
| 5 | **身心状态** / Wellbeing | `wellbeing` | Sleep, exercise, diet, anxiety, mood, energy, habits |
| 6 | **财富与自由** / Money & Freedom | `money-freedom` | Debt, savings, investing, financial independence, lifestyle design |
| 7 | **重大决策** / Life Decisions | `life-decisions` | Crossroads, tradeoffs, big choices, timing, regret |
| 8 | **学习与成长** / Growth & Learning | `growth` | Skills, knowledge, books, courses, mindset shifts, cognitive upgrade |

### How to use

- Create one topic file per active dimension
- Not every user needs all 8 — most have 3-5 active at any time
- Topics can overlap: a career decision might touch self-identity and money
- Cross-reference between topics when patterns span categories

---

## Topic naming convention

- Lowercase, hyphen-separated: `creative-life.md`, `money-freedom.md`
- Use the slug from the universal tags table above
- Slug from the topic's core concept, not the event that triggered it
