<div align="center">

<img src="docs/vericae/images/vericae-logo.svg" alt="Logo VeriCAE : maillage par éléments finis et symbole de vérification" width="96" height="96">

# VeriCAE

**Un cadre de recherche multi-agents pour la CAE**

*Faire de la CAE un laboratoire virtuel de découverte scientifique guidée par l’IA.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/hero-principles/hero-principles-en-dark.svg#github">
  <img src="docs/vericae/images/hero-principles/hero-principles-en-light.svg#github" width="744" alt="Recherche par objectifs : l’humain fixe les objectifs. Recherche menée par les agents : plusieurs agents conduisent l’étude. Résultats vérifiables : les conclusions font l’objet d’une vérification indépendante.">
</picture>

[English](README.md) · [简体中文](README_CN.md) · [日本語](README_JA.md) · [Deutsch](README_DE.md) · **Français**

[![Projet — logiciel de recherche](https://img.shields.io/badge/Project-Research%20Software-386597)](product/vericae/vericae-research/README.md)
[![Démarche — guidée par les objectifs](https://img.shields.io/badge/Workflow-Goal--Driven-237468)](ENGINE.md#research-decisions)
[![Environnement d’exécution — Codex natif](https://img.shields.io/badge/Runtime-Codex%20Native-70599C)](ENGINE.md#connection-and-recovery)
[![Interface — MCP](https://img.shields.io/badge/Interface-MCP-286E86)](product/vericae/vericae-research/references/mcp-runtime-verification.md)
<br>
[![Version — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0)
[![Licence — Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-96536E)](LICENSE)
[![Exécution — AbqJobPilot](https://img.shields.io/badge/Execution-AbqJobPilot-97562F)](https://github.com/BrunelXian/AbqJobPilot)
[![Solveur — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/vericae/INT-001.md "Vérification antérieure d’une barre en traction-compression avec Abaqus")

[Télécharger la version publiée](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0) · [Index de la documentation](docs/README.md) · [Parcourir le code source](product/vericae/)

</div>

<br>

## 1. Qu’est-ce que VeriCAE ?

VeriCAE est un cadre de recherche multi-agents open source conçu pour faire de l’ingénierie assistée par ordinateur (CAE), traditionnellement pilotée par l’humain, un laboratoire virtuel pour les agents d’IA.

Les scientifiques définissent les objectifs de recherche sans avoir à prescrire chaque étape de simulation. Une équipe d’agents d’IA formule des hypothèses, conçoit des expériences numériques, évalue les éléments de preuve et décide des questions à explorer ensuite.

Le principe **Verified-Model-First** constitue le socle technique de VeriCAE. L’exploration scientifique part de modèles de référence dont l’adéquation à la question posée a été vérifiée. Les conclusions s’appuient sur des éléments de preuve traçables et sont soumises à une vérification indépendante.

### Quelles questions peut-on explorer ?

<a href="./docs/vericae/images/01-applications/01-applications-fr-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-fr-light.svg" alt="Les quatre axes de recherche de VeriCAE : découverte scientifique, identification inverse, optimisation produit-procédé et décisions séquentielles."></a>
<a href="./docs/vericae/images/01-applications/01-applications-fr-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-fr-dark.svg" alt="Les quatre axes de recherche de VeriCAE : découverte scientifique, identification inverse, optimisation produit-procédé et décisions séquentielles."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: VeriCAE research directions
- Card 01: Scientific Discovery. Why? Example: Agent-led discovery of physical laws and counterexamples. A question mark highlights the force–displacement curve that peaks and turns downward.
- Card 02: Inverse Identification. What is it? Example: Small-punch constitutive calibration. Test observations and a model curve share the force–travel axes.
- Card 03: Design & Process Optimisation. Which is better? Example: Structural & manufacturing optimisation. Truss layouts A, B and C share a span and loading, with B marked for comparison.
- Card 04: Sequential Decision-Making. What to do next? Example: Laser deposition scan-path learning. The agent sends an action to the CAE environment and receives physical feedback.
-->

*Exemples d’axes de recherche. [Consulter le périmètre actuel de vérification](docs/COMPATIBILITY.md#what-has-been-verified).*

<br>

## 2. Comment fonctionne VeriCAE ?

VeriCAE réunit une équipe permanente d’agents d’IA autour d’un objectif de recherche fixé par l’humain. L’équipe étudie les hypothèses, conçoit des expériences numériques, examine les éléments de preuve physiques et adapte sa stratégie de recherche au fil des itérations.

<a href="./docs/vericae/images/02-architecture/02-architecture-fr-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-fr-light.svg" alt="La personne qui mène la recherche fixe l’objectif et examine les résultats aux étapes clés. Le Main Agent coordonne trois agents spécialisés, synthétise les résultats et poursuit ou réoriente l’étude. Les expériences numériques passent par AbqJobPilot et Abaqus."></a>
<a href="./docs/vericae/images/02-architecture/02-architecture-fr-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-fr-dark.svg" alt="La personne qui mène la recherche fixe l’objectif et examine les résultats aux étapes clés. Le Main Agent coordonne trois agents spécialisés, synthétise les résultats et poursuit ou réoriente l’étude. Les expériences numériques passent par AbqJobPilot et Abaqus."></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Inside the virtual laboratory
- Researcher → Main Agent: human-defined objective; question, scope and constraints.
- Research team: persistent multi-agent collaboration. Main exchanges bounded tasks and returned findings with each specialist. CAE Agent produces simulation-ready models, Results Agent produces scientific observations, and Independent Validation Agent provides an independent assessment.
- Autonomous research: Main Agent → Research findings (Synthesise). Research findings → Main Agent (Continue / Refine) within the agreed Research Contract. Findings include evidence and the next decision.
- Human oversight: Research findings → Researcher (Milestone review), shown by a purple dashed arrow.
- Computational execution: CAE Agent → AbqJobPilot (Model inputs); AbqJobPilot ↔ Abaqus (numerical experiments); AbqJobPilot → Results Agent (Execution evidence).
- Scope / Boundary note: Model inputs and Execution evidence show the conceptual flow of research artefacts. AbqJobPilot manages authorisation, jobs and execution evidence. Abaqus performs the numerical calculations.
- In v1.0.0, MCP submission and evidence access are mediated by Main.
-->

### Trois compétences de recherche

- **Initiate CAE Research** — Définir la question de recherche, les objectifs, les contraintes et les critères d’acceptation.
- **Conduct CAE Research** — Coordonner les agents spécialisés, étudier les hypothèses, évaluer les éléments de preuve et affiner les stratégies de recherche.
- **Set Up Research Environment** — Examiner et vérifier l’environnement de calcul nécessaire à l’étude.

### Raisonnement scientifique et infrastructure d’exécution

VeriCAE distingue le raisonnement scientifique de l’exécution des calculs.

- **VeriCAE** — Coordonne l’équipe de recherche, gère les objectifs scientifiques, évalue les éléments de preuve et oriente les décisions de recherche.
- [**AbqJobPilot**](https://github.com/BrunelXian/AbqJobPilot) — Gère les exécutions autorisées du solveur, les tâches de simulation et les éléments de preuve qui permettent d’en retracer l’exécution.

Les deux systèmes communiquent via MCP. Dans l’implémentation actuelle, les agents collaborent au moyen de conversations natives de Codex.

[Architecture technique](ENGINE.md) · [Étude de cas en ingénierie](docs/vericae/ENGINEERING-CASE-STUDY.md) · [État des vérifications](docs/COMPATIBILITY.md)

<details>
<summary><strong>Organisation du dépôt</strong></summary>

```text
product/vericae/
├── .agents/plugins/marketplace.json      Catalogue de la place de marché
├── vericae-research/                     Plugin de recherche natif pour Codex
│   ├── skills/                           Compétences de lancement, de conduite et de préparation
│   ├── native-agents/                    Définitions des agents spécialisés
│   ├── references/                       Protocoles de recherche et de collaboration
│   └── templates/research-project/       Modèles d’espaces de travail pour la recherche
├── developer/                            Outil de contrôle de l’espace de travail pour le développement
└── release/                              Outil de création des paquets et tests de publication
```

</details>

<br>

## 3. Installation

VeriCAE fonctionne actuellement sur Codex Desktop. Pour mener des expériences numériques, Abaqus doit déjà être installé.

### Installer VeriCAE

Téléchargez VeriCAE depuis la [dernière version publiée](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/latest).

Ouvrez Codex et collez la consigne suivante :

```text
Installe VeriCAE à partir du paquet de distribution téléchargé.

Dépôt GitHub :
https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator

Suis les instructions d’installation officielles et vérifie que les trois compétences de recherche sont disponibles.
```

### Connecter Abaqus

Téléchargez [AbqJobPilot pour Windows x64](https://github.com/BrunelXian/AbqJobPilot/releases/latest) et configurez la connexion à votre installation d’Abaqus.

Utilisez **Set Up Research Environment** pour vérifier l’environnement de calcul.

### Démarrer une première étude

Indiquez simplement à Codex ce que vous souhaitez étudier. Par exemple : *« Utilise VeriCAE pour étudier l’influence de la géométrie d’une entaille sur la raideur d’une poutre en porte-à-faux. »*

[Guide d’installation](docs/INSTALL.md) · [Compatibilité et prérequis](docs/COMPATIBILITY.md)

<br>

## 4. Feuille de route

VeriCAE vise à rendre la recherche en CAE guidée par les objectifs moins dépendante d’un hôte d’agents ou d’une plateforme de simulation en particulier, tout en améliorant l’autonomie des études, leur reproductibilité et la vérification indépendante des résultats.

<a href="./docs/vericae/images/03-roadmap/03-roadmap-fr-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-fr-light.svg" alt="VeriCAE relie les hôtes d’agents aux solveurs de CAE. La liaison existante va d’OpenAI Codex à Abaqus en passant par VeriCAE et AbqJobPilot. L’intégration d’ANSYS et de COMSOL Multiphysics figure sur la feuille de route."></a>
<a href="./docs/vericae/images/03-roadmap/03-roadmap-fr-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-fr-dark.svg" alt="VeriCAE relie les hôtes d’agents aux solveurs de CAE. La liaison existante va d’OpenAI Codex à Abaqus en passant par VeriCAE et AbqJobPilot. L’intégration d’ANSYS et de COMSOL Multiphysics figure sur la feuille de route."></a>

<!-- AGENT-READABLE DIAGRAM SUMMARY: The road ahead
- Layer / Section 1: Agent hosts & harnesses. OpenAI Codex (Supported), DeepSeek Harness (In Development), Claude Code (Planned), Grok Build (Planned), Google Antigravity (In Development).
- Layer / Section 2: Research orchestration. VeriCAE (Released). Verifiable Goal-Driven CAE research. Hypotheses · evidence · independent review.
- Layer / Section 3: Execution platforms. AbqJobPilot (Released), AnsJobPilot (Planned), COMSOL MCP Agent (Planned). Each is labeled "MCP execution platform".
- Layer / Section 4: CAE solvers. Abaqus (Integration Available), Ansys (Planned), COMSOL Multiphysics (Planned).
- Key relationships: All five hosts point to VeriCAE. The solid existing route is OpenAI Codex → VeriCAE → AbqJobPilot → Abaqus. The four other host links are dashed roadmap links, as are VeriCAE → AnsJobPilot → Ansys and VeriCAE → COMSOL MCP Agent → COMSOL Multiphysics.
- Scope / Boundary note: Integration maturity uses Available, In development, and Planned. The diagram ends at CAE solvers. No separate boundary statement is shown.
-->

### Projets de recherche

Les travaux en cours en mécanique numérique et en fabrication avancée orientent le développement de VeriCAE.

| Projet | Sujet de recherche | Rôle de VeriCAE |
| --- | --- | --- |
| [**RL-LAM-ScanOpt**](https://github.com/BrunelXian/RL-LAM-ScanOpt) | Apprentissage par renforcement pour l’optimisation de la fabrication additive par laser | Environnement d’apprentissage par renforcement adossé à la CAE et laboratoire virtuel pour la découverte scientifique menée par des agents. |
| [**SP-InvOpt**](https://github.com/SHUAIXSYU/SMALL-PUNCH) | Essai de mini-poinçonnement et identification inverse des paramètres des matériaux | Identification inverse guidée par les objectifs, expérimentation numérique adaptative et vérification scientifique indépendante. |

*Ces projets orientent la poursuite du développement de VeriCAE et ses applications envisagées en recherche.*

[Programme de recherche](docs/vericae/RESEARCH-AGENDA.md) · [Questions et réponses](docs/vericae/QA.md) · [Intégration et compatibilité](docs/COMPATIBILITY.md)

<br>

## 5. Développeurs et contributeurs

<p align="center">
  <a href="https://github.com/BrunelXian"><img src="docs/vericae/images/team-profiles.svg#founder" width="48%" alt="@BrunelXian — fondateur, architecte système et responsable de la maintenance, Brunel University of London"></a>
  <a href="https://www.brunel.ac.uk/people/bin-wang"><img src="docs/vericae/images/team-profiles.svg#academic-guidance" width="48%" alt="Dr Bin Wang — accompagnement scientifique et conseil en recherche, Brunel University of London"></a>
</p>

### Participer au projet

VeriCAE invite les scientifiques, les ingénieurs et les spécialistes du développement à faire progresser la recherche par le calcul menée par des agents et fondée sur des résultats vérifiables.

Vous pouvez notamment :

- Participer au développement de VeriCAE et de ses interfaces avec les outils de CAE.
- Partager des applications scientifiques, des études de cas et des protocoles expérimentaux.
- Proposer des modèles numériques, des cas de référence reproductibles et des méthodes de validation.
- Explorer de nouvelles questions scientifiques et des possibilités de collaboration.
- Faire part de vos retours, suggestions et idées pour les développements à venir.

Que vous développiez de nouvelles fonctionnalités, meniez des recherches ou partagiez simplement votre expérience, votre contribution est la bienvenue.

N’hésitez pas à [ouvrir une issue](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/issues) ou à [soumettre une pull request](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/pulls).

VeriCAE est distribué sous licence [Apache-2.0](LICENSE). Le projet compagnon AbqJobPilot utilise la licence MIT.
