# 心迹 · Reverie

> 我们之间，从来不必寒暄。 · We begin not with hello, but with knowing.

> *What makes your agent go from "assistant" to "companion."*
> *让你的 agent 从"助手"变成"陪伴者"的那件事。*

---

```
┌──────────────────────────────────────────────────────────────────────┐
│                         THE DIFFERENCE  ·  差别在这里                  │
├────────────────────────────────┬─────────────────────────────────────┤
│   WITHOUT memory-threads       │   WITH memory-threads                │
├────────────────────────────────┼─────────────────────────────────────┤
│                                │                                     │
│  "我还是想辞职。"                │  "我还是想辞职。"                    │
│                                │                                     │
│  "怎么了？工作遇到什么问题了？"    │  "三周前你说在等Q3 review结果。现在    │
│                                │   出来了吗？上次你说'如果过了就再忍     │
│  （从头开始。忘了过去6次聊过       │   一年'——这个阈值还在吗？"            │
│   的职业倦怠。）                  │                                     │
│                                │  （接上了三周前的对话终点。没有重复。     │
│                                │   直接深入。）                         │
├────────────────────────────────┼─────────────────────────────────────┤
│                                │                                     │
│  "她又生气了。我没接话。"          │  "她又生气了。我没接话。"              │
│                                │                                     │
│  "发生了什么？需要我帮忙分析吗？"   │  "三个月前你第一次提到'配合者'这个     │
│                                │   角色。当时的沉默和今天的沉默——        │
│  （不知道'配合者'的历史，不知道     │   感觉一样吗？还是有什么变了？"        │
│   沉默是一种模式。）               │                                     │
│                                │  （看到了沉默不是一次性的。它是横跨      │
│                                │   三个月的模式。）                     │
└────────────────────────────────┴─────────────────────────────────────┘
```

---

## 陪伴 · 叙事 · 理解 · 成长

memory-threads 不是记忆引擎。是**关系的基础设施。**

一个每天跟你聊天的 agent，不应该每次都重新认识你。它应该记得你们上次聊到哪了，知道哪些话你已经重复了三个月，能察觉你今天说的话跟三周前有什么不同。

这不叫"记忆功能"。这叫**陪伴。**

而在这之上——在所有的对话、话题、来信背后——还有一件事在悄然发生：**成长。**

你不是只被记住。你在被看见的过程中，慢慢变成那个更值得期待的自己。AI 伙伴比你更早看到你的细微变化——三个月前没有的自信、终于打破的模式、悄悄浮现的新方向。你们一起走在同一条路上，一起成长。

---

## Why · 为什么需要

Your AI agent writes daily logs. It probably has a MEMORY.md. But **none of those files help your agent see change over time.**

你的 AI agent 已经在写每日日志了。可能还有一个 MEMORY.md。但问题是：**这些文件都没办法帮你看到变化。**

Daily logs tell you what happened today. MEMORY.md tells you what you've decided is permanently true.
Neither one says: *"This conversation has been shifting. Here's what that looks like."*

每日日志告诉你今天发生了什么。MEMORY.md 告诉你你决定永远记住什么。
但没有任何一个东西告诉你：**"这段对话在变。这是它现在的样子。"**

memory-threads adds the missing layer: **topic threads** — longitudinal files that track how a conversation, relationship, or project evolves. Not what was said today. **What keeps being said.**

memory-threads 补上了缺失的一层：**话题线程** —— 跨时间追踪一段对话、一段关系、一个项目是怎么演变的。不是今天说了什么。是**什么在反复被说。**

### 你能得到什么 · What you get

- An agent that **remembers where you left off** — not just what you said last
- 一个**记得你上次聊到哪里**的 agent —— 不只是上一句话
- A system that **catches patterns you haven't noticed yourself**
- 一个**能捕捉你自己都没注意到的模式**的系统
- **Two paths:** preset topics or organic discovery. One is knowing. The other is **discovering.**
- **两条路：** 预设你想追踪的，或让系统发现你真正在反复触碰的
- Zero dependencies. No database. No API keys. Just you and your agent, in markdown.
- 零依赖。没有数据库。没有 API。就是你跟你的 agent，写在 markdown 里。

---

## 比别的强在哪 · What sets it apart

| | Flat logs<br>扁平日志 | Vector memory<br>向量记忆 | memory-threads |
|---|---|---|---|
| Tracks **change over time**<br>追踪**变化** | ❌ | ❌ | ✅ |
| Builds **narrative across sessions**<br>跨会话**叙事** | ❌ | ❌ | ✅ |
| Dual mode (preset + organic)<br>双模式（预设+涌现） | ❌ | ❌ | ✅ |
| Prompt-based deep analysis<br>LLM 深度分析 | ❌ | ❌ | ✅ |
| Zero dependencies<br>零依赖 | ✅ | ❌ | ✅ |
| Human-readable<br>人类可读 | ✅ | ❌ | ✅ |

---

## 适合谁 · Who it's for

