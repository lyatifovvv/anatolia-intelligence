# Anatolia Intelligence

**An open-source, AI-powered economic intelligence and simulation platform for Türkiye.**

[Русская версия](README.ru.md)

> **Status:** early-stage university research prototype. Interfaces, models and data sources are under active design and will change.

---

## Overview

Anatolia Intelligence is a research platform for modelling Türkiye's economic processes, forecasting market changes and assessing the financial risks faced by small and medium-sized enterprises (SMEs).

It is meant to close the gap between complex macroeconomic research and practical decision-making. Its intended users are universities, independent researchers, entrepreneurs and SMEs.

The platform brings four things together:

- a **multi-agent architecture built on Claude**;
- **econometric and macroeconomic modelling**;
- **retrieval-augmented generation (RAG)**;
- **public economic datasets**.

With these, users can simulate economic scenarios, evaluate risk and produce forecasts and research backed by evidence and traceable sources.

## Core capabilities

| Area | What it does |
|---|---|
| **Multi-agent analysis** | Specialised research agents built on Claude work together across macroeconomics, finance, law and data. Each agent covers one analytical domain. |
| **Macroeconomic modelling** | Scenario-based forecasting of key indicators: GDP, inflation, interest rates, exchange rates and employment. |
| **Business impact simulation** | Simulates how inflation, policy-rate changes and currency movements affect the revenue, costs, margins and liquidity of a business. |
| **SME financial risk assessment** | Combines financial statements with macro scenarios to stress-test SMEs and score their risk. |
| **Public data and legislation analysis** | Collects and analyses official statistics, regulatory texts and company financial reports. |
| **Continuously updated knowledge base** | A RAG system over a living corpus of Turkish economic data, publications and legislation. |
| **Verifiable research generation** | Produces research drafts automatically, with every claim linked to a checkable source and passed through automated verification. |
| **Open research modules** | Reusable components, evaluation frameworks and selected datasets for universities and researchers. |

## Architecture

```text
                    ┌──────────────────────────────┐
                    │     Orchestrator agent       │
                    │  (task planning & routing)   │
                    └──────────────┬───────────────┘
        ┌───────────────┬──────────┼──────────┬────────────────┐
        ▼               ▼          ▼          ▼                ▼
  Macro agent     Markets/FX   Regulatory   SME risk     Research &
  (indicators,    agent        agent        agent        verification
   scenarios)                  (legislation)             agent
        │               │          │          │                │
        └───────────────┴────┬─────┴──────────┴────────────────┘
                             ▼
     ┌───────────────────────────────────────────────────────┐
     │  Shared tools: econometric models · simulation engine │
     │  RAG knowledge base · data connectors (MCP)           │
     └───────────────────────────────────────────────────────┘
                             ▼
     ┌───────────────────────────────────────────────────────┐
     │  Data layer: official statistics · central bank data  │
     │  legislation · financial statements · publications    │
     └───────────────────────────────────────────────────────┘
```

See [`docs/architecture.md`](docs/architecture.md) for details.

## Repository structure

```text
anatolia-intelligence/
├── src/anatolia/
│   ├── agents/       # Multi-agent orchestration and domain agents
│   ├── macro/        # Macroeconomic and econometric models
│   ├── simulation/   # Scenario engine: inflation, rates, FX shocks
│   ├── risk/         # SME financial risk assessment
│   ├── rag/          # Retrieval-augmented knowledge base
│   ├── ingestion/    # Connectors and pipelines for public data
│   └── research/     # Report generation and source verification
├── data/             # Dataset descriptions (raw data is not committed)
├── docs/             # Architecture, roadmap, methodology
├── notebooks/        # Exploratory research and reproducible analyses
└── tests/
```

## Data sources (planned)

- Turkish Statistical Institute (TÜİK / TurkStat): inflation, GDP, labour market and trade statistics
- Central Bank of the Republic of Türkiye (TCMB / CBRT): policy rates, exchange rates and monetary data through EVDS
- Official Gazette (Resmî Gazete) and other public legal and regulatory texts
- Public company financial statements, such as KAP disclosures
- International datasets: IMF, World Bank and OECD

Each source will be documented with its licence, update frequency and processing steps in [`data/README.md`](data/README.md).

## Research principles

- **Reproducibility.** Models, evaluation code and selected datasets are published so that results can be reproduced and checked.
- **Traceability.** Every generated claim links to a primary source.
- **Transparency.** Assumptions, scenario parameters and model limitations are stated explicitly.
- **Openness.** Core modules are open-source so researchers and developers can validate and extend them.

## Roadmap

1. **Research prototype.** Data ingestion, baseline macro models, the first agents and the RAG knowledge base.
2. **Validation.** Backtesting, evaluation frameworks, academic review and grant applications.
3. **Expansion.** SME-facing tools and academic and commercial partnerships across Türkiye.

See [`docs/roadmap.md`](docs/roadmap.md).

## Getting started

```bash
git clone https://github.com/lyatifovvv/anatolia-intelligence.git
cd anatolia-intelligence
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

> The platform is still being built; this sets up the development environment.

## Contributing

Researchers, students and developers are welcome to contribute. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

If you use this project in academic work, please cite it using [`CITATION.cff`](CITATION.cff).

## License

The code is released under the [Apache License 2.0](LICENSE). Datasets may carry their own licences, which are listed in `data/README.md`.

## Disclaimer

Anatolia Intelligence is a research tool. Its forecasts and risk assessments are model-based estimates, not financial, investment or legal advice.
