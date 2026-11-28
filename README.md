<div align="center">

<img src="docs/vericae/images/vericae-logo.svg" alt="VeriCAE — finite-element mesh and verification mark" width="96" height="96">

# VeriCAE

**An Agentic Research Framework for CAE**

*Turning CAE into a virtual laboratory for AI-driven scientific discovery.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/hero-principles/hero-principles-en-dark.svg#github">
  <img src="docs/vericae/images/hero-principles/hero-principles-en-light.svg#github" width="744" alt="Goal-Driven: Human-defined objectives. Agent-Led: Multi-agent investigation. Verifiable: Independently verified findings.">
</picture>

**English** · [简体中文](README_CN.md)

[![Project — Research Software](https://img.shields.io/badge/Project-Research%20Software-386597)](product/vericae/vericae-research/README.md)
[![Workflow — Goal-Driven](https://img.shields.io/badge/Workflow-Goal--Driven-237468)](ENGINE.md#research-decisions)
[![Runtime — Codex Native](https://img.shields.io/badge/Runtime-Codex%20Native-70599C)](ENGINE.md#connection-and-recovery)
[![Interface — MCP](https://img.shields.io/badge/Interface-MCP-286E86)](product/vericae/vericae-research/references/mcp-runtime-verification.md)
<br>
[![Release — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0)
[![License — Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-96536E)](LICENSE)
[![Execution — AbqJobPilot](https://img.shields.io/badge/Execution-AbqJobPilot-97562F)](https://github.com/BrunelXian/AbqJobPilot)
[![Solver — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/vericae/INT-001.md "Historical Abaqus axial-bar verification")

[Download release](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0) · [Documentation index](docs/README.md) · [Explore source code](product/vericae/)

</div>

## 1. What is VeriCAE?

VeriCAE is an open-source agentic research framework designed to transform CAE from a human-operated simulation tool into a virtual laboratory for AI agents.

Instead of prescribing every simulation step, researchers define scientific objectives. A coordinated team of AI agents formulates hypotheses, designs numerical experiments, evaluates evidence and determines what to investigate next.

At the engineering foundation of VeriCAE is **Verified-Model-First**: scientific exploration is grounded in baseline models qualified for the research question. Scientific findings are supported by traceable evidence and subject to independent verification.

### What can you investigate?

<a href="./docs/vericae/images/01-applications/01-applications-en-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-en-light.svg" alt="Beyond numerical simulation: four research directions in one virtual laboratory — scientific discovery, inverse identification, design and process optimisation, and sequential decision-making."></a>
<a href="./docs/vericae/images/01-applications/01-applications-en-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-en-dark.svg" alt="Beyond numerical simulation: four research directions in one virtual laboratory — scientific discovery, inverse identification, design and process optimisation, and sequential decision-making."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Beyond numerical simulation
- Subtitle: One virtual laboratory, different scientific questions.
- Card 01: Scientific Discovery. Why? Example: Agent-led discovery of physical laws and counterexamples. A question mark highlights the force–displacement curve that peaks and turns downward.
- Card 02: Inverse Identification. What is it? Example: Small-punch constitutive calibration. Test observations and a model curve share the force–travel axes.
- Card 03: Design & Process Optimisation. Which is better? Example: Structural & manufacturing optimisation. Truss layouts A, B and C share a span and loading, with B marked for comparison.
- Card 04: Sequential Decision-Making. What to do next? Example: Laser deposition scan-path learning. The agent sends an action to the CAE environment and receives physical feedback.
-->

*Illustrative research directions. [See current verification scope](docs/COMPATIBILITY.md#what-has-been-verified).*

## 2. How does VeriCAE work?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/research-workflow-dark.svg">
  <img src="docs/vericae/images/research-workflow-light.svg" alt="VeriCAE research workflow: define a research goal; Main coordinates CAE, Results and Independent Validation; scoped MCP connects the research layer to AbqJobPilot; returned evidence informs research findings and the next decision." width="100%">
</picture>

### The three research skills

1. **Initiate CAE Research** — Frame the question, agree on the scope and acceptance criteria, and create a Research Contract and Research Card.
2. **Conduct CAE Research** — Main coordinates scoped Task Cards across three specialist conversations: CAE reviews the model and physics, Results analyzes observations and provenance, and Independent Validation checks claims independently. Main synthesizes the findings and proposes the next research decision.
3. **Set Up Research Environment** — When computational tools are needed, verify the actual environment, MCP availability and service identity before dependent work proceeds.

### Two products, two responsibilities

VeriCAE is built on **Codex Native** conversations. Main is the sole writer of primary research state; contracts, cards, tasks and reports are inspectable Markdown/YAML files. No separate VeriCAE agent runtime or database is required. Role and Task Card boundaries define the research workflow, not a host-enforced security sandbox.

**[AbqJobPilot](https://github.com/BrunelXian/AbqJobPilot)** is the independent Windows execution platform. It owns authorization, job lifecycles and execution evidence, connecting to VeriCAE through MCP. A research agreement does not authorize a solver run.

*The architecture diagram illustrates the intended research workflow, not a completed end-to-end live solver run.*

The historical axial-bar verification demonstrates numerical agreement and independent review; a newly initiated real Abaqus solve-and-extract loop remains unqualified end to end. [Technical architecture](ENGINE.md) · [Engineering case study](docs/vericae/ENGINEERING-CASE-STUDY.md) · [Verification status](docs/COMPATIBILITY.md)

### Repository Structure

```text
product/vericae/
├── .agents/plugins/marketplace.json      Marketplace catalog
├── vericae-research/                     Codex Native research plugin
│   ├── skills/                           Initiate, Conduct and Setup skills
│   ├── native-agents/                    Specialist agent definitions
│   ├── references/                       Research and collaboration protocols
│   └── templates/research-project/       Research workspace templates
├── developer/                            Workspace checker for developers
└── release/                              Package builder and release tests
```

## 3. Installation

**VeriCAE 1.0.0** requires a Codex installation with local plugin marketplace support. Abaqus is not required for research planning or offline model review.

1. Download [VeriCAE-1.0.0.zip](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/download/v1.0.0/VeriCAE-1.0.0.zip), verify the [SHA-256](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/download/v1.0.0/VeriCAE-1.0.0.zip.sha256) and extract it to a permanent folder.
2. Open PowerShell in the directory containing the extracted `VeriCAE-1.0.0` folder and register the local marketplace:

```powershell
codex plugin marketplace add ./VeriCAE-1.0.0
codex plugin add vericae-research --marketplace vericae-public --json
codex plugin list --marketplace vericae-public --json
```

3. Open your research workspace in Codex Desktop. Verify that the three VeriCAE skills are available at version 1.0.0, then use **Initiate CAE Research** to begin.

For example, ask: *"Plan a cantilever tip-displacement study. Identify the reference model and acceptance criteria, and show me the Research Card before creating files."*

**Optional execution platform:** [Download AbqJobPilot 1.0.0 for Windows x64](https://github.com/BrunelXian/AbqJobPilot/releases/download/v1.0.0/AbqJobPilot-1.0.0-Windows-x64-Setup.exe). The installer is unsigned. Use your own licensed Abaqus installation and configure it in AbqJobPilot Settings; real execution requires a separately authorized, supported environment.

[Full installation instructions](docs/INSTALL.md) · [Compatibility and requirements](docs/COMPATIBILITY.md) · [Offline numerical replay — no Abaqus required](docs/vericae/demo/README.md)

## 4. Development & Contributors

<p align="center">
  <a href="https://github.com/BrunelXian">
    <img src="https://avatars.githubusercontent.com/u/43325767?v=4&amp;s=120" width="72" height="72" alt="BrunelXian"><br>
    <strong>@BrunelXian</strong>
  </a><br>
  VeriCAE founder, system architect and maintainer
</p>

ChatGPT and Codex assist development. The maintainer sets the research direction and reviews changes for acceptance.

Contributions, independent reproductions and research collaborations are welcome. VeriCAE is licensed under [Apache-2.0](LICENSE); the companion AbqJobPilot project uses MIT.

## 5. Roadmap

VeriCAE aims to make goal-driven CAE research less dependent on any single agent host or simulation platform, while continuously improving research autonomy, reproducibility and independent verification.

<a href="./docs/vericae/images/03-roadmap/03-roadmap-en-light-web.svg#gh-light-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-en-light-web.svg" alt="VeriCAE connects agent hosts to CAE solvers. The existing route runs from OpenAI Codex through VeriCAE and AbqJobPilot to Abaqus, with Ansys and COMSOL Multiphysics on the roadmap."></a>
<a href="./docs/vericae/images/03-roadmap/03-roadmap-en-dark-web.svg#gh-dark-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-en-dark-web.svg" alt="VeriCAE connects agent hosts to CAE solvers. The existing route runs from OpenAI Codex through VeriCAE and AbqJobPilot to Abaqus, with Ansys and COMSOL Multiphysics on the roadmap."></a>

<!-- AGENT-READABLE DIAGRAM SUMMARY: The road ahead
- Layer / Section 1: Agent hosts & harnesses. OpenAI Codex (Supported), DeepSeek Harness (In Development), Claude Code (Planned), Grok Build (Planned), Google Antigravity (In Development).
- Layer / Section 2: Research orchestration. VeriCAE (Released). Verifiable Goal-Driven CAE research. Hypotheses · evidence · independent review.
- Layer / Section 3: Execution platforms. AbqJobPilot (Released), AnsJobPilot (Planned), COMSOL MCP Agent (Planned). Each is labeled "MCP execution platform".
- Layer / Section 4: CAE solvers. Abaqus (Integration Available), Ansys (Planned), COMSOL Multiphysics (Planned).
- Key relationships: All five hosts point to VeriCAE. The solid existing route is OpenAI Codex → VeriCAE → AbqJobPilot → Abaqus. The four other host links are dashed roadmap links, as are VeriCAE → AnsJobPilot → Ansys and VeriCAE → COMSOL MCP Agent → COMSOL Multiphysics.
- Scope / Boundary note: Integration maturity uses Available, In development, and Planned. The diagram ends at CAE solvers. No separate boundary statement is shown.
-->

### Research Projects

The development of VeriCAE is informed by ongoing research in computational mechanics and advanced manufacturing.

| Project | Research Focus | Role of VeriCAE |
| --- | --- | --- |
| [**RL-LAM-ScanOpt**](https://github.com/BrunelXian/RL-LAM-ScanOpt) | Reinforcement learning for laser additive manufacturing optimisation | A CAE-backed reinforcement learning environment and a virtual laboratory for agent-led scientific discovery. |
| [**SP-InvOpt**](https://github.com/SHUAIXSYU/SMALL-PUNCH) | Small Punch Test and inverse material parameter identification | Goal-driven inverse identification, adaptive numerical experimentation and independent scientific verification. |

*These projects inform the ongoing development and intended research applications of VeriCAE.*

[Q&A](docs/vericae/RESEARCH-AGENDA.md) · [Integration & Compatibility](docs/COMPATIBILITY.md)
