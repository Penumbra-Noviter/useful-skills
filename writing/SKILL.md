---
name: writing
description: 写作编排层：把长篇写作意图路由到 writing 三件套的正确阶段——writing-fragments（explore，访谈挖素材）/ writing-shape（exploit，线性成文）/ writing-beats（exploit，叙事成文），或成文后的去 AI 味润色 writing-humanizer。默认先检查已有产物文件判定阶段，给出应显式调用的 /skill 与区分理由后停下，等待用户调用或确认执行。Use when the user wants to write an article, essay, long post, story, or long-form prose; turn notes, material, or a transcript into a piece of writing; continue or reshape an already-started piece; or doesn't know how to start. 触发词：写文章、写一篇、写长帖、把素材写成文、这篇怎么写、帮我写个东西、write an article/essay/story/long post、turn this into prose、write this up、去AI味、去AI痕迹、人性化、写得像人、AI味太重、humanize、de-AI. 不接管：短回复、评论、commit message、一句话文案——那不属于三件套的成文工作。
---

# Writing（编排层）

**写作编排层，不是第四种写法。** 你先查产物文件判阶段、给出应显式调用的子 skill 推荐与路径建议，然后停下等待用户显式调用或回复「直接执行」。不重写子 skill 机制，冲突以子 skill 为准。

## 何时接，何时不接

**接**：用户要一篇**独立成文的写作物**（文章、长帖、essay、叙事、把一堆素材/笔记/录屏文字整理成文），或在写一篇的途中。
**不接**：
- 短回复、评论、commit message、一句话文案（非成文）；
- 情感陪伴、闲聊（不是写作任务）；
- 界面/海报文案、PPT 文案（属于 finesse-ui / zine-ui / to-ppt 域）。
不接时直接言明"这不是三件套的成文工作"，不强行路由。

## Step 1 · 判定阶段（先查文件系统，再问）

**文件即状态**：写作进度承载在产物文件上，先查文件，别先问。

约定产物路径（当前工作目录下）：
- `writing/fragments.md` — explore 产物（碎片堆）
- `writing/article.md` — exploit 产物（成文）

检查顺序：
1. 用户显式指定了路径？→ 用指定路径，不发明。
2. 否则查 `writing/fragments.md` 与 `writing/article.md` 是否存在。

| 文件状态 | 阶段判定 | 动作 |
|---|---|---|
| 无产物文件 | 未开始 | 看意图：有素材 → 直接 exploit；只有话题 → explore |
| 有 `fragments.md`，无 `article.md` | explore 完成，待成文 | 进入 exploit（形状见 Step 2） |
| 有 `fragments.md` 且最近会话在挖 | explore 中 | 继续 fragments（追加/就编辑），除非用户要成文 |
| 有 `article.md` | exploit 中 | 续写/改写文章文件 |
| 无产物但用户口头给了素材 | 直接 exploit | 素材即 pile，跳过 explore |

**阶段可跳过**：用户已有完整素材时，explore 不是必经仪式。先查文件，再按表走；只有文件缺失且意图不明时才问"存哪/写哪"。

## Step 2 · 路由（阶段 → 子 skill）

| 阶段 | 子 skill | 传参 |
|---|---|---|
| explore（挖素材） | `writing-fragments` | 产物路径（默认 `writing/fragments.md`） |
| exploit · 论述/说明/教程/观点型 | `writing-shape` | pile=碎片文件路径 + 产物路径（默认 `writing/article.md`） |
| exploit · 叙事/旅程/场景/回忆型 | `writing-beats` | 同上 |

**shape 与 beats 是替代关系，不是接力**：同一篇素材只需跑其一。形状模糊时按体裁判——论点推进、解释说明、how-to → shape；讲故事、带旅程感的体验/复盘 → beats；仍不清问一次，不问成默认 shape。

**路由前不用重新盘点三件套能力**——你的工作是路由和传参，不是复述机制。

## Step 3 · 输出推荐并衔接

