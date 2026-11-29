<div align="center">

<img src="docs/vericae/images/vericae-logo.svg" alt="VeriCAE 标志：有限元网格与验证标记" width="96" height="96">

# VeriCAE

**面向 CAE 的智能体科研框架**

*让 CAE 成为 AI 驱动科学发现的虚拟实验室。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/hero-principles/hero-principles-en-dark.svg#github">
  <img src="docs/vericae/images/hero-principles/hero-principles-en-light.svg#github" width="744" alt="目标驱动：由人设定研究目标。智能体主导：多个智能体协同研究。可验证：研究结论接受独立验证。">
</picture>

[English](README.md) · **简体中文** · [日本語](README_JA.md) · [Deutsch](README_DE.md) · [Français](README_FR.md)

[![项目 — 科研软件](https://img.shields.io/badge/Project-Research%20Software-386597)](product/vericae/vericae-research/README.md)
[![工作流 — 目标驱动](https://img.shields.io/badge/Workflow-Goal--Driven-237468)](ENGINE.md#research-decisions)
[![运行环境 — Codex 原生](https://img.shields.io/badge/Runtime-Codex%20Native-70599C)](ENGINE.md#connection-and-recovery)
[![接口 — MCP](https://img.shields.io/badge/Interface-MCP-286E86)](product/vericae/vericae-research/references/mcp-runtime-verification.md)
<br>
[![发行版本 — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0)
[![许可证 — Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-96536E)](LICENSE)
[![执行平台 — AbqJobPilot](https://img.shields.io/badge/Execution-AbqJobPilot-97562F)](https://github.com/BrunelXian/AbqJobPilot)
[![求解器 — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/vericae/INT-001.md "Abaqus 轴向受力杆历史验证案例")

[下载发行包](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0) · [文档索引](docs/README.md) · [浏览源码](product/vericae/)

</div>

<br>

## 1. VeriCAE 是什么？

VeriCAE 是一个开源智能体科研框架，旨在将 CAE 从由人操作的仿真工具转变为 AI 智能体开展研究的虚拟实验室。

研究者设定科学目标，无需逐步指定仿真流程。多个 AI 智能体协同提出假设、设计数值实验、评估证据，并决定下一步研究什么。

VeriCAE 的工程基础是 **Verified-Model-First**。开展科学探索之前，先验证基准模型是否适用于当前研究问题。研究结论以可追溯的证据为依据，并接受独立验证。

### 可以研究哪些问题？

<a href="./docs/vericae/images/01-applications/01-applications-zh-CN-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-zh-CN-light.svg" alt="VeriCAE 的四个研究方向：科学发现、参数反演、设计与工艺优化，以及序贯决策。"></a>
<a href="./docs/vericae/images/01-applications/01-applications-zh-CN-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-zh-CN-dark.svg" alt="VeriCAE 的四个研究方向：科学发现、参数反演、设计与工艺优化，以及序贯决策。"></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: VeriCAE research directions
- Card 01: Scientific Discovery. Why? Example: Agent-led discovery of physical laws and counterexamples. A question mark highlights the force–displacement curve that peaks and turns downward.
- Card 02: Inverse Identification. What is it? Example: Small-punch constitutive calibration. Test observations and a model curve share the force–travel axes.
- Card 03: Design & Process Optimisation. Which is better? Example: Structural & manufacturing optimisation. Truss layouts A, B and C share a span and loading, with B marked for comparison.
- Card 04: Sequential Decision-Making. What to do next? Example: Laser deposition scan-path learning. The agent sends an action to the CAE environment and receives physical feedback.
-->

*以上为研究方向示例。[查看当前验证范围](docs/COMPATIBILITY.md#what-has-been-verified)。*

<br>

## 2. VeriCAE 如何工作？

VeriCAE 围绕研究者设定的目标，组织一支持续协作的 AI 智能体团队。团队探究假设、设计数值实验、审视物理证据，并在多轮迭代中调整研究策略。

<a href="./docs/vericae/images/02-architecture/02-architecture-zh-CN-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-zh-CN-light.svg" alt="研究者设定目标并进行阶段性评审。Main Agent 协调三个专业智能体，综合研究结果，再决定继续研究或调整方向。数值实验通过 AbqJobPilot 和 Abaqus 进行。"></a>
<a href="./docs/vericae/images/02-architecture/02-architecture-zh-CN-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-zh-CN-dark.svg" alt="研究者设定目标并进行阶段性评审。Main Agent 协调三个专业智能体，综合研究结果，再决定继续研究或调整方向。数值实验通过 AbqJobPilot 和 Abaqus 进行。"></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Inside the virtual laboratory
- Researcher → Main Agent: human-defined objective; question, scope and constraints.
- Research team: persistent multi-agent collaboration. Main exchanges bounded tasks and returned findings with each specialist. CAE Agent produces simulation-ready models, Results Agent produces scientific observations, and Independent Validation Agent provides an independent assessment.
- Autonomous research: Main Agent → Research findings (Synthesise). Research findings → Main Agent (Continue / Refine) within the agreed Research Contract. Findings include evidence and the next decision.
- Human oversight: Research findings → Researcher (Milestone review), shown by a purple dashed arrow.
- Computational execution: CAE Agent → AbqJobPilot (Model inputs); AbqJobPilot ↔ Abaqus (numerical experiments); AbqJobPilot → Results Agent (Execution evidence).
- Scope / Boundary note: Model inputs and Execution evidence show the conceptual flow of research artefacts. AbqJobPilot manages authorisation, jobs and execution evidence. Abaqus performs the numerical calculations.
- In v1.0.0, MCP submission and evidence access are mediated by Main.
-->

### 三项科研技能

- **Initiate CAE Research** — 定义研究问题、目标、约束和验收标准。
- **Conduct CAE Research** — 协调专业智能体，探究假设、评估证据并改进研究策略。
- **Set Up Research Environment** — 检查并验证研究所需的计算环境。

### 科学研究与计算执行

VeriCAE 将科学推理与计算执行分开处理。

- **VeriCAE** — 协调科研团队，管理科学目标，评估证据并指导研究决策。
- [**AbqJobPilot**](https://github.com/BrunelXian/AbqJobPilot) — 管理经授权的求解器执行、仿真作业和可追溯的执行证据。

两个系统通过 MCP 通信。当前实现使用 Codex 原生对话开展多智能体协作。

[技术架构](ENGINE.md) · [工程案例](docs/vericae/ENGINEERING-CASE-STUDY.md) · [验证状态](docs/COMPATIBILITY.md)

<details>
<summary><strong>仓库结构</strong></summary>

```text
product/vericae/
├── .agents/plugins/marketplace.json      插件市场目录
├── vericae-research/                     Codex 原生科研插件
│   ├── skills/                           立项、开展研究和环境设置技能
│   ├── native-agents/                    专业智能体定义
│   ├── references/                       科研与协作协议
│   └── templates/research-project/       科研工作区模板
├── developer/                            开发者工作区检查工具
└── release/                              发行包构建工具及测试
```

</details>

<br>

## 3. 安装

VeriCAE 当前运行于 Codex Desktop。开展数值实验需要已安装的 Abaqus。

### 安装 VeriCAE

从[最新发行版](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/latest)下载 VeriCAE。

打开 Codex，粘贴以下提示词：

```text
从已下载的发行包安装 VeriCAE。

GitHub 仓库：
https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator

请按官方安装说明操作，并验证三项科研技能均可用。
```

### 连接 Abaqus

下载[适用于 Windows x64 的 AbqJobPilot](https://github.com/BrunelXian/AbqJobPilot/releases/latest)，并配置本机已安装的 Abaqus。

使用 **Set Up Research Environment** 验证计算环境。

### 开始第一项研究

直接告诉 Codex 你想研究什么。例如：*“使用 VeriCAE 研究缺口几何形状如何影响悬臂梁的刚度。”*

[安装指南](docs/INSTALL.md) · [兼容性与环境要求](docs/COMPATIBILITY.md)

<br>

## 4. 开发路线图

VeriCAE 的目标是减少目标驱动的 CAE 研究对单一智能体宿主或仿真平台的依赖，持续提升研究的自主性、可复现性和独立验证能力。

<a href="./docs/vericae/images/03-roadmap/03-roadmap-zh-CN-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-zh-CN-light.svg" alt="VeriCAE 连接智能体宿主与 CAE 求解器。现有路径从 OpenAI Codex 经 VeriCAE 和 AbqJobPilot 通向 Abaqus；ANSYS 和 COMSOL Multiphysics 已列入规划。"></a>
<a href="./docs/vericae/images/03-roadmap/03-roadmap-zh-CN-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-zh-CN-dark.svg" alt="VeriCAE 连接智能体宿主与 CAE 求解器。现有路径从 OpenAI Codex 经 VeriCAE 和 AbqJobPilot 通向 Abaqus；ANSYS 和 COMSOL Multiphysics 已列入规划。"></a>

<!-- AGENT-READABLE DIAGRAM SUMMARY: The road ahead
- Layer / Section 1: Agent hosts & harnesses. OpenAI Codex (Supported), DeepSeek Harness (In Development), Claude Code (Planned), Grok Build (Planned), Google Antigravity (In Development).
- Layer / Section 2: Research orchestration. VeriCAE (Released). Verifiable Goal-Driven CAE research. Hypotheses · evidence · independent review.
- Layer / Section 3: Execution platforms. AbqJobPilot (Released), AnsJobPilot (Planned), COMSOL MCP Agent (Planned). Each is labeled "MCP execution platform".
- Layer / Section 4: CAE solvers. Abaqus (Integration Available), Ansys (Planned), COMSOL Multiphysics (Planned).
- Key relationships: All five hosts point to VeriCAE. The solid existing route is OpenAI Codex → VeriCAE → AbqJobPilot → Abaqus. The four other host links are dashed roadmap links, as are VeriCAE → AnsJobPilot → Ansys and VeriCAE → COMSOL MCP Agent → COMSOL Multiphysics.
- Scope / Boundary note: Integration maturity uses Available, In development, and Planned. The diagram ends at CAE solvers. No separate boundary statement is shown.
-->

### 科研项目

计算力学与先进制造领域正在开展的研究为 VeriCAE 的开发提供了方向。

| 项目 | 研究方向 | VeriCAE 的作用 |
| --- | --- | --- |
| [**RL-LAM-ScanOpt**](https://github.com/BrunelXian/RL-LAM-ScanOpt) | 面向激光增材制造优化的强化学习 | 为强化学习提供 CAE 仿真环境，为智能体主导的科学发现提供虚拟实验室。 |
| [**SP-InvOpt**](https://github.com/SHUAIXSYU/SMALL-PUNCH) | 小冲杆试验与材料参数反演 | 开展目标驱动的参数反演、自适应数值实验和独立科学验证。 |

*这些项目为 VeriCAE 的持续开发和预期科研应用提供参考。*

[科研议程](docs/vericae/RESEARCH-AGENDA.md) · [问答](docs/vericae/QA.md) · [集成与兼容性](docs/COMPATIBILITY.md)

<br>

## 5. 开发者与贡献者

<p align="center">
  <a href="https://github.com/BrunelXian"><img src="docs/vericae/images/team-profiles.svg#founder" width="48%" alt="@BrunelXian — 创始人、系统架构师及维护者，伦敦布鲁内尔大学"></a>
  <a href="https://www.brunel.ac.uk/people/bin-wang"><img src="docs/vericae/images/team-profiles.svg#academic-guidance" width="48%" alt="Dr Bin Wang — 学术指导与科研建议，伦敦布鲁内尔大学"></a>
</p>

### 参与项目

欢迎科研人员、工程师和开发者参与 VeriCAE，共同推动由智能体主导、可验证的计算研究。

你可以：

- 参与 VeriCAE 及其 CAE 集成功能的开发。
- 分享科研应用、案例研究和实验流程。
- 贡献数值模型、可复现的基准算例和验证方法。
- 探索新的科学问题与科研合作机会。
- 提出反馈、建议及对后续开发的想法。

无论是开发新功能、开展科研，还是分享实践经验，我们都欢迎你的参与。

欢迎[提出 Issue](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/issues) 或[提交 Pull Request](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/pulls)。

VeriCAE 采用 [Apache-2.0](LICENSE) 许可证，配套项目 AbqJobPilot 采用 MIT 许可证。
