# LLM 路由与多智能体模型调度：Related Work 与空白点分析

> 2026-09-10 更正：旧版“没人做动态拆分/子任务异构路由”的表述没有充分依据，现已撤回。
> 本页第 4–5 节改为待检验的问题与当前优先级；文献综述不构成穷尽性检索。
> 本轮逐篇核查、代码版本与 H1–H3 见 [GAP1 文献复核与公平对照](12-GAP1文献复核与公平对照)。
> 当前以[质量约束下的时间与 AFP 研究路线](11-质量约束下的时间与AFP-Pareto研究路线)为准。

> **主题**：Task-Decomposition-Aware Heterogeneous Model Routing（任务分解感知的异构模型路由）
> **整理日期**：2026-08-27
> **配套文献笔记**：`02-文献笔记.md`
> **讨论纪要与概念厘清**：`03-讨论纪要-概念厘清.md`
> **研究讨论辩论档案**：`04-研究讨论辩论档案.md`
> 第 1–3 节保留早期综述；本次核对的近邻及待办见[相关工作对照](https://github.com/AEALab/RefractRouter/issues/51)，未声称所有历史条目重新核验。

---

## 0. 一句话定位

当前定位需与已有方法比较：

| 你设想的分句 | 已有工作 | 拥挤度 |
|---|---|---|
| 「按难度把请求路由给不同模型」 | FrugalGPT / AutoMix / RouteLLM | 已拥挤 |
| 「让多个模型协作」 | LLM-Blender / MoA | 已有 |
| 「动态决定 Agent 结构 + 每个 Agent 的模型」 | MasRouter | 非常接近 |
| 「输入相关 DAG 与节点异构模型选择」 | DAAO；FlowCompile 等结构化工作流优化 | 有直接近邻，差异待核验 |

当前研究问题是最终质量约束下的实际时间与 AFP 收益，以及廉价在线决策是否能稳定获得这些收益；新颖性仍待验证。

---

## 1. 五类研究谱系

| 方向 | 代表工作 | 核心问题 | 与设想的接近度 |
|---|---|---|---|
| LLM Cascade | FrugalGPT、AutoMix | 小模型不行再升级大模型 | ★★ |
| 单请求 Model Routing | RouteLLM、GraphRouter、Universal Model Routing | 一个 prompt 交给哪个模型 | ★★★ |
| Multi-LLM Ensemble | LLM-Blender、Mixture-of-Agents | 多模型同时回答并融合 | ★★★ |
| Multi-Agent Routing | MasRouter | Agent 结构、角色、LLM 一起动态决定 | ★★★★★ |
| Benchmark / Router Learning | RouterBench、RouterEval、LLMRouterBench | 如何训练和评价 Router | ★★★★ |

---

## 2. 时间线演化

```
2023
 ├── FrugalGPT ────────── LLM Cascade（便宜模型先做，不行再升级）
 ├── LLM-Blender ─────── Multi-LLM Ensemble（多模型一起答，再选/融合）
 └── AutoMix ─────────── confidence → escalation（小模型答案不可靠才升级）
2024
 ├── RouterBench ─────── 标准化 routing benchmark（405k+ 推理结果）
 └── Mixture-of-Agents ─ 多模型分层协作（MoA）
2025
 ├── RouteLLM ────────── 可学习偏好 Router（strong vs weak）
 ├── GraphRouter ─────── 任务-查询-模型异构图
 ├── Universal Model Routing ─ 新模型加入无需重训（capability vector）
 ├── MasRouter ───────── Multi-Agent System Routing（★★★★★）
 ├── BEST-Route ──────── model + test-time compute 联合路由
 └── RouterEval ──────── 8,500+ 模型规模
2026
 └── LLMRouterBench ──── 统一大规模评测（400K+ / 21 数据集 / 33 模型）
```

---

## 3. Related Work 分述（五类）

### 3.1 LLM Cascade：小模型不行再升级

**FrugalGPT**（[arXiv:2305.05176](https://arxiv.org/abs/2305.05176)，2023，Chen / Zaharia / Zou）

问题定义：已有多个价格与能力不同的 LLM，如何组合以在尽量保持质量的前提下降成本。

核心思想是 cascade `M₁→M₂→M₃`：便宜模型先答，判断够不够好，不够再升级。它奠定的思想是「**不要默认调用最强模型**，而是**最小充分模型**」。报告最高约 98% 成本下降（匹配最佳单模型性能时）。**没解决任务分解**。

**AutoMix**（[arXiv:2310.12963](https://arxiv.org/abs/2310.12963)，2023）

和「难度估计器（Difficulty Estimator）」最接近。它不先预测「这题难不难」，而是问「**小模型刚生成的这个答案可靠吗**」：先 `y_s = M_small(x)`，再看 `Confidence(y_s)`，不可信才升大模型。用 few-shot self-verification，把 routing 建模成 POMDP。

关键启发：任务难度不该静态预测，真正要估计的是 `P(model m can solve t)`，即上一轮说的 `Q(t,m)`。

### 3.2 单请求 Model Routing：一个 prompt 交给谁

**RouteLLM**（[arXiv:2406.18665](https://arxiv.org/abs/2406.18665)，ICLR 2025）

Strong vs Weak 二选一：`r(x) ∈ {weak, strong}`。用 **human preference data** 学习，训练数据形如「Prompt + weak 答案 + strong 答案 + 人类偏好」，Router 学的是 `P(strong model necessary | x)`。报告保持质量的同时降推理成本超 2 倍，且有跨模型泛化。

意义：把 Router 从 `if math: strong_model` 升级成可训练模型 `Router_θ(x)`。但仍是「一个 query → 一个 model」，**没有任务 DAG**。

**GraphRouter**（[arXiv:2410.03834](https://arxiv.org/abs/2410.03834)，ICLR 2025，UIUC）

建异构图 `G=(T,Q,M,E)`（Task / Query / LLM 节点），学习 `Query↔Task↔LLM` 关系，预测 Query–LLM 边的 effectiveness 与 cost，再选模型。核心优势是**对新模型做 inductive generalization**——模型池变了不一定整个 Router 重训。这已经是「模型能力画像 + 任务画像 + 匹配」，很接近设想里的动态模型市场。

**Universal Model Routing**（[arXiv:2502.08773](https://arxiv.org/abs/2502.08773)，2025）

明确研究「Router 训好后，模型池突然冒出没见过的新模型怎么办」。把每个模型表示成 feature vector `m_i → z_i`（能力画像），学 `f(x, z_m) → success` 而不是 `f(x) → ModelID`，因此对模型 ID 无强绑定。测试了 30+ 个 unseen LLM。**和「Model Registry + Capability Vector」高度一致**。

### 3.3 Multi-LLM Ensemble：多模型一起答再融合

**LLM-Blender**（[arXiv:2306.02561](https://arxiv.org/abs/2306.02561)，ACL 2023）

同一模型不是在所有输入上都最好，于是 prompt 同时喂多个 LLM，`PairRanker` 两两比较答案（`A_i > A_j?`），`GenFuser` 融合最好的几个。对应「Best-of-N / Judge / Ensemble」路线。问题是 `Cost ≈ Σ Cost(M_i)`，只适合高价值任务，不适合每次请求。

**Mixture-of-Agents（MoA）**（[arXiv:2406.04692](https://arxiv.org/abs/2406.04692)，2024，Together AI 等）

分层结构：Layer 1 多个 Agent 并行 → 输出汇总喂 Layer 2 的 Agent → Aggregator。核心假设是「LLM 有协作能力，能用别的模型的输出提高自己」。在 AlpacaEval 2.0、MT-Bench 上很强。但通常是**固定架构**，不强调不同任务需要不同 Agent 数量、拓扑和 LLM。

### 3.4 Multi-Agent Routing：和设想最接近

**MasRouter**（[arXiv:2502.11133](https://arxiv.org/abs/2502.11133)，ACL 2025）★ 精读

正式提出 Multi-Agent System Routing（MASR）。传统 routing 是 `query → LLM`，而 MAS Router 应同时决定三件事：

```
query → { collaboration mode（协作模式）
          agent roles（角色分配）
          LLM for each agent（每个 Agent 的模型）}
```

用 cascaded controller network：Collaboration Determiner（latent-variable）→ Role Allocator（probabilistic cascade）→ LLM Router（multinomial recommendation）。五个 benchmark 上相对 routing baseline 有质量提升 + 显著成本下降。

**但它和设想仍有区别**：MasRouter 是 `Query → MAS Configuration`（这个问题该组建什么 Agent 团队），而设想更进一步是 `Task → Task Decomposition → Subtasks → Heterogeneous Models`（先动态发现问题的计算结构，再让不同能力模型承担 DAG 不同节点）。这描述了当时设想的差异，但不足以证明空白；当前还必须与 DAAO、FlowCompile 等近邻逐项比较。

### 3.5 Benchmark / Router Learning

**RouterBench**（[arXiv:2403.12031](https://arxiv.org/abs/2403.12031)，2024）

405k+ model inference outcomes。核心价值是给了 `R_ij = Performance(query_i, model_j)` 矩阵，能算出 `OracleRouter(q_i) = argmax_j R_ij`，再拿自己的 Router 和 Oracle 比差距。

**RouterEval**（[arXiv:2503.10657](https://arxiv.org/abs/2503.10657)，EMNLP 2025 Findings）

12 种主流评估、8,500+ LLM、2 亿+ performance records。提出「Model-level Scaling Up」：传统 scaling law 是「更大模型→更好」，而 routing 可能出现「**更多异构模型 + 更好 Router → 更好**」，即从 Scaling Model 转向 **Scaling Model Ecosystem**。这个思想很有价值。

**LLMRouterBench**（[arXiv:2601.07206](https://arxiv.org/abs/2601.07206)，2026）

400K+ instances / 21 datasets / 33 models / 10 种 baseline。得出一个值得警惕的结论：**很多看起来复杂的新 Router，统一评估后未必明显超过简单 baseline，且 Oracle-performance gap 仍很大**。说明「任务-模型互补性」理论上很明显，但现在的 Router 远没吃干净——这个领域还早。

---

## 4. 研究问题与当前优先级

以下是项目要验证的问题，不再称为已经证明无人研究的空白。

### Gap 1 — 什么时候值得分解任务（当前核心）

任务分解和自适应工作流已有研究。例如 [DAAO](https://arxiv.org/html/2509.11079v3)
按输入难度调整 DAG 算子与模型；[FlowCompile](https://arxiv.org/html/2605.13647v1)
针对预定义工作流搜索模型、预算和结构配置的质量—时延权衡。
因此，“Task → DAG → node → model”本身不能支持首创判断。

本项目当前候选问题是：对材料分析、规则核对、多部分决策，能否通过廉价的输入相关拆分与选模，
在最终成果达标时改善**实际端到端时间与 AFP**，且规划、汇总、验证及失败开销都已计入？
当前收窄为“拆分净收益能否被廉价预测”的经验研究，尚未证明方法新颖性。
已完成的逐篇核对和可证伪条件见 [#51 复核报告](12-GAP1文献复核与公平对照)。

### Gap 2 — 节点级异构路由（作为 Gap 1 的手段）

先比较同一图、相同执行条件下的单模型和异构模型分配，隔离选模收益。
既有方法已经涉及细粒度模型配置，不能再写“没人占”。如果异构分配没有额外价值，允许保留同模型方案。

### Gap 3 — 上游状态影响质量预测（待校准的问题）

相同节点在不同上游材料下可能表现不同，局部高分也未必组合出合格最终成果。
需要检验预测在真实上游状态中的校准与迁移；不默认节点相互独立，不把局部成功率乘积当作已验证最终质量。
ProgRouter 已使用中间进展，FlowCompile 已建立结构相关代理；
当前仅检验本项目真实上游变化下的校准，不宣称首次考虑状态。

### Gap 4 — 模型池动态变化（暂缓）

当前先冻结 provider、模型版本和计费规则，获得可解释对照。
新模型接入、能力迁移与变化检测留到静态模型池证据形成之后；不再把“组合未检索到”写成空白证明。

### Gap 5 — 联合选择结构、模型和计算预算（收窄范围）

第一轮只研究直接回答/拆分、节点模型、必要的计算预算及并发；动态再拆在后续对照。
Agent/tool 扩张、复杂 RL 和动态市场暂缓。LLMCompiler 已支持重规划，LAS 已研究廉价门控；
统一公式、门控或恢复机制本身不构成新贡献。

### Gap 6 — 面向当前问题的评估材料（研究基础）

需要来源与模板独立、能核验最终成果的任务，以及同质量下的完整时间/AFP 证据。
不能从 query-level benchmark 的 oracle gap 推断“缺任务结构导致差距”，也不能仅凭本次检索声称没有相关 benchmark。
评估覆盖、最近数据集适配和材料审查在新协议中明确。

## 5. 当前优化目标与验收

```text
输入：用户任务、给定材料、质量要求、可选时间/AFP 上限
决策：直接回答或输入相关 DAG、节点模型与计算预算、合法并行调度
目标：在成果达标的前提下，寻找端到端时间与 AFP 的非支配方案
```

先核验最终交付的质量要求，再比较资源开销。成功、失败与缺失结果均保留，
规划、执行、汇总、交付验证和恢复都入账；独立研究开销另列。
完整定义见 [Pareto 解与路由评估](10-Pareto解与路由评估)。

当前尚未证明稳定的时间—AFP 优势，也未完成新颖性论证。
原固定 DAG 试验和 PR #49 的执行验证提供可复用基础，不能替代新的研究验收。

---

## 6. 阅读路线

当前 GAP1 优先读 DAAO、FlowCompile、LLMCompiler，再按主张读 MasRouter、ProgRouter、LAS。
以下保留早期谱系阅读建议；当前对照选择以 [#51 复核报告](12-GAP1文献复核与公平对照)为准。

**如果只精读三篇**（代表三个关键阶段）：

1. **RouteLLM** — 单任务可学习路由
2. **GraphRouter** — 任务-模型关系建模
3. **MasRouter** — 多智能体组织路由

**如果要串完整谱系（8 篇）**：

`FrugalGPT → AutoMix → RouteLLM → GraphRouter → Universal Model Routing → MasRouter → BEST-Route → RouterEval`

**如果准备动手做算法**：先补 RouterBench（要它的 `(query, model)` 矩阵算 Oracle 差距），再读 LLMRouterBench（搞清楚简单 baseline 到底强在哪，别一上来就堆复杂结构）。