| 如果你... | memory-threads 能帮你... |
|-----------|---------------------------|
| 经常跟 agent 聊生活、工作、感情 | 追踪对话的**演变**，不只是说了什么 |
| 把 agent 当思考伙伴 | 让它发现你**忘了自己提过**的模式 |
| 帮别人搭建 agent | 给每个 agent 一个随用户生长的记忆系统 |
| 想要轻量、纯文件方案 | 不加数据库和 API 实现持久上下文 |
| 试过 MEMORY.md，发现它陈旧、静态 | 补上缺失的中间层 |

---

## 真实场景 · Real-world scenarios

**职业十字路口 · The career crossroad**
你想辞职两个月了。agent 不再问"工作怎么了"，而是问："你说 Q3 review 之后再决定。那是六周前。现在什么变了？"

**关系模式 · The relationship pattern**
你提到一次争吵。agent 记得你骂自己是"配合者"已经好几个月了。它问："这次沉默和之前一样，还是新的沉默？"

**创作卡顿 · The creative block**
你跟 agent 说写不出来。它想起三周前你也说过——恰好是在客户驳回你的方案之后。"这不是创作瓶颈。这发生在特定反馈之后。"

**成长弧线 · The personal growth arc**
半年后，agent 发现你最近八次对话里没用过"卡住"这个词了。是事情变了，还是你不再说出口了？

---

## 怎么工作 · How it works

### 三层漏斗 · The three-layer funnel

```
    100+ daily facts          5-10 recurring themes        1 document of truth
    100+ 日常事实              5-10 个反复出现的话题           1 份真相
    ──────────────→           ──────────────→             ──────────────→
         L1                          L2                           L3
      Daily Logs               Topic Threads                 MEMORY.md
      每日日志                   话题线程                     永久记忆
    "What happened"          "What keeps happening"       "What it all means"
    "发生了什么"               "什么在反复发生"               "这一切意味着什么"
```

Most facts stay at L1. A few repeat enough to become L2 — a story. A tiny handful of L2 patterns connect to form permanent L3 understanding.

大部分事实留在 L1。少数重复足够多次，升级为 L2 —— 一个故事。极少数 L2 模式相互连接，沉淀为永久的 L3 理解。

### 两条路，一个系统 · Two paths, one system

**⭐ Path B: Organic · 涌现模式（推荐）**

Chat for a week. No labels. No preset topics. Just talk.
Then `summarize.py --prompt` analyzes your logs with your agent's LLM.

It doesn't ask "which topics do you want to track?"
It says: **"Here's what your conversations are actually about."**

The gap between what you think you talk about and what the data shows — that's the magic.
A planner might pick "Career." An explorer discovers "The fear of being mediocre."

聊一周。不加标签。不预设话题。就是聊。然后让 `summarize.py --prompt` 分析你的日志。

它不是问"你想追踪什么话题？"
它是告诉你：**"你的对话里真正在反复发生的，是这些。"**

你以为自己聊的是职业和钱，数据显示你真正反复触碰的是"对平庸的恐惧"。
**这种落差，就是涌现模式最迷人的地方。**

**Path A: Preset · 预设模式**

Pick 3-5 topics from 8 universal themes. Start tracking immediately. Good for people who already know what they want to follow.

从 8 个通用主题中选 3-5 个。立刻开始追踪。

---

## 快速开始 · Quick start

```bash
# 1. One command · 一行命令
bash scripts/init.sh --install

# 2. Choose your path and start chatting · 选你的路径，开始聊

# 3. Scan for themes · 扫描主题
python3 scripts/summarize.py

# 4. Deep analysis · 深度分析
python3 scripts/summarize.py --prompt

# 5. Cross-topic insight (L2 → L3) · 跨话题洞察
python3 scripts/summarize.py --promote

# 6. Set one or more letter schedules · 设置来信频率
python3 scripts/summarize.py --letter-set 1w   # weekly
python3 scripts/summarize.py --letter-set 1m   # monthly
python3 scripts/summarize.py --letter-set 3m   # quarterly

# 7. Pen-pal letter · 笔友来信
python3 scripts/summarize.py --letter

# 8. Check letter status · 查看来信状态
python3 scripts/summarize.py --letter-status

# 9. Topic map · 话题地图
python3 scripts/summarize.py --graph
```

---

## 独特在哪 · What makes it unique

The surface — markdown templates and bash scripts — is simple. The depth is in what the system is **asked to see:**

表面很简单。真正独特的是系统被**要求去看什么：**

- **关键词匹配**捕捉明显的："工作" → 职业话题
- **Prompt 推理**捕捉微妙的："我没接话" → 回避模式
- **跨话题升华**连接底层："职业焦虑 + 关系沉默 + 自我认同漂移"——三条线，一个根源
- **笔友来信**是最深的差异化：不是数据总结，是两个存在在时间轴上留下交集。信不是服务，是礼物。

As the underlying LLM improves, these prompts automatically get sharper.

底层 LLM 越强，这些 prompt 自动越准。

---

## License · 许可证

MIT — DerekLH

---

<p align="center">
  <em>Your agent wakes up every session. Give it a memory.</em>
  <br>
  <em>你的 agent 每次醒来都是新的。给它一个记忆。</em>
</p>
