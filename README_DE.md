<div align="center">

<img src="docs/vericae/images/vericae-logo.svg" alt="VeriCAE – Finite-Elemente-Netz mit Prüfzeichen" width="96" height="96">

# VeriCAE

**Ein agentenbasiertes Forschungsframework für CAE**

*CAE als virtuelles Labor für KI-gestützte wissenschaftliche Entdeckungen.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/hero-principles/hero-principles-en-dark.svg#github">
  <img src="docs/vericae/images/hero-principles/hero-principles-en-light.svg#github" width="744" alt="Zielorientiert: Der Mensch legt die Ziele fest. Agentengeleitet: Mehrere Agenten untersuchen die Fragestellung. Überprüfbar: Die Ergebnisse werden unabhängig geprüft.">
</picture>

[English](README.md) · [简体中文](README_CN.md) · [日本語](README_JA.md) · **Deutsch** · [Français](README_FR.md)

[![Projekt – Forschungssoftware](https://img.shields.io/badge/Project-Research%20Software-386597)](product/vericae/vericae-research/README.md)
[![Arbeitsweise – zielorientiert](https://img.shields.io/badge/Workflow-Goal--Driven-237468)](ENGINE.md#research-decisions)
[![Laufzeitumgebung – Codex Native](https://img.shields.io/badge/Runtime-Codex%20Native-70599C)](ENGINE.md#connection-and-recovery)
[![Schnittstelle – MCP](https://img.shields.io/badge/Interface-MCP-286E86)](product/vericae/vericae-research/references/mcp-runtime-verification.md)
<br>
[![Version – v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0)
[![Lizenz – Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-96536E)](LICENSE)
[![Ausführungsplattform – AbqJobPilot](https://img.shields.io/badge/Execution-AbqJobPilot-97562F)](https://github.com/BrunelXian/AbqJobPilot)
[![Solver – Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/vericae/INT-001.md "Frühere Verifikation eines axial belasteten Stabs mit Abaqus")

[Release herunterladen](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0) · [Dokumentationsübersicht](docs/README.md) · [Quellcode ansehen](product/vericae/)

</div>

<br>

## 1. Was ist VeriCAE?

VeriCAE ist ein quelloffenes, agentenbasiertes Forschungsframework. Es soll CAE von einem manuell bedienten Simulationswerkzeug zu einem virtuellen Labor für KI-Agenten weiterentwickeln.

Forschende legen wissenschaftliche Ziele fest, anstatt jeden Simulationsschritt vorzugeben. Ein Team von KI-Agenten formuliert gemeinsam Hypothesen, entwirft numerische Experimente, bewertet die Aussagekraft der Ergebnisse und entscheidet, was als Nächstes untersucht wird.

Die technische Grundlage von VeriCAE ist **Verified-Model-First**. Ausgangspunkt jeder Untersuchung ist ein Referenzmodell, dessen Eignung für die jeweilige Forschungsfrage geprüft wurde. Wissenschaftliche Befunde stützen sich auf nachvollziehbare Nachweise und unterliegen einer unabhängigen Prüfung.

### Welche Fragen lassen sich untersuchen?

<a href="./docs/vericae/images/01-applications/01-applications-de-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-de-light.svg" alt="Vier Forschungsfelder von VeriCAE: wissenschaftliche Entdeckung, inverse Identifikation, Entwurfs- und Prozessoptimierung sowie sequenzielle Entscheidungen."></a>
<a href="./docs/vericae/images/01-applications/01-applications-de-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-de-dark.svg" alt="Vier Forschungsfelder von VeriCAE: wissenschaftliche Entdeckung, inverse Identifikation, Entwurfs- und Prozessoptimierung sowie sequenzielle Entscheidungen."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: VeriCAE research directions
- Card 01: Scientific Discovery. Why? Example: Agent-led discovery of physical laws and counterexamples. A question mark highlights the force–displacement curve that peaks and turns downward.
- Card 02: Inverse Identification. What is it? Example: Small-punch constitutive calibration. Test observations and a model curve share the force–travel axes.
- Card 03: Design & Process Optimisation. Which is better? Example: Structural & manufacturing optimisation. Truss layouts A, B and C share a span and loading, with B marked for comparison.
- Card 04: Sequential Decision-Making. What to do next? Example: Laser deposition scan-path learning. The agent sends an action to the CAE environment and receives physical feedback.
-->

*Beispiele für Forschungsrichtungen. [Zum aktuellen Stand der Verifikation](docs/COMPATIBILITY.md#what-has-been-verified).*

<br>

## 2. Wie funktioniert VeriCAE?

In VeriCAE arbeitet ein festes Team von KI-Agenten an einem vom Menschen definierten Forschungsziel. Das Team untersucht Hypothesen, plant numerische Experimente, prüft die physikalischen Befunde und passt seine Forschungsstrategie von Iteration zu Iteration an.

<a href="./docs/vericae/images/02-architecture/02-architecture-de-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-de-light.svg" alt="Forschende legen das Ziel fest und prüfen die Ergebnisse an Meilensteinen. Der Main Agent koordiniert drei spezialisierte Agenten, führt die Befunde zusammen und setzt die Untersuchung fort oder passt sie an. Numerische Experimente laufen über AbqJobPilot und Abaqus."></a>
<a href="./docs/vericae/images/02-architecture/02-architecture-de-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-de-dark.svg" alt="Forschende legen das Ziel fest und prüfen die Ergebnisse an Meilensteinen. Der Main Agent koordiniert drei spezialisierte Agenten, führt die Befunde zusammen und setzt die Untersuchung fort oder passt sie an. Numerische Experimente laufen über AbqJobPilot und Abaqus."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Inside the virtual laboratory
- Researcher → Main Agent: human-defined objective; question, scope and constraints.
- Research team: persistent multi-agent collaboration. Main exchanges bounded tasks and returned findings with each specialist. CAE Agent produces simulation-ready models, Results Agent produces scientific observations, and Independent Validation Agent provides an independent assessment.
- Autonomous research: Main Agent → Research findings (Synthesise). Research findings → Main Agent (Continue / Refine) within the agreed Research Contract. Findings include evidence and the next decision.
- Human oversight: Research findings → Researcher (Milestone review), shown by a purple dashed arrow.
- Computational execution: CAE Agent → AbqJobPilot (Model inputs); AbqJobPilot ↔ Abaqus (numerical experiments); AbqJobPilot → Results Agent (Execution evidence).
- Scope / Boundary note: Model inputs and Execution evidence show the conceptual flow of research artefacts. AbqJobPilot manages authorisation, jobs and execution evidence. Abaqus performs the numerical calculations.
- In v1.0.0, MCP submission and evidence access are mediated by Main.
-->

### Drei Skills für die Forschung

- **Initiate CAE Research** — Forschungsfrage, Ziele, Randbedingungen und Akzeptanzkriterien festlegen.
- **Conduct CAE Research** — Spezialisierte Agenten koordinieren, Hypothesen untersuchen, Nachweise bewerten und Forschungsstrategien verfeinern.
- **Set Up Research Environment** — Die für die Untersuchung benötigte Rechenumgebung prüfen und verifizieren.

### Wissenschaftliche Entscheidungen und Ausführungsinfrastruktur

VeriCAE trennt wissenschaftliche Schlussfolgerungen von der Ausführung der Berechnungen.

- **VeriCAE** — Koordiniert das Forschungsteam, verwaltet die wissenschaftlichen Ziele, bewertet die Befunde und leitet daraus Forschungsentscheidungen ab.
- [**AbqJobPilot**](https://github.com/BrunelXian/AbqJobPilot) — Verwaltet autorisierte Solverläufe, Simulationsaufträge und die zugehörigen nachvollziehbaren Ausführungsnachweise.

Beide Systeme kommunizieren über MCP. Für die Zusammenarbeit der Agenten nutzt die aktuelle Implementierung native Codex-Unterhaltungen.

[Technische Architektur](ENGINE.md) · [Ingenieurwissenschaftliche Fallstudie](docs/vericae/ENGINEERING-CASE-STUDY.md) · [Stand der Verifikation](docs/COMPATIBILITY.md)

<details>
<summary><strong>Aufbau des Repositorys</strong></summary>

```text
product/vericae/
├── .agents/plugins/marketplace.json      Marktplatzkatalog
├── vericae-research/                     Natives Forschungs-Plugin für Codex
│   ├── skills/                           Skills für Forschungsbeginn, Durchführung und Einrichtung
│   ├── native-agents/                    Definitionen der spezialisierten Agenten
│   ├── references/                       Protokolle für Forschung und Zusammenarbeit
│   └── templates/research-project/       Vorlagen für Forschungsarbeitsbereiche
├── developer/                            Werkzeug zum Prüfen des Arbeitsbereichs für die Entwicklung
└── release/                              Werkzeuge zur Paketerstellung und Release-Tests
```

</details>

<br>

## 3. Installation

VeriCAE läuft derzeit auf Codex Desktop. Für numerische Experimente ist eine vorhandene Abaqus-Installation erforderlich.

### VeriCAE installieren

Laden Sie VeriCAE von der [aktuellen Release-Seite](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/latest) herunter.

Öffnen Sie Codex und fügen Sie die folgende Anweisung ein:

```text
Installiere VeriCAE aus dem heruntergeladenen Release-Paket.

GitHub-Repository:
https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator

Befolge die offizielle Installationsanleitung und prüfe, ob alle drei Forschungs-Skills verfügbar sind.
```

### Abaqus anbinden

Laden Sie [AbqJobPilot für Windows x64](https://github.com/BrunelXian/AbqJobPilot/releases/latest) herunter und richten Sie die Anbindung an Ihre vorhandene Abaqus-Installation ein.

Prüfen Sie die Rechenumgebung mit **Set Up Research Environment**.

### Die erste Untersuchung starten

Beschreiben Sie in Codex, was Sie untersuchen möchten. Zum Beispiel: *„Untersuche mit VeriCAE, wie sich die Kerbgeometrie auf die Steifigkeit eines Kragträgers auswirkt.“*

[Installationsanleitung](docs/INSTALL.md) · [Kompatibilität und Voraussetzungen](docs/COMPATIBILITY.md)

<br>

## 4. Entwicklungsplan

VeriCAE soll die zielorientierte CAE-Forschung unabhängiger von einzelnen Agentenhosts und Simulationsplattformen machen. Zugleich sollen die Autonomie und Reproduzierbarkeit der Forschung sowie die unabhängige Verifikation kontinuierlich verbessert werden.

<a href="./docs/vericae/images/03-roadmap/03-roadmap-de-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-de-light.svg" alt="VeriCAE verbindet Agentenhosts mit CAE-Solvern. Der bestehende Pfad führt von OpenAI Codex über VeriCAE und AbqJobPilot zu Abaqus. Die Anbindung von ANSYS und COMSOL Multiphysics ist geplant."></a>
<a href="./docs/vericae/images/03-roadmap/03-roadmap-de-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-de-dark.svg" alt="VeriCAE verbindet Agentenhosts mit CAE-Solvern. Der bestehende Pfad führt von OpenAI Codex über VeriCAE und AbqJobPilot zu Abaqus. Die Anbindung von ANSYS und COMSOL Multiphysics ist geplant."></a>

<!-- AGENT-READABLE DIAGRAM SUMMARY: The road ahead
- Layer / Section 1: Agent hosts & harnesses. OpenAI Codex (Supported), DeepSeek Harness (In Development), Claude Code (Planned), Grok Build (Planned), Google Antigravity (In Development).
- Layer / Section 2: Research orchestration. VeriCAE (Released). Verifiable Goal-Driven CAE research. Hypotheses · evidence · independent review.
- Layer / Section 3: Execution platforms. AbqJobPilot (Released), AnsJobPilot (Planned), COMSOL MCP Agent (Planned). Each is labeled "MCP execution platform".
- Layer / Section 4: CAE solvers. Abaqus (Integration Available), Ansys (Planned), COMSOL Multiphysics (Planned).
- Key relationships: All five hosts point to VeriCAE. The solid existing route is OpenAI Codex → VeriCAE → AbqJobPilot → Abaqus. The four other host links are dashed roadmap links, as are VeriCAE → AnsJobPilot → Ansys and VeriCAE → COMSOL MCP Agent → COMSOL Multiphysics.
- Scope / Boundary note: Integration maturity uses Available, In development, and Planned. The diagram ends at CAE solvers. No separate boundary statement is shown.
-->

### Forschungsprojekte

In die Entwicklung von VeriCAE fließen Erkenntnisse aus der laufenden Forschung in der numerischen Mechanik und der modernen Fertigungstechnik ein.

| Projekt | Forschungsschwerpunkt | Rolle von VeriCAE |
| --- | --- | --- |
| [**RL-LAM-ScanOpt**](https://github.com/BrunelXian/RL-LAM-ScanOpt) | Bestärkendes Lernen zur Optimierung der laserbasierten additiven Fertigung | CAE-gestützte Umgebung für bestärkendes Lernen und virtuelles Labor für agentengeleitete wissenschaftliche Entdeckungen. |
| [**SP-InvOpt**](https://github.com/SHUAIXSYU/SMALL-PUNCH) | Small-Punch-Versuch und inverse Identifikation von Materialparametern | Zielorientierte inverse Identifikation, adaptive numerische Versuchsplanung und -durchführung sowie unabhängige wissenschaftliche Verifikation. |

*Diese Projekte prägen die weitere Entwicklung von VeriCAE und die vorgesehenen Anwendungen in der Forschung.*

[Forschungsagenda](docs/vericae/RESEARCH-AGENDA.md) · [Fragen und Antworten](docs/vericae/QA.md) · [Integration und Kompatibilität](docs/COMPATIBILITY.md)

<br>

## 5. Entwickler und Mitwirkende

<p align="center">
  <a href="https://github.com/BrunelXian"><img src="docs/vericae/images/team-profiles.svg#founder" width="48%" alt="@BrunelXian – Gründer, Systemarchitekt und Maintainer, Brunel University of London"></a>
  <a href="https://www.brunel.ac.uk/people/bin-wang"><img src="docs/vericae/images/team-profiles.svg#academic-guidance" width="48%" alt="Dr Bin Wang – wissenschaftliche Betreuung und Beratung in Forschungsfragen, Brunel University of London"></a>
</p>

### Am Projekt mitwirken

VeriCAE lädt Forschende sowie Fachleute aus Ingenieurwesen und Softwareentwicklung ein, die agentengeleitete, überprüfbare rechnergestützte Forschung voranbringen möchten.

Sie können sich auf vielfältige Weise einbringen:

- An VeriCAE und der Anbindung weiterer CAE-Werkzeuge mitentwickeln.
- Forschungsanwendungen, Fallstudien und experimentelle Arbeitsabläufe teilen.
- Numerische Modelle, reproduzierbare Benchmarks und Validierungsmethoden beisteuern.
- Neue wissenschaftliche Fragestellungen und Möglichkeiten zur Forschungszusammenarbeit erkunden.
- Rückmeldungen, Vorschläge und Ideen für die Weiterentwicklung einbringen.

Ob Sie neue Funktionen entwickeln, wissenschaftlich forschen oder Ihre Erfahrungen teilen – Ihr Beitrag ist willkommen.

[Eröffnen Sie ein Issue](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/issues) oder [reichen Sie einen Pull Request ein](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/pulls).

VeriCAE steht unter der Lizenz [Apache-2.0](LICENSE). Das Begleitprojekt AbqJobPilot verwendet die MIT-Lizenz.
