# LLM 路由与多智能体模型调度：Related Work 与空白点分析

> **主题**：Task-Decomposition-Aware Heterogeneous Model Routing（任务分解感知的异构模型路由）
> **整理日期**：2026-08-27
> **配套文献笔记**：`02-文献笔记.md`
> **讨论纪要与概念厘清**：`03-讨论纪要-概念厘清.md`
> **研究讨论辩论档案**：`04-研究讨论辩论档案.md`
> **所有 arXiv / 会议链接均已逐篇检索核实**，不是凭记忆编号。

---

## 0. 一句话定位

把设想拆成两句话，分别查重，结论如下：

| 你设想的分句 | 已有工作 | 拥挤度 |
|---|---|---|
| 「按难度把请求路由给不同模型」 | FrugalGPT / AutoMix / RouteLLM | 已拥挤 |
| 「让多个模型协作」 | LLM-Blender / MoA | 已有 |
| 「动态决定 Agent 结构 + 每个 Agent 的模型」 | MasRouter | 非常接近 |
| 「先动态发现任务的计算结构（DAG），再让异构模型承担不同节点」 | **无** | **明显空白** |

前三个都已经有人占坑，第四个才是真正没被做透的方向。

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

**但它和设想仍有区别**：MasRouter 是 `Query → MAS Configuration`（这个问题该组建什么 Agent 团队），而设想更进一步是 `Task → Task Decomposition → Subtasks → Heterogeneous Models`（先动态发现问题的计算结构，再让不同能力模型承担 DAG 不同节点）。两者不完全一样，这就是空白。

### 3.5 Benchmark / Router Learning

**RouterBench**（[arXiv:2403.12031](https://arxiv.org/abs/2403.12031)，2024）

405k+ model inference outcomes。核心价值是给了 `R_ij = Performance(query_i, model_j)` 矩阵，能算出 `OracleRouter(q_i) = argmax_j R_ij`，再拿自己的 Router 和 Oracle 比差距。

**RouterEval**（[arXiv:2503.10657](https://arxiv.org/abs/2503.10657)，EMNLP 2025 Findings）

12 种主流评估、8,500+ LLM、2 亿+ performance records。提出「Model-level Scaling Up」：传统 scaling law 是「更大模型→更好」，而 routing 可能出现「**更多异构模型 + 更好 Router → 更好**」，即从 Scaling Model 转向 **Scaling Model Ecosystem**。这个思想很有价值。

**LLMRouterBench**（[arXiv:2601.07206](https://arxiv.org/abs/2601.07206)，2026）

400K+ instances / 21 datasets / 33 models / 10 种 baseline。得出一个值得警惕的结论：**很多看起来复杂的新 Router，统一评估后未必明显超过简单 baseline，且 Oracle-performance gap 仍很大**。说明「任务-模型互补性」理论上很明显，但现在的 Router 远没吃干净——这个领域还早。

---

## 4. 空白点分析

把「还有人没做透的地方」压成六条，每条给出「现状 / 最接近的工作 / 还缺什么」。

### Gap 1 — 任务分解（最核心）

- **现状**：所有 Router 的输入都是「一个 query/请求」，输出是「一个模型」或「一组模型/Agent 配置」。
- **最接近**：MasRouter（组织团队）+ GraphRouter（任务-查询-模型图）。
- **还缺**：没人做「先动态发现任务的计算结构 `T → G_T = (V_T, E_T)`，再给每个节点 `v_i` 打上 `(type, difficulty, risk)` 标签，然后才路由」。这是整个方向的地基，地基是空的。

### Gap 2 — 子任务级异构路由（更细粒度）

- MasRouter 停在 `Query → MAS Configuration`；设想是 `Task → DAG → Subtask → Heterogeneous Models`。
- 两者的差距在于**决策的颗粒度**：一个在「团队」层面，一个在「DAG 节点」层面。后者属于 Subtask-Level Heterogeneous LLM Routing，没人占。

### Gap 3 — 难度估计从「静态」到「条件概率」

- AutoMix 已经把「任务难度」改成「小模型答案可靠性」`P(m solves t) = Q(t,m)`，但仍是二段式升级。
- **还缺**：把 `Q(t,m)` 推广到 DAG 多节点、多模型的条件概率。每个子任务对每个候选模型都有个可解概率，整条路径的概率是这些的联合——没人这么建模。

### Gap 4 — 「动态模型市场 × 任务分解」的组合

- Universal Model Routing 解决了「新模型加入」（capability vector），GraphRouter 解决了 inductive generalization。
- **还缺**：两者都还是「单请求」前提。模型池动态变化 + 任务动态分解这两件事的组合是空白。

### Gap 5 — 决策变量统一化

- 现有 Router 的 action 要么是 model（RouteLLM），要么是 model+compute（BEST-Route），要么是 Agent 配置（MasRouter）。
- **还缺**：把三件套联合优化——`π : (s_i, B, H) → (a_i, m_i, c_i)`，其中 `s_i` 是第 i 个子任务状态、`B` 是剩余预算、`H` 是前序执行历史、`a_i` 是 Agent/tool、`m_i` 是模型、`c_i` 是 test-time compute。BEST-Route 已经走到 model+compute，但没人再往前加 agent/tool 和预算约束。

### Gap 6 — Benchmark 缺口（做算法必须先补）

- RouterBench / RouterEval / LLMRouterBench 全是 **query-level** 的 `(query, model)` 对。
- **还缺**：没有 task-decomposition-aware 的 benchmark，即「复杂任务 → DAG → 子任务 → 模型」的标注数据。这也解释了 LLMRouterBench 发现的 Oracle gap 为什么还很大——**现有评测根本没测到「任务结构互补性」这一层**，Oracle 的天花板被低估了。

---

## 5. 决策变量统一形式

把六个 gap 收口成一个形式化表述：

```
π : (s_i, B, H) → (a_i, m_i, c_i)

  s_i ：第 i 个子任务状态
  B   ：剩余预算
  H   ：前序执行历史
  a_i ：Agent / tool
  m_i ：模型
  c_i ：test-time compute

优化目标：
  max_π  E[ Q(T) − λ·C − μ·L ]
         ↑质量   ↑成本  ↑延迟
```

这比现在绝大部分 Router 都完整——它们要么没有任务分解（Gap 1/2）、要么没有预算和历史（Gap 5）、要么评测层没跟上（Gap 6）。

---

## 6. 阅读路线

**如果只精读三篇**（代表三个关键阶段）：

1. **RouteLLM** — 单任务可学习路由
2. **GraphRouter** — 任务-模型关系建模
3. **MasRouter** — 多智能体组织路由

**如果要串完整谱系（8 篇）**：

`FrugalGPT → AutoMix → RouteLLM → GraphRouter → Universal Model Routing → MasRouter → BEST-Route → RouterEval`

**如果准备动手做算法**：先补 RouterBench（要它的 `(query, model)` 矩阵算 Oracle 差距），再读 LLMRouterBench（搞清楚简单 baseline 到底强在哪，别一上来就堆复杂结构）。