1. **默认推荐后停下**：完成 Step 1 只读文件检查与 Step 2 阶段判定后，不读取或执行子 skill 正文，按以下格式输出并等待用户显式调用：
   - **推荐调用**：`/<slug>`（阶段：<explore / exploit 论述 / exploit 叙事 / 成文后去味>）
   - **为什么选它**：<1 句，结合意图与产物文件状态>
   - **为什么不是 `<相邻易混 skill>`**：<1 句边界区分，如 `writing-shape` vs `writing-beats`，或 `writing-fragments` vs `writing-humanizer`>
   - **可直接复制**：`/<slug> <任务说明与已确定的 pile/产物路径>`
   - 末行提示：回复「直接执行」可按推荐读取并执行；若 `article.md` 已存在且是新一篇，提醒确认覆盖或另起名。
2. **确认后或点名后执行**：仅当用户已显式点名子 skill 或明确回复「直接执行」时，才 Read 对应子 skill 的 `SKILL.md` 并按其流程执行（本文件不复制 grounding/append/只读 pile/改写规则）。
3. **路径显式带入**：无论推荐命令还是直接执行，都把 pile 路径与产物路径显式写清，避免触发子 skill「问一次存哪」的兜底。
4. **跨 session 衔接**：新会话靠产物文件判定阶段；本 skill 自身不留状态文件（状态 = 产物文件本身）。

## Step 4 · 成文后润色（可选，去 AI 味）

成文完成后（`article.md` 已存在），用户若要求"去 AI 味 / 人性化 / 写得像人 / AI 味太重 / humanize"，路由到 **`writing-humanizer`**：传产物文件路径或粘贴的文本。

- **这是润色即输出，不是第四写作阶段**：它不改写文章结构、不重新成文，只做去味编辑。执行时 Read `writing-humanizer/SKILL.md` 按其流程做，本文件不复制其模式清单。
- 触发时机：成文后用户主动要求，或成文的 AI 味明显时提议一次（"要不要我去一遍 AI 味？"），不默认自动跑。
- 无成文产物、用户直接甩一段外部 AI 文本要"去 AI 味" → 也路由到 `writing-humanizer`（它本来就是审阅/润色工具，不要求先经过三件套）。

## 通过标准

本轮路由"做对了"的判定清单：

- [ ] 接住了成文意图：用户说"写文章/写长帖/把素材写成文"，你路由到了本编排层，而不是当普通聊天处理
- [ ] 阶段判定先查文件：产物文件存在时，没有要求用户重新解释进度
- [ ] 推荐命中正确子 skill 并停下：explore（fragments）/ exploit 论述（shape）/ exploit 叙事（beats）/ 去味（humanizer）选对，附 1 行相邻易混项区分与可复制的 `/slug` 调用语句，且未在未确认时直接开干
- [ ] 路径显式带入：推荐语句或确认后的执行都带齐了 pile 与产物路径
- [ ] 去 AI 味推荐正确：成文后或外部文本要求人性化时，推荐 `/writing-humanizer` 而非当普通改写处理
- [ ] 未越界：没有新增第四阶段（去 AI 味是成文后润色，不是写作阶段），没有在编排层重述 grounding/append/模式清单等子 skill 既有机制
- [ ] 冲突先提醒：`article.md` 已存在且是新一篇时，提醒确认覆盖/另起名，没有静默覆盖

## 边界

- 不重写三件套的写作机制、文件格式、改写纪律；不把它们的规则复制到本文件。
- 不替三件套发明第四阶段（如"发布""排版"）——用户要求发布/排版时说明不在编排层内，按需走 to-ppt 等其他 skill。`writing-humanizer` 的去 AI 味同样不是第四阶段：它是成文后的润色 pass，机制在子 skill，不在本文件。
- 成文产物是 Markdown（`writing/article.md`）。用户要求把成文导出为 Word/Excel/PPT 文档时，路由到文档插件族（`documents:docx` / `presentations:pptx` / `spreadsheets:xlsx`，设计规范；旧名单一 `document-skills` 插件已拆分改名为此三件）+ officecli（执行与渲染目检，内联契约见 officecli SKILL.md 本地扩展节）；本编排层不管格式层，但必须把这条路指出去，不让产物停在 markdown 默认交付。
- 唯一职责：意图 → 阶段/润色 → 子 skill → 文件路径。路到了，执行就交给子 skill 的 SKILL.md。