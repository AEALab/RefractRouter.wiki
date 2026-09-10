# 质量约束下的时间与 AFP Pareto 研究路线

> 2026-09-10：[#51 文献复核与公平对照](12-GAP1文献复核与公平对照)已形成。
> 当前按有停止条件的经验研究推进；新颖性与性能优势均未证实。

> 日期：2026-09-10。用户已确认研究目标和第一轮任务范围。
> 本页与 [GitHub 研究主线](https://github.com/AEALab/RefractRouter/issues/50) 对应。
> 当前处于研究协议与排期阶段，以下初稿参数不是已经完成的实验。

## 要回答的问题

用户已确认：在任务成果达到用户可接受质量的前提下，优化从提交任务到最终交付的时间与 Ark AFP 消耗。
第一轮聚焦**材料分析、规则核对、多部分决策**。这是当前研究主线；旧实验的冻结协议与原始证据继续保留。

用人话说：**哪些任务直接回答就好，哪些值得拆开；值得拆时，拆多细、各节点用什么模型，才能更快或更省？**

我们寻找质量合格方案中的时间—AFP 非支配集合。更快但稍贵、更省但稍慢，均可能有价值；同样质量下同时更慢且更贵的方案没有优势。质量不能靠费用降低来抵消关键事实错误。

## 研究边界与阶段

1. 先复核相关工作，明确能区别于已有方法的假设和必需对照。DAG、异构选模、Pareto 本身均不是已证实的新贡献。
2. 冻结独立任务、质量标准、人工与模型评审边界，以及成本、时间、失败的统计协议。
3. 复用现有运行器，小规模实测直接回答、同图同模型、同图异构模型和自动规划的表现，定位收益及其来源。
4. 只有发现可重复的可用区域后，才实现轻量策略，在执行前决定是否拆分和如何选模型。
5. 静态方案有可信基线后，再对照困难节点原样重试、换模型、局部再拆，验证增量价值。

第一轮允许单节点；节点数由输入和依赖决定。规划使用快速小模型，限制输出、调用次数及总耗时；并行必须服从真实信息依赖和并发上限。工具扩展、动态模型市场、训练复杂 RL、服务化和团队试用暂不扩张。

## 当前证据能说明什么

- [PR #49](https://github.com/AEALab/RefractRouter/pull/49) 已验证快速规划、真实并行及有界再拆的执行路径；截至 2026-09-10 本次检视时仍待合并，不能称为已在 main 发布。
- [快速 DAG 报告](https://github.com/AEALab/RefractRouter/blob/0647e66/reports/fast-dynamic-dag/README.md)：舞台排程自动路线 30.20 秒、4.88585 AFP；直接补测 26.23 秒、2.88835 AFP。均包含最终评审，跨修复批次且单次观测，不能当作稳定的因果效应或 Pareto 证明。
- [#39/#40 结项评估](https://github.com/AEALab/RefractRouter/blob/afdff7d/reports/dag-decomposition/joint-39-40-v1-analysis/结项评估.md)：历史冻结自动条件没有进入节点执行，[#40](https://github.com/AEALab/RefractRouter/issues/40) 仍欠 35 份真人计划复核。新 PR 的执行验证不能替代这些历史验收。
- [#22](https://github.com/AEALab/RefractRouter/issues/22) 的局部贪心 node-oracle 不等于全局最优上界；不再把它必须高出固定分数作为新研究的唯一入口。

## 实验必须遵守的口径

- **质量**：最终交付的事实、约束、完整性和决策依据达标；结构合法、格式正确、模型高分都不足以单独判通过。失败、拒答、未路由、缺失评审均保留在总分母中。
- **时间**：请求进入到最终交付或明确终止的实测墙钟时间；覆盖规划、排队、执行、汇总、交付所需验证及恢复。规划就绪时间和节点耗时另报，不能相加代替并行总时间。
- **AFP**：用户这次交付所需的全部调用费用，含失败和有界恢复。独立研究评审、离线画像/搜索另列；如果评审在交付前把关，就计入线上费用和时间。未知费用不能记零。
- **首次与复用**：分别报告首次建画像/计划的投入、冷启动及已复用场景，给出明确复用次数和摊销假设。
- **统计**：先冻结任务、模型、版本、并发、输出容量、恢复和停止规则；配对重复、交错运行、按任务及来源分组报告不确定性。小样本仅定位信号，不宣称高可靠 SLA 或可靠 p95。
- **前沿**：事后测出有限候选的经验前沿是诊断工具；产品必须在不知道测试答案时作出选择。未覆盖全部方案时不声称全局最优。

## 旧 backlog 处置

| Issue | 当前处理 | 原因与恢复条件 |
|---|---|---|
| [#1](https://github.com/AEALab/RefractRouter/issues/1) | 转为 v0.1 历史研究索引 | 当前研究入口迁到本 Issue，原协议保留 |
| [#5](https://github.com/AEALab/RefractRouter/issues/5)、[#6](https://github.com/AEALab/RefractRouter/issues/6) | 暂缓原 10/20-task 大批量实验 | 旧质量增益目标与新问题不一致；新协议有信号后重新设计规模 |
| [#7](https://github.com/AEALab/RefractRouter/issues/7) | 暂缓旧 final 样本抽检 | 所依赖的 final 未执行；新任务的独立质量核验仍必须做 |
| [#8](https://github.com/AEALab/RefractRouter/issues/8) | 暂缓旧最终 Go/No-Go | 没有最终实验和抽检，不能发布为已完成；可做零调用历史状态归档 |
| [#22](https://github.com/AEALab/RefractRouter/issues/22) | 暂缓付费补齐旧三模型矩阵 | 复用账本、上游冻结和组合验证；取消其对新路线的固定分差前置要求 |
| [#36](https://github.com/AEALab/RefractRouter/issues/36) | 暂缓原付费续跑，保留账单未知项核查 | 沉没投入不构成必须继续理由；未知用量不可写零 |
| [#40](https://github.com/AEALab/RefractRouter/issues/40) | 限定为历史验收待复核 | 35 份真人计划复核尚未完成；新的 Pareto 研究另立协议 |
| [#41](https://github.com/AEALab/RefractRouter/issues/41) | 按用户要求继续暂缓 | 第一轮先回答研究问题，不推进团队试用与集中服务 |

本轮整理不关闭任何未达原验收条件的旧 Issue。已关闭的 [#32](https://github.com/AEALab/RefractRouter/issues/32)、[#38](https://github.com/AEALab/RefractRouter/issues/38)、[#39](https://github.com/AEALab/RefractRouter/issues/39)、[#42](https://github.com/AEALab/RefractRouter/issues/42) 保持状态，结论限于其原冻结范围。

## 阶段决策与完成条件

- [ ] 相关工作对照明确一条可检验假设；若只剩已有方法换接口，明确定位为复现/应用研究。
- [ ] 质量、材料、指标、调用包络和停止规则冻结后，才开始正式新批次。
- [ ] 小规模比较发布完整正负结果。若 DAG 持续被简单基线支配，优先收窄适用任务或保留直接路线，不扩张算法和样本。
- [ ] 轻量策略在新留出任务上达到预先约定的质量与效率标准，或发布有证据的无收益结论。
- [ ] 动态再拆给出相对静态及简单恢复的增量结论，或明确为何不值得启用。

具体质量阈值、非劣容忍度、最小有用改进、样本数和调用额度在子协议中校准并冻结；本路线图不凭空承诺成功率或节省比例。

## 子任务顺序

- [ ] [#51](https://github.com/AEALab/RefractRouter/issues/51) [P0] 复核相关工作，确定 GAP1 的可检验贡献与公平对照
- [ ] [#52](https://github.com/AEALab/RefractRouter/issues/52) [P0] 冻结三类任务的质量门槛、独立材料与评审协议
- [ ] [#53](https://github.com/AEALab/RefractRouter/issues/53) [P1] 建立端到端时间与 AFP 账本，验证直接回答与 DAG 的经验前沿
- [ ] [#54](https://github.com/AEALab/RefractRouter/issues/54) [P2] 实现轻量决策：何时直接回答、何时拆 DAG、节点如何选模
- [ ] [#55](https://github.com/AEALab/RefractRouter/issues/55) [P3] 验证困难节点再拆相对重试和换模型的时间与 AFP 价值

相关工作与质量协议可同时准备；随后依次进入小规模前沿验证、轻量在线选择、动态再拆对照。

## 相关工作提醒

[DAAO](https://arxiv.org/abs/2509.11079) 与
[FlowCompile](https://arxiv.org/abs/2605.13647) 已覆盖输入相关工作流、异构配置或工作流权衡集合的部分问题。
因此，当前把上述问题作为待验证的贡献假设；具体区别与复现要求在
[相关工作 Issue](https://github.com/AEALab/RefractRouter/issues/51) 中核对。

定义与例子见 [Pareto 解与路由评估](10-Pareto解与路由评估)。
