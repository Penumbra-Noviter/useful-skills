# REVISIONS — project-kickoff 修订日志

> 记录「为什么有这条规则」：日期 + 来源 + 动机。
> 与 `TO-TICKETS.md`（待办事实来源，记「做了什么」）互补；与经验蒸馏（记「可迁移教训」）互补。
> 运行本 skill 的流程**无需读取**本文件；维护者每次修改 SKILL.md 后补一行。
> **折叠口径（2026-12-06 起）**：2026-11 之前的批次记录折叠为一句摘要，细节由 git 历史承担
> （`git show edbf167:project-kickoff/REVISIONS.md`）；11 月及以后逐条保留。

- 2026-12-28　按用户要求清理仍会触发全流程的旧引用，修复新增常数反向用例对已退役名称的依赖。

## 评估基线登记（评估锚点，2026-09-05 AD 批次建立）

> **规则**：每次 dao-skill（或等价外部评估）审阅本 skill 后，在此追加一行登记；评估前先读本表对齐口径。
> 得分对比只与**同证据级别、同评分口径**比（E1 结构估分 ≤ 85 封顶，E2+ 才可上探）；缺原始报告的口径不可比，不进入趋势比较。

| 评估日期 | 对象/批次 | 得分 | 证据级别 | 判定 | 来源 |
|---|---|---|---|---|---|
| 2026-08-27 | project-kickoff 全量（Z 批前） | 83/100 | E1 | 结构估分（MVP 档），Trust PASS | 会话记忆 `project-kickoff-dao-eval-christitus`；产出补丁 A / Z2 / Z3 / Z4 |
| 2026-09-01 | AA 批次（Ponytail 注入后） | 58/100 | 未记录 | provisional 待测 | REVISIONS AB 批「动机」转引；**原始评估报告缺失，与 83 基线差异原因未核实** |
| 2026-09-05 | project-kickoff 全量复评 | ≈82/100 | E1 | 结构估分（MVP 档），Trust PASS | 本会话（ZCode 会话）；产出 AC 批次补录 |
| 2026-09-14 | project-kickoff 全量（AI 批后） | 84/100 | E1 | 结构估分（MVP 档），Trust PASS（CONDITIONAL 2 项：allowed-tools 缺失 / provenance 未披露） | DSH 会话 dao-skill Mode D；产出 AJ 批次补录（allowed-tools + 依赖与来源） |
| 2026-09-20 | project-kickoff 全量（AK/AL 批后复评） | 85/100 | E1（完成门脚本局部 E2：4 合成场景 dry-run） | 结构估分（E1 封顶 85，达可发布候选下限；运行时可靠性未验证，受限环境使用），Trust PASS（09-14 两项 CONDITIONAL 已由 AJ 解除） | ZCode 会话 dao-skill Mode D；零 SKILL.md 改动（仅本登记行 + 记忆） |
| 2026-09-21 | project-kickoff 复评（hanhua 标准档批次执行证据包） | 87/100 | **E2 整体 / 限定环境 E3 局部**（真实批次执行记录：9 工单 3 波、门禁命中矩阵 8 Critical、check-complete 实测、复现测试红绿） | 可发布候选（E1 帽解除升级；非「已验证发布」——单批次 + 同源执行限制 E4 与顶满） | ZCode 会话 dao-skill Mode D 复评；证据包 = hanhua DEV_LOG 第九十三会话 + docs/research/kirikiri-tags-tft-overlay/；逐维 +3（流程可靠性 15→16 / 结果有效性 15→16 / 证据闭环 9→10） |

**口径说明（2026-09-05 核实）**：08-27 与 09-05 两次同为 dao-skill Mode D、E1 结构审，83/82 同口径正常波动（E1 上限内），无 P0/P1 回归；09-01 AA 批次 58/100 无原始评分报告，无法确认同口径，不作为趋势比较基线——下次评估按本表口径复测对齐（对象 = 当次全量 SKILL.md 状态、证据级别 = E1、评分 = dao-skill rubric 100 分制）。

## 2026-11 之前 · 治理记录（2026-12-06 折叠为一句摘要）

