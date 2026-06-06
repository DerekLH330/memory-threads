# Examples — memory-threads in Action

These are fictional examples showing a three-layer memory system at work.
The user is invented. The dynamics are real.

---

## Meet the User

**Alex**, 34. Mid-career designer. Married 3 years. Fighting a creeping sense that they've
been drifting — not unhappy, but not fully awake. They started talking to an AI agent
regularly as a thinking partner.

## The Journey (so far)

### Week 1: Daily logs accumulate

Alex writes in their daily logs — raw, unfiltered:

> "老板今天又在会上否了我的方案。他说'不够创新'。这个词我已经听了一年了。"
> "回家路上在想，如果 30 岁那年接了那个 startup 的 offer 会怎样。"
> "L 今天说想换个城市生活。我没接话。"

Seven days of logs. 3,000 words of daily thoughts. The agent reads them all each session,
but can't see the patterns.

### Week 2: summarize.py scans the logs

The agent runs `python3 scripts/summarize.py` and gets:

```
Recurring Themes:
- career: 6 days (stagnation, frustration, creative hunger, salary dissatisfaction)
- relationships: 4 days (communication gaps, unspoken tension, life direction mismatch)
- self-identity: 3 days (who am I if I'm not a designer? where did the drive go?)
- wellbeing: 3 days (sleep quality, afternoon exhaustion, late-night scrolling)

Suggestions:
- 🆕 Create topic file for career
- 🆕 Create topic file for relationships
- 🆕 Create topic file for self-identity
```

### Week 3: The agent creates topic files

Alex creates three L2 topic files. The agent starts tracking them across conversations.

**A few sessions later, in `career.md`:**

```markdown
# Career Crossroads

**Status:** 🟢 active
**Started:** 2026-06

### Core Issue

Alex feels like their design skills are being wasted on incremental work.
The original fire — the reason they chose this career — is still there, but buried.

### Key Threads

- **Creative starvation** — not doing the work they trained to do
- **The path not taken** — a startup offer they turned down at 30
- **Money vs. meaning** — salary is fine, but it feels like hush money
- **Future vision** — can they do this for another 10 years?

### Conversation Nodes

##### 2026-06-12 — First acknowledgment
- Alex named the feeling: "I'm not failing. I'm fading."
- Recognized that the startup regret isn't about that specific company — it's about
  the version of themselves that would have taken the risk

##### 2026-06-17 — A shift
- Alex presented a side-project idea to two friends. Both said "why aren't you doing this?"
- Agent noted: this is the first time Alex has talked about creating something, not just
  escaping something

### Open Questions

- Is the side project a real path or a pressure valve?
- What's the smallest step that doesn't feel like a compromise?

### Agent's Ongoing Assessment

The core tension isn't "bad job vs. good job." It's "safe self vs. brave self."
Alex doesn't need a career change — they need evidence that their brave self still exists.
The side project is that evidence, whether it becomes a business or not.
```

---

### Week 6: Patterns crystallize into L3 memory

After weeks of cross-referencing topics, the agent notices something that spans
all three L2 files — career, relationships, and self-identity all converge on the same
underlying tension.

The agent updates MEMORY.md:

```markdown
## Key Insight — The Risk Paradox (2026-07)

Alex's career stagnation, their unspoken tension with L about life direction, and their
questioning of self-identity all stem from the same source:

**They stopped making risky choices.**

The "safe self" that emerged around age 31 — avoiding the startup offer, staying
in the stable job, deflecting hard conversations — felt like maturity at the time.
But 3 years of accumulated small safeties turned into a life that doesn't feel
like their own anymore.

The breakthrough: Alex doesn't need to blow up their life. They need to re-learn
the muscle of taking small risks — speaking up in a meeting, telling L what they
actually want, showing the side project to one more person each week.

This isn't about career or marriage. It's about reclaiming agency.
```

---

## Why the Three Layers Matter

| Without memory-threads | With memory-threads |
|------------------------|---------------------|
| Agent: "Tell me about your week." | Agent: "You mentioned creative starvation two weeks ago. Has the side project shifted how that feels?" |
| Agent: "What's on your mind?" | Agent: "Last month you said you felt like you were 'fading.' Your last three daily logs don't use that word — something changed?" |
| Same conversation every session | Each session picks up the thread and pulls it forward |

---

## The Point

memory-threads doesn't make the agent smarter. It makes the agent **longitudinal** —
it can see change over time, not just the current moment.

Alex is fictional. The dynamic — safe self vs. brave self, accumulated small safeties,
reclaiming agency — is universal.
