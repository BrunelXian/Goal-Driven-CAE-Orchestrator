<div align="center">

<img src="docs/vericae/images/vericae-logo.svg" alt="VeriCAE のロゴ：有限要素メッシュと検証を表すチェックマーク" width="96" height="96">

# VeriCAE

**CAE のためのエージェント型研究フレームワーク**

*CAE を、AI による科学的発見のための仮想実験室へ。*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/vericae/images/hero-principles/hero-principles-en-dark.svg#github">
  <img src="docs/vericae/images/hero-principles/hero-principles-en-light.svg#github" width="744" alt="目標駆動：人が研究目標を設定。エージェント主導：複数のエージェントが協働して調査。検証可能性：研究結果を独立に検証。">
</picture>

[English](README.md) · [简体中文](README_CN.md) · **日本語** · [Deutsch](README_DE.md) · [Français](README_FR.md)

[![プロジェクト — 研究用ソフトウェア](https://img.shields.io/badge/Project-Research%20Software-386597)](product/vericae/vericae-research/README.md)
[![ワークフロー — 目標駆動](https://img.shields.io/badge/Workflow-Goal--Driven-237468)](ENGINE.md#research-decisions)
[![実行環境 — Codex ネイティブ](https://img.shields.io/badge/Runtime-Codex%20Native-70599C)](ENGINE.md#connection-and-recovery)
[![インターフェース — MCP](https://img.shields.io/badge/Interface-MCP-286E86)](product/vericae/vericae-research/references/mcp-runtime-verification.md)
<br>
[![リリース — v1.0.0](https://img.shields.io/badge/Release-v1.0.0-365E94)](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0)
[![ライセンス — Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-96536E)](LICENSE)
[![実行基盤 — AbqJobPilot](https://img.shields.io/badge/Execution-AbqJobPilot-97562F)](https://github.com/BrunelXian/AbqJobPilot)
[![ソルバー — Abaqus](https://img.shields.io/badge/Solver-Abaqus-75612A)](docs/vericae/INT-001.md "Abaqus を用いた軸力棒の過去の検証事例")

[リリースをダウンロード](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/tag/v1.0.0) · [ドキュメント一覧](docs/README.md) · [ソースコードを見る](product/vericae/)

</div>

<br>

## 1. VeriCAE とは？

VeriCAE は、人が操作するシミュレーションツールとしての CAE を、AI エージェントが研究を行う仮想実験室へと発展させるためのオープンソースの研究フレームワークです。

研究者はシミュレーションの手順を一つずつ指定する代わりに、科学的な目標を設定します。複数の AI エージェントが協働して仮説を立て、数値実験を設計し、得られた証拠を評価して、次に何を調べるかを決めます。

VeriCAE の工学的な基盤は **Verified-Model-First** です。研究課題への適合性を確認した基準モデルを出発点として探索を進めます。研究結果は追跡可能な証拠に基づき、独立した検証の対象となります。

### どのような研究に使えますか？

<a href="./docs/vericae/images/01-applications/01-applications-ja-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-ja-light.svg" alt="VeriCAE の四つの研究テーマ：科学的発見、パラメータの逆同定、設計・プロセスの最適化、逐次意思決定。"></a>
<a href="./docs/vericae/images/01-applications/01-applications-ja-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/01-applications/01-applications-ja-dark.svg" alt="VeriCAE の四つの研究テーマ：科学的発見、パラメータの逆同定、設計・プロセスの最適化、逐次意思決定。"></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: VeriCAE research directions
- Card 01: Scientific Discovery. Why? Example: Agent-led discovery of physical laws and counterexamples. A question mark highlights the force–displacement curve that peaks and turns downward.
- Card 02: Inverse Identification. What is it? Example: Small-punch constitutive calibration. Test observations and a model curve share the force–travel axes.
- Card 03: Design & Process Optimisation. Which is better? Example: Structural & manufacturing optimisation. Truss layouts A, B and C share a span and loading, with B marked for comparison.
- Card 04: Sequential Decision-Making. What to do next? Example: Laser deposition scan-path learning. The agent sends an action to the CAE environment and receives physical feedback.
-->

*研究テーマの例です。[現在の検証範囲を見る](docs/COMPATIBILITY.md#what-has-been-verified)。*

<br>

## 2. VeriCAE の仕組み

VeriCAE では、人が設定した研究目標のもとで AI エージェントのチームが継続的に協働します。チームは仮説を吟味し、数値実験を設計して物理的な根拠を検討し、反復を重ねながら研究方針を調整します。

<a href="./docs/vericae/images/02-architecture/02-architecture-ja-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-ja-light.svg" alt="研究者は目標を定め、節目ごとに結果を確認します。Main Agent は三つの専門エージェントを調整し、結果を総合して研究を継続するか方針を見直すかを決めます。数値実験には AbqJobPilot と Abaqus を用います。"></a>
<a href="./docs/vericae/images/02-architecture/02-architecture-ja-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/02-architecture/02-architecture-ja-dark.svg" alt="研究者は目標を定め、節目ごとに結果を確認します。Main Agent は三つの専門エージェントを調整し、結果を総合して研究を継続するか方針を見直すかを決めます。数値実験には AbqJobPilot と Abaqus を用います。"></a>
<!-- AGENT-READABLE DIAGRAM SUMMARY: Inside the virtual laboratory
- Researcher → Main Agent: human-defined objective; question, scope and constraints.
- Research team: persistent multi-agent collaboration. Main exchanges bounded tasks and returned findings with each specialist. CAE Agent produces simulation-ready models, Results Agent produces scientific observations, and Independent Validation Agent provides an independent assessment.
- Autonomous research: Main Agent → Research findings (Synthesise). Research findings → Main Agent (Continue / Refine) within the agreed Research Contract. Findings include evidence and the next decision.
- Human oversight: Research findings → Researcher (Milestone review), shown by a purple dashed arrow.
- Computational execution: CAE Agent → AbqJobPilot (Model inputs); AbqJobPilot ↔ Abaqus (numerical experiments); AbqJobPilot → Results Agent (Execution evidence).
- Scope / Boundary note: Model inputs and Execution evidence show the conceptual flow of research artefacts. AbqJobPilot manages authorisation, jobs and execution evidence. Abaqus performs the numerical calculations.
- In v1.0.0, MCP submission and evidence access are mediated by Main.
-->

### 三つの研究スキル

- **Initiate CAE Research** — 研究課題、目標、制約、受入基準を定めます。
- **Conduct CAE Research** — 専門エージェントをまとめ、仮説の検討、証拠の評価、研究方針の見直しを行います。
- **Set Up Research Environment** — 研究に必要な計算環境を点検し、検証します。

### 研究上の判断と計算実行基盤

VeriCAE では、科学的な推論と計算の実行を分けて扱います。

- **VeriCAE** — 研究チームをまとめ、科学的な目標を管理し、証拠を評価して研究上の判断を導きます。
- [**AbqJobPilot**](https://github.com/BrunelXian/AbqJobPilot) — 許可されたソルバーの実行、シミュレーションジョブ、追跡可能な実行記録を管理します。

両システムは MCP を介して通信します。現在の実装では、エージェント間の協働に Codex ネイティブの会話を用います。

[技術アーキテクチャ](ENGINE.md) · [工学分野の事例研究](docs/vericae/ENGINEERING-CASE-STUDY.md) · [検証状況](docs/COMPATIBILITY.md)

<details>
<summary><strong>リポジトリ構成</strong></summary>

```text
product/vericae/
├── .agents/plugins/marketplace.json      マーケットプレイスのカタログ
├── vericae-research/                     Codex ネイティブの研究プラグイン
│   ├── skills/                           研究の開始・遂行、環境設定のスキル
│   ├── native-agents/                    専門エージェントの定義
│   ├── references/                       研究および連携のプロトコル
│   └── templates/research-project/       研究ワークスペースのテンプレート
├── developer/                            開発者向けワークスペース検査ツール
└── release/                              パッケージ作成ツールとリリーステスト
```

</details>

<br>

## 3. インストール

VeriCAE は現在 Codex Desktop で動作します。数値実験を行うには、あらかじめ Abaqus をインストールしておく必要があります。

### VeriCAE をインストールする

[最新リリース](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/releases/latest)から VeriCAE をダウンロードします。

Codex を開き、次のプロンプトを貼り付けてください。

```text
ダウンロード済みのリリースパッケージから VeriCAE をインストールしてください。

GitHub リポジトリ：
https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator

公式のインストール手順に従い、三つの研究スキルがすべて利用できることを確認してください。
```

### Abaqus に接続する

[Windows x64 版の AbqJobPilot](https://github.com/BrunelXian/AbqJobPilot/releases/latest) をダウンロードし、インストール済みの Abaqus を使用するように設定します。

**Set Up Research Environment** で計算環境を検証します。

### 最初の研究を始める

調べたいことを、そのまま Codex に伝えてください。例えば、*「VeriCAE を使って、切欠きの形状が片持ちはりの剛性に及ぼす影響を調べてください。」*

[インストールガイド](docs/INSTALL.md) · [互換性と動作要件](docs/COMPATIBILITY.md)

<br>

## 4. 開発ロードマップ

VeriCAE は、目標駆動型の CAE 研究が特定のエージェントホストやシミュレーション基盤に依存する度合いを抑え、研究の自律性と再現性を高めるとともに、独立した検証を継続的に改善することを目指しています。

<a href="./docs/vericae/images/03-roadmap/03-roadmap-ja-light.svg#gh-light-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-ja-light.svg" alt="VeriCAE はエージェントホストと CAE ソルバーを結びます。現在の経路は OpenAI Codex から VeriCAE と AbqJobPilot を経て Abaqus に至ります。ANSYS と COMSOL Multiphysics との連携は今後の計画に含まれます。"></a>
<a href="./docs/vericae/images/03-roadmap/03-roadmap-ja-dark.svg#gh-dark-mode-only"><img src="./docs/vericae/images/03-roadmap/03-roadmap-ja-dark.svg" alt="VeriCAE はエージェントホストと CAE ソルバーを結びます。現在の経路は OpenAI Codex から VeriCAE と AbqJobPilot を経て Abaqus に至ります。ANSYS と COMSOL Multiphysics との連携は今後の計画に含まれます。"></a>

<!-- AGENT-READABLE DIAGRAM SUMMARY: The road ahead
- Layer / Section 1: Agent hosts & harnesses. OpenAI Codex (Supported), DeepSeek Harness (In Development), Claude Code (Planned), Grok Build (Planned), Google Antigravity (In Development).
- Layer / Section 2: Research orchestration. VeriCAE (Released). Verifiable Goal-Driven CAE research. Hypotheses · evidence · independent review.
- Layer / Section 3: Execution platforms. AbqJobPilot (Released), AnsJobPilot (Planned), COMSOL MCP Agent (Planned). Each is labeled "MCP execution platform".
- Layer / Section 4: CAE solvers. Abaqus (Integration Available), Ansys (Planned), COMSOL Multiphysics (Planned).
- Key relationships: All five hosts point to VeriCAE. The solid existing route is OpenAI Codex → VeriCAE → AbqJobPilot → Abaqus. The four other host links are dashed roadmap links, as are VeriCAE → AnsJobPilot → Ansys and VeriCAE → COMSOL MCP Agent → COMSOL Multiphysics.
- Scope / Boundary note: Integration maturity uses Available, In development, and Planned. The diagram ends at CAE solvers. No separate boundary statement is shown.
-->

### 研究プロジェクト

計算力学と先進製造技術の分野で進められている研究を、VeriCAE の開発に生かしています。

| プロジェクト | 研究テーマ | VeriCAE の役割 |
| --- | --- | --- |
| [**RL-LAM-ScanOpt**](https://github.com/BrunelXian/RL-LAM-ScanOpt) | レーザ積層造形の最適化に向けた強化学習 | CAE を用いた強化学習環境と、エージェント主導で科学的発見を目指す仮想実験室を提供します。 |
| [**SP-InvOpt**](https://github.com/SHUAIXSYU/SMALL-PUNCH) | スモールパンチ試験と材料パラメータの逆同定 | 目標駆動型の逆同定、適応的な数値実験、独立した科学的検証に用います。 |

*これらのプロジェクトで得た知見を、VeriCAE の継続的な開発と今後の研究応用に生かしています。*

[今後の研究課題](docs/vericae/RESEARCH-AGENDA.md) · [Q&A](docs/vericae/QA.md) · [連携と互換性](docs/COMPATIBILITY.md)

<br>

## 5. 開発者・コントリビューター

<p align="center">
  <a href="https://github.com/BrunelXian"><img src="docs/vericae/images/team-profiles.svg#founder" width="48%" alt="@BrunelXian — 創設者、システム設計者、メンテナー。Brunel University of London"></a>
  <a href="https://www.brunel.ac.uk/people/bin-wang"><img src="docs/vericae/images/team-profiles.svg#academic-guidance" width="48%" alt="Dr Bin Wang — 学術指導と研究に関する助言。Brunel University of London"></a>
</p>

### プロジェクトに参加する

VeriCAE は、エージェントが主導する検証可能な計算研究の発展に関心を持つ研究者、技術者、開発者の参加を歓迎します。

次のような形で参加できます。

- VeriCAE の開発や CAE ツールとの連携に参加する。
- 研究への応用例、事例研究、実験のワークフローを共有する。
- 数値モデル、再現可能なベンチマーク、検証手法を提供する。
- 新たな科学的課題や共同研究の可能性を探る。
- フィードバックや提案、今後の開発に向けたアイデアを寄せる。

新機能の開発、研究への活用、経験の共有など、さまざまな形での貢献を歓迎します。

お気軽に [Issue を作成](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/issues)するか、[Pull Request を送信](https://github.com/BrunelXian/Goal-Driven-CAE-Orchestrator/pulls)してください。

VeriCAE のライセンスは [Apache-2.0](LICENSE)、関連プロジェクト AbqJobPilot のライセンスは MIT です。
