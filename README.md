<div align="center">

<img src="docs/vericae/images/vericae-logo.svg" alt="VeriCAE — finite-element mesh and verification mark" width="96" height="96">

# VeriCAE

**An Agentic Research Framework for CAE**

*Turning CAE into a virtual laboratory for AI-driven scientific discovery.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/hero-principles/hero-principles-en-dark.svg#github">
  <img src="docs/vericae/images/hero-principles/hero-principles-en-light.svg#github" width="744" alt="Goal-Driven: Human-defined objectives. Agent-Led: Multi-agent investigation. Verifiable: Independently verified findings.">
</picture>

**English** · [简体中文](docs/readme/README_CN.md) · [日本語](docs/readme/README_JA.md) · [Deutsch](docs/readme/README_DE.md) · [Français](docs/readme/README_FR.md)

[![Project — Research Software](https://img.shields.io/badge/Project-Research%20Software-386597)](product/vericae/vericae-research/README.md)
[![Workflow — Goal-Driven](https://img.shields.io/badge/Workflow-Goal--Driven-237468)](docs/ENGINE.md#research-decisions)
[![Runtime — Codex Native](https://img.shields.io/badge/Runtime-Codex%20Native-70599C)](docs/ENGINE.md#connection-and-recovery)
[![Interface — MCP](https://img.shields.io/badge/Interface-MCP-286E86)](product/vericae/vericae-research/references/mcp-runtime-verification.md)
<br>
[![Release — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/VeriCAE/releases/tag/v1.0.0)
[![License — Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-96536E)](LICENSE)
[![Execution — AbqJobPilot](https://img.shields.io/badge/Execution-AbqJobPilot-97562F)](https://github.com/BrunelXian/AbqJobPilot)
[![Solver — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/vericae/INT-001.md "Historical Abaqus axial-bar verification")

[Download release](https://github.com/BrunelXian/VeriCAE/releases/latest) · [Documentation index](docs/README.md) · [Explore source code](product/vericae/)

</div>

<br>

## 1. What is VeriCAE?

VeriCAE is an open-source agentic research framework designed to transform CAE from a human-operated simulation tool into a virtual laboratory for AI agents.

The framework is **Goal-Driven** and **Agent-Led**: researchers define scientific objectives rather than prescribing every simulation step, while a coordinated team of AI agents formulates hypotheses, designs numerical experiments, evaluates evidence and determines what to investigate next.

At the engineering foundation of VeriCAE is **Verified-Model-First**: scientific exploration is grounded in baseline models qualified for the research question. To make scientific findings **Verifiable**, conclusions are supported by traceable evidence and subject to independent verification.

### What can you investigate?

<a href="./docs/vericae/images/01-applications/01-applications-en-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-en-light.svg" alt="Four VeriCAE research directions: scientific discovery, inverse identification, design and process optimisation, and sequential decision-making."></a>
<a href="./docs/vericae/images/01-applications/01-applications-en-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-en-dark.svg" alt="Four VeriCAE research directions: scientific discovery, inverse identification, design and process optimisation, and sequential decision-making."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: VeriCAE research directions
- Card 01: Scientific Discovery. Why? Example: Agent-led discovery of physical laws and counterexamples. A question mark highlights the force–displacement curve that peaks and turns downward.
- Card 02: Inverse Identification. What is it? Example: Small-punch constitutive calibration. Test observations and a model curve share the force–travel axes.
- Card 03: Design & Process Optimisation. Which is better? Example: Structural & manufacturing optimisation. Truss layouts A, B and C share a span and loading, with B marked for comparison.
- Card 04: Sequential Decision-Making. What to do next? Example: Laser deposition scan-path learning. The agent sends an action to the CAE environment and receives physical feedback.
-->

*Illustrative research directions. [See current verification scope](docs/COMPATIBILITY.md#what-has-been-verified).*

<br>

## 2. How does VeriCAE work?

VeriCAE organises a persistent team of AI agents around a human-defined research objective. The team explores hypotheses, designs numerical experiments, examines physical evidence and adapts its research strategy through successive iterations.

<a href="./docs/vericae/images/02-architecture/02-architecture-en-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-en-light.svg" alt="A researcher defines the objective. Main coordinates three specialist agents, synthesises findings and continues or refines the investigation, with milestone review by the researcher and numerical experiments through AbqJobPilot and Abaqus."></a>
<a href="./docs/vericae/images/02-architecture/02-architecture-en-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-en-dark.svg" alt="A researcher defines the objective. Main coordinates three specialist agents, synthesises findings and continues or refines the investigation, with milestone review by the researcher and numerical experiments through AbqJobPilot and Abaqus."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Inside the virtual laboratory
- Researcher → Main Agent: human-defined objective; question, scope and constraints.
- Research team: persistent multi-agent collaboration. Main exchanges bounded tasks and returned findings with each specialist. CAE Agent produces simulation-ready models, Results Agent produces scientific observations, and Independent Validation Agent provides an independent assessment.
- Autonomous research: Main Agent → Research findings (Synthesise). Research findings → Main Agent (Continue / Refine) within the agreed Research Contract. Findings include evidence and the next decision.
- Human oversight: Research findings → Researcher (Milestone review), shown by a purple dashed arrow.
- Computational execution: CAE Agent → AbqJobPilot (Model inputs); AbqJobPilot ↔ Abaqus (numerical experiments); AbqJobPilot → Results Agent (Execution evidence).
- Scope / Boundary note: Model inputs and Execution evidence show the conceptual flow of research artefacts. AbqJobPilot manages authorisation, jobs and execution evidence. Abaqus performs the numerical calculations.
- In v1.0.0, MCP submission and evidence access are mediated by Main.
-->

### Three Research Skills

- **Initiate CAE Research** — Define the research question, objectives, constraints and acceptance criteria.
- **Conduct CAE Research** — Coordinate specialist agents, investigate hypotheses, evaluate evidence and refine research strategies.
- **Set Up Research Environment** — Inspect and verify the computational environment required for the investigation.

### Research Intelligence & Execution Infrastructure

VeriCAE separates scientific reasoning from computational execution.

- **VeriCAE** — Coordinates the research team, manages scientific objectives, evaluates evidence and guides research decisions.
- [**AbqJobPilot**](https://github.com/BrunelXian/AbqJobPilot) — Manages authorised solver execution, simulation jobs and traceable execution evidence.

The two systems communicate through MCP. The current implementation uses native Codex conversations for multi-agent collaboration.

[Technical Architecture](docs/ENGINE.md) · [Engineering Case Study](docs/vericae/ENGINEERING-CASE-STUDY.md) · [Verification Status](docs/COMPATIBILITY.md)

<details>
<summary><strong>Repository Structure</strong></summary>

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

</details>

<br>

## 3. Installation

VeriCAE currently runs on Codex Desktop and requires an existing Abaqus installation for numerical experiments.

### Install VeriCAE

Download VeriCAE from the [latest release](https://github.com/BrunelXian/VeriCAE/releases/latest).

Open Codex and paste the following prompt:

```text
Install VeriCAE from the downloaded release package.

GitHub repository:
https://github.com/BrunelXian/VeriCAE

Follow the official installation instructions and verify that all three research skills are available.
```

### Connect to Abaqus

Download [AbqJobPilot for Windows x64](https://github.com/BrunelXian/AbqJobPilot/releases/latest) and configure your existing Abaqus installation.

Use **Set Up Research Environment** to verify the computational environment.

### Start your first study

Simply tell Codex what you want to investigate. For example, *"Use VeriCAE to investigate how notch geometry affects the stiffness of a cantilever beam."*

[Installation Guide](docs/INSTALL.md) · [Compatibility & Requirements](docs/COMPATIBILITY.md)

<br>

## 4. Development Roadmap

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

[Research Agenda](docs/vericae/RESEARCH-AGENDA.md) · [Q&A](docs/vericae/QA.md) · [Integration & Compatibility](docs/COMPATIBILITY.md)

<br>

## 5. Developers & Contributors

<p align="center">
  <a href="https://github.com/BrunelXian"><img src="docs/vericae/images/team-profiles.svg#founder" width="48%" alt="@BrunelXian — Founder, System Architect &amp; Maintainer, Brunel University of London"></a>
  <a href="https://www.brunel.ac.uk/people/bin-wang"><img src="docs/vericae/images/team-profiles.svg#academic-guidance" width="48%" alt="Dr Bin Wang — Academic Guidance &amp; Research Advice, Brunel University of London"></a>
</p>

### Join the project

VeriCAE welcomes researchers, engineers and developers interested in advancing agent-led, verifiable computational research.

You are welcome to:

- Contribute to the development of VeriCAE and its CAE integrations.
- Share research applications, case studies and experimental workflows.
- Contribute numerical models, reproducible benchmarks and validation methods.
- Explore new scientific questions and collaborative research opportunities.
- Share feedback, suggestions and ideas for future development.

Whether you are developing new capabilities, conducting scientific research or simply sharing your experience, your contribution is welcome.

Feel free to [open an issue](https://github.com/BrunelXian/VeriCAE/issues) or [submit a pull request](https://github.com/BrunelXian/VeriCAE/pulls).

VeriCAE is licensed under [Apache-2.0](LICENSE); the companion AbqJobPilot project uses MIT.