> 2026-08-10 ~ 2026-10-03 的 42 条批次记录（I 批次 ~ AP 批次，含尾部 2026-08-21 W 批次补充）已折叠：
> 本 skill 在该时段从「单文件步骤清单」演进为「路由 + 门禁 + 子智能体编排」体系——分支 A 雾厚探测、
> plan-tickets 切票粒度与出口机械预检、波次并行与完成门、测试诚实协议、四轴评审与修复轮次、
> 阈值标定复盘均在此期间定型，各批次的动机与治理论证不再逐条保留；细节可由 git 取回：
> `git show edbf167:project-kickoff/REVISIONS.md`。

## 2026-12-06 · 正文分层：SKILL.md 瘦身为入口+索引，细则下沉 references/（AQ 批次）

- **内容**：① `SKILL.md` 77647 B / 446 行 → 13043 B / 163 行（**注入体积降至约 1/6**），只留入口、读取协议、第 0 步续接、五维路由、阶段门禁表、全局硬不变量、常数名称表、agentType 分发表、编排落点；② 细则按节点拆为 7 个 `references/` 文件：`preflight.md`（步骤 0）、`branch-a-wayfinder.md`（分支 A）、`plan-tickets.md`（步骤 1/1.5/2/2.1/2.2/2.3）、`wave-execution.md`（步骤 3/4/4.5）、`review-and-build.md`（步骤 5/5.5）、`closeout.md`（步骤 6/abort/完成段）、`maintainer.md`（自身演进规则/校验/常数定位表）——搬迁时逐段保文，仅重排折行；③ `SKILL.md` 新增**强制读取协议**表（节点 → 必读文件），未读不得执行该节点；④ `QUICKREF.md` 常数索引改指 `references/` 定义处；⑤ `validate_skills.py` 升级为**跨文件语料校验**（SKILL.md + QUICKREF.md + references/*.md），新增跨文件引用校验与**常数定义处校验**（定位表 + 名称与数值同段落），并支持 `PROJECT_KICKOFF_SKILL_DIR` 覆盖；⑥ 新增 `falsify_validator.py`（5 类违约必须变红）。
- **动机**：用户提问「skill 正文是不是很长，每次注入会不会太多」——实测 77.6 KB 正文每次加载全量注入（本会话甚至重复注入两段），而 skill 自身早已声明「先读 QUICKREF、正文按需查阅」，分层只停在文件组织上、没落到注入层。真正把细则移出注入路径，才能既保全部规则、又让每次加载只付入口成本（约 13 KB），细节点到才读（单节点 2.7–22.7 KB）。
- **治理**：`validate_skills.py` 通过（9 文件 / 1080 行语料全绿）；`falsify_validator.py` 5/5 变红——初版校验器被 falsify 抓出两个真实盲点（反引号包裹的跨文件引用完全未校验；常数名只靠「出现 ≥2 次」时，定义段被删仍全绿，因为索引行与内常数列表就能满足计数），已分别修为「反引号容忍的 file_ref 正则」与「常数定位表 + 名称/数值同段落」。旧版 446 行内容用 263 项锚点清单核对（254 命中，9 项为措辞/标点差异，无规则丢失）；目录被 `.gitignore` 排除、无 git 历史，故以锚点核对代替字节 diff，该事实与新增强制备份条款一并写入 `references/maintainer.md` §版本控制与备份。未改任何规则语义、未新增/删除常数、未动确认档与门禁结构。
- **来源**：DSH 会话（用户指出注入体积问题，要求「SKILL.md 瘦身成入口+索引，细则下沉按需读取」）
- **后续（同日）**：分层过程中发现本 skill 目录被 `.dsh/skills/.gitignore` 排除、规则正文无 git 历史，遂登记 TECH_DEBT T-07；用户拍板「从 .gitignore 移除该行」，已删除该行并把 16 个正文文件纳入版本治理（`git log -p -- project-kickoff` 可回溯）。旧规则中的「三副本 md5 复查」因 `~/.cc-switch/skills`、`.dsh/skills`、`~/.zcode/skills` 实为同一批物理文件而作废，替换为 commit 纪律（见 `references/maintainer.md` §版本控制与备份）。

## 2026-12-06 · 文档健康审查接入骨架步骤（doc-scaffold 双向接线）

- **内容**：① 第一步「骨架检查/搭建」新增「文档体系与机械门禁（标准档/完整档项目必做，轻量模式豁免）」段——调 `doc-scaffold` skill 落地档位判定、核心文档、`DOCUMENTATION_STANDARDS.md` 总表与三道 pre-commit 门禁；存量项目按该 skill 步骤 4.5 处理接口不一致；完成判据 = 三道门禁各做过一次 falsify 并确认变红 + `sh .git/hooks/pre-commit` EXIT=0；② 阶段门禁「预检」行补该判据（轻量模式豁免 / doc-scaffold 不可用须声明降级）。
- **动机**：`doc-scaffold` 的「调用方与交接」一直声明 project-kickoff 步骤 0 是它的编排方，但 kickoff 全文（`doc-scaffold|DOCUMENTATION_STANDARDS|doc_sync|doc_standards|pool_cleanup` 五词）**零命中**——交接契约单向声明、从未接线，是真实的断链。断链后果在 ctrl 项目实证：项目升完整档 10 天后仍无规范总表、第三道门禁缺失。同时把「falsify 才证明门禁有效」写进完成判据——ctrl 批次实测到 `doc_standards_check.py` 的挂载检查是全文子串匹配，删掉调用语句仍绿（绿而漏），只凭「全绿」验收无法发现这类缺陷。
- **治理**：`validate_skills.py` 通过；本改动只增判据与调用点，不改 kickoff 阶段结构、不新增确认门禁（轻量模式与确认档豁免规则照旧）。
- **来源**：ZCode 会话（用户提出「把文档健康审查嵌入 kickoff 某一流程」+ ctrl doc-standards 批次失败记录）

## 2026-12-06 · 质量判据对标（门禁外化 / 断言有效性 / 评审可行性 / 文档膨胀）

- **来源**：代码项目质量调研（`D:\Desktop\Craft\research\healthy-project-2026\`，71 个一手来源）；用户拍板「全部按推荐优化」。
- **改动（7 处，均为节点细则增强，未改流程骨架、未改任何既有数值）**：
  1. `references/preflight.md` §工程 preflight：新增「门禁守卫位置」与「依赖健康」两项——仅本地 hook 记为**软门禁**（可 `--no-verify` 绕过、换机失效），须记降级项并在完成段汇报，不得宣称「已有持续门禁」。
  2. `references/plan-tickets.md` §2.3：出口预检 **四检 → 五检**，新增第 5 项「评审可行性预检」——预估变更量超默认目标的票须附一句「为何无法再拆」。不改切票粒度数值（Google 百行级是 CL 粒度，本 skill 是**票**粒度，不可换算）。
  3. `references/wave-execution.md` §过程遥测：超硬上限未拆票从「必录」升为「必录 + 必解释」，缺理由由波间汇报提示（不阻断）。
  4. `references/review-and-build.md` §5：新增「轻量模式最小突变抽查」（抽 10 个测试改错关键返回值，≥8 必变红）——轻量模式无四轴无波末审核，这是该档唯一断言有效性判据。
  5. `references/review-and-build.md` §5「审计员姿态」补边界：禁**代改**不禁**解释**，审计员可陈述影响与失效场景。
  6. `references/closeout.md` §收尾清单：交付后复核由「可选」升为**默认**（METR 自评与实测符号相反）；第 5 项汇报新增「承重改动一句话解释」；新增第 6 项「文档单体膨胀自查」。
  7. 新常数 **文档单体膨胀阈值 = 2000 行 或 100 KB**（定义处 `references/closeout.md` §收尾清单），已同步 SKILL.md 内常数列表 / QUICKREF §7 / maintainer.md 常数定位表。
- **动机**：三项外部证据直接冲击既有判据——①覆盖率与缺陷检出仅弱相关（ICSE 2014），轻量模式仅凭覆盖率交付缺对抗验证；②评审主要产出含知识传递（Bacchelli & Bird ICSE 2013），原「禁一切建议」把解释也一并禁掉；③门禁可被 `--no-verify` 绕过时，「有门禁」与「门禁生效」是两件事，而 skill 原预检只验「三道门禁做过 falsify」不验「守卫在哪」。
- **治理**：改后跑 `validate_skills.py`（9 文件 / 1154 行，✅ 通过）+ `falsify_validator.py`（5 类违约全部变红，✅）。falsify 的「新常数未登记」用例锚点从相邻两项改为列表尾部结构（`零命中复核阈值）`），否则每次扩充内常数列表都会假红——本次即由新增常数暴露。
- **回滚**：`git revert` 本提交即恢复；新常数回滚需同时删 SKILL.md 列表项与 maintainer 定位行（否则校验红）。

## 2026-12-31 · 硬规则阻断式：点名后先读 references，全自动不减免工序

- **内容**：`SKILL.md` 顶部新增「硬规则（阻断式，先读）」3 条：① 点名本 skill 后先读「读取协议」命中的 references 再开工，只读主文件不等于执行流程；② 工序不可减免（工件/候选落盘 → 建票 → 首个 commit → 独立复核 → 收尾），「全自动」只决定确认节奏；③ 步骤 0 产出固定为批次 slug、审查/方案工件路径、候选→票映射（含拒绝项与理由），缺任一项不得开始实现。「读取协议」标题改为「读取协议（阻断式）」。
- **动机**：2026-12-31 liikesim-rs 批次 351 事故——主会话只读了 `SKILL.md` 就开写，`preflight` / `plan-tickets` / `wave-execution` / `review-and-build` 的具体动作从未进入上下文；又拿上一批的产物形状当流程模板、把「全自动」误读为减免工件，结果 10 票「先实现后补票」，而 pre-commit 只强制文档/池检查、工序全绿。用户 `/retro` 叫停并要求把根因落为流程约束。
- **治理**：`validate_skills.py` 通过（9 文件 / 488 行）；`falsify_validator.py` 5 类违约全部变红；未改阶段结构、内常数与确认档规则。
- **来源**：ZCode 会话 2026-12-31（用户点名 kickoff + improve-codebase-architecture 后的流程复核）

## 2026-12-31 · 为「可跳过的工序」补机械约束（路由判据 / 批次清单 / 复核触发 / 结构守卫）

- **背景**：同日批次 351 事故暴露的不是单条规则缺失，而是**判断权全留给了模型自评**：路由可自称「低风险局部改动」、建票以「是否协作/交付」为条件、复核以「高风险才做」为条件，而唯一机械检查 `check-complete.py` 依赖一个**可选**的编排文件。结果 20 个候选被拆成「每条都低风险」直接做完 10 票，无工件、无票、无复核，全部机械门仍绿。
- **补漏（6 处）**：
  1. `SKILL.md` 硬规则新增 4 条：路由按客观触发（改动数量/跨模块/契约与默认路径/可回退性）、批次清单为步骤 0 强制产出、范围收缩须用户裁决、复核触发客观化；「全自动」在阶段门禁中定义为「只去掉逐阶段确认」。
  2. `references/preflight.md` 新增 §路由判据（事实表，任一不满足即批次）与 §批次清单（必备节：基线/工件/候选→票/工单/验证 + STATUS），串行不豁免。
  3. `references/plan-tickets.md`：建票取消「是否协作/交付」前提；§2.2 明确全自动不改档位；§2.3 出口预检增收「清单存在且候选→票闭合」。
  4. `references/wave-execution.md` §3：串行批次也建清单；无清单 = 无完成门。
  5. `references/review-and-build.md` §5：新增独立复核触发清单与「复核前工序三问」；`references/closeout.md` 完成段新增强制完成门（check-complete + check-manifest）与工序证据汇报。
  6. 新脚本 `scripts/check-manifest.py`：清单结构 / 候选→票闭合 / 拒绝理由 / 收尾终态与验证回填；`--self-test` 9 组正反例。`validate_skills.py` 新增「工序硬规则结构」检查（关键标记缺失即红），`falsify_validator.py` 增加第 6 类违约（删硬规则标题）证明会变红。
- **治理**：`validate_skills.py` 通过；`falsify_validator.py` 6 类违约全红；`check-manifest.py --self-test` 9/9。
- **来源**：ZCode 会话 2026-12-31（用户 `/retro` 指出「model 很容易跳过我设计的流程而减少步骤」，要求总结并补漏）

## 2026-12-31 · 内化真实产物验证、可验证单元、注释卫生与交付文字规则

- **内容**：吸收 poteto 的具体原则为 kickoff 自有工序规则，不引入外部 skill 依赖：
  1. `SKILL.md` 硬规则新增第 7 条：每条验收绑定可观察判据与证据形式；行为变更以真实入口/真实产物为证，编译、类型检查、mock 单测与实现者自述只能辅助；缺陷先复现失败再修，当前可验证单元通过后才进入下一个；评审前由实现者清理本次 diff 的注释卫生。
  2. `references/plan-tickets.md` §2：建票阶段先写可观察验收判据、证据形式和真实产物要求；缺陷票先写失败复现，迁移/批量改动先留基线。
  3. `references/wave-execution.md` §4：新增「验证单元纪律」——本票判据先行、按可验证单元推进、真实产物取证、交付检查点必须绿色；§4.5 冒烟以实际输出和可观察行为为证，不以启动成功或编译通过代替。
  4. `references/review-and-build.md` §5：新增「评审前清理（实现者，非复核者）」注释卫生段；复核执行增加真实产物证据核对、红先绿核对与报告文字要求（可定位证据、无笼统评价）。
  5. `references/closeout.md` 完成段：`## 验证` 回填真实产物证据、命令退出状态、红先绿证据与有限证据标注；新增交付文字去填充规则。
  6. `QUICKREF.md` §9 增补易漏点；`validate_skills.py` 的 `NON_NEGOTIABLE_MARKERS` 增加「验证单元纪律」「评审前清理」「真实产物」等守卫；`references/maintainer.md` §校验闸门行为同步说明。
- **动机**：用户要求在 kickoff 实现与评审流程中吸收 poteto 的原则（prove-it-works、sequence-verifiable-units、unslop、no-comments），但明确不把 poteto skill 纳入运行流程。核心是补强「真实产物证据、逐单元验证、注释与交付文字质量」，不改变批次清单格式、阶段结构、常数和确认档规则。
- **治理**：`validate_skills.py` 通过（9 文件 / 578 行）；`falsify_validator.py` 6 类违约全红；未新增外部依赖，未修改 `check-complete.py` / `check-manifest.py`。
- **来源**：ZCode 会话 2026-12-31（用户确认「开始吸收」）

## 2026-12-31 · 运行时门禁 kickoff-gate.py：路由 / 清单生命周期 / 证据收据 / 收尾门

- **背景**：`validate_skills.py` 只校验规则文本存在，不能证明模型运行时遵守；文字约束仍可能被跳过。用户要求把路由、清单生命周期、证据结构和收尾门收敛成一个可被钩子/CI 调用的运行时 gate，并留下自动检查路径。
- **新增**：
  1. `scripts/kickoff-gate.py`：
     - `route`：按 git/文件事实判定 direct / batch（跨模块、契约/迁移路径命中），语义事实（独立改动数、不可回退、跨会话）由显式 flag 提供；`--enforce` 在 batch 缺清单时返回非零。
     - `record`：真实运行验证命令并追加 `evidence/<票号>.jsonl` 收据，绑定命令、退出码、git HEAD、工作树指纹（前后）与输出摘要；命令失败也留记录但不满足完成证据。
     - `check <manifest> --stage plan|execute|review|closeout`：校验清单结构、真实基线 commit 及其祖先关系、STATUS 合法性/终态、证据收据存在与新鲜度、`## 验证` 非占位符；收尾门 fail-closed。
  2. `scripts/check-manifest.py`：修复 `## 验证` 仍为 `（收尾回填）` 占位符时 `--final` 真空通过的缺口；`--self-test` 增至 10 组。
  3. `SKILL.md` / `QUICKREF.md` / `references/preflight.md` / `plan-tickets.md` / `wave-execution.md` / `review-and-build.md` / `closeout.md`：接入 gate 命令与证据收据规则；`validate_skills.py` 的 `NON_NEGOTIABLE_MARKERS` 增加 `kickoff-gate` 守卫；`references/maintainer.md` 补文件拓扑与自检说明。
  4. ZCode `~/.zcode/agents/{implement,code-review,plan-tickets}.md` 与 dsh desktop `cordis.patch.yml` 对应 agent preset 同步前次内化规则与 gate `record`/`check` 调用要求。
- **动机**：把「模型可能不遵守文字约束」转成可判定的退出码与证据收据：钩子/CI 跑 `route --enforce`，实现子代理用 `record` 取证，评审前跑 `check --stage review`，收尾跑 `check --stage closeout`；证据过期或缺失即失败。未引入外部依赖，旧 `check-complete.py` / `check-manifest.py` 保留并被 gate 复用。
- **治理**：`kickoff-gate.py --self-test` 15/15 通过；`check-manifest.py --self-test` 10/10 通过；`validate_skills.py` 通过（9 文件 / 588 行）；`falsify_validator.py` 6 类违约全红；CLI 负路径（batch 缺清单 / 失败记录 / 失败 closeout）退出码均为 1；dsh YAML 解析通过且新增规则可检出。
- **来源**：ZCode 会话 2026-12-31（用户引用「把路由、清单生命周期、证据结构和收尾门收敛成一个可被钩子/CI 调用的运行时 gate 脚本」）
