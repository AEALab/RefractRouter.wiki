# RefractRouter 使用文档与研究档案

> 2026-09-13：[项目进度与讨论报告](13-2026-09-13-项目进度与讨论报告)已更新。PR #59、#70 已合并，核心 0.6.1 / 插件 0.17.0。
> 应用能力已推进；六题开发对照仍未证明时间—AFP 收益，#52/#53 继续开放。

首次使用项目，请从安装与启动指南开始。历史文献、讨论与评估资料保留在下方。

## 安装与使用

- **[安装与启动指南](安装与启动指南)**：从环境准备、构建安装包，到 DSH 插件、模型配置、网页启动和真实任务。
- [Provider 与模型配置](Provider与模型配置)：用户声明可用 providers 与 models，支持 OpenAI Responses 推理接口，Ark Agent Plan 为可选项；历史版本说明保留；当前配置能力请参阅[仓库指南](https://github.com/AEALab/RefractRouter/blob/main/docs/provider-configuration.md)。
- [项目 README](https://github.com/AEALab/RefractRouter/blob/main/README.md)：功能与当前使用入口。
- [应用交付与团队试用](https://github.com/AEALab/RefractRouter/issues/41)：后续开发与成员试用进展。

当前版本由 DSH 按请求启动本机 RefractRouter Python 核心，无需额外启动 Router HTTP 服务。

## 研究主线

- **[2026-09-13 项目进度与讨论报告](13-2026-09-13-项目进度与讨论报告)**：代码、实验、PR、Issue、Wiki 变化及今日待讨论事项。

**当前目标：成果质量达标后，寻找用户等待时间与 AFP 消耗的 Pareto 解。**
第一轮聚焦材料分析、规则核对、多部分决策。

- [当前研究路线与 Issue 排期](11-质量约束下的时间与AFP-Pareto研究路线)
- [GitHub 研究主线](https://github.com/AEALab/RefractRouter/issues/50)
- [质量门槛、时间与 AFP 的准确口径](10-Pareto解与路由评估)

以下旧文献和讨论保留为研究档案；历史计划的实验规模与验收门槛不自动沿用于当前路线。

### 文献基础与研究定位

- [Related Work 与空白点分析](01-related-work与空白点分析)
- [文献笔记](02-文献笔记)

### 概念厘清与研究讨论

- [讨论纪要与概念厘清](03-讨论纪要-概念厘清)
- [研究讨论辩论档案](04-研究讨论辩论档案)

### 原型规划与评估

- [后续行动计划](05-后续行动计划)
- [LLM 路由 POC 与研究思路](07-LLM路由POC与研究思路)
- [Pareto 解与路由评估](10-Pareto解与路由评估)

### 会议纪要与决策记录

- [模型路由与任务拆解会议纪要](08-模型路由与任务拆解会议纪要)
- [分布式企业智能体平台会议纪要](09-2026-09-04-分布式企业智能体平台会议纪要)
