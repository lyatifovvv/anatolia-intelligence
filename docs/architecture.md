# Architecture

Anatolia Intelligence is organised as a set of cooperating research agents on top of shared analytical tools and a common data layer.

## 1. Agent layer

| Agent | Responsibility |
|---|---|
| **Orchestrator** | Breaks a research question into sub-tasks, routes them to domain agents and assembles the final result. |
| **Macro agent** | Tracks macroeconomic indicators and builds and runs scenario forecasts. |
| **Markets / FX agent** | Analyses exchange rates, interest rates and market signals. |
| **Regulatory agent** | Retrieves and interprets legislation and regulatory changes that affect businesses. |
| **SME risk agent** | Analyses financial statements and stress-tests firms under macro scenarios. |
| **Research & verification agent** | Drafts research output and checks every claim against its cited source. |

Agents are built on Claude and talk to tools and data sources through the Model Context Protocol (MCP), so new data connectors and analytical tools can be added without changing the agents.

## 2. Analytical tools

- **Econometric models** (`anatolia.macro`): time-series models (e.g. ARIMA, VAR), baseline forecasts and model evaluation.
- **Simulation engine** (`anatolia.simulation`): scenario definitions for inflation, policy-rate and currency shocks, and how they propagate to business-level financials.
- **Risk models** (`anatolia.risk`): financial ratio analysis, stress testing and risk scoring for SMEs.

## 3. Knowledge base (RAG)

`anatolia.rag` holds a continuously updated corpus of official statistics, legislation, central bank publications and academic research. Every document keeps its source metadata (publisher, date, URL) so outputs can cite it.

## 4. Data layer

`anatolia.ingestion` contains connectors and pipelines for public data sources. Each pipeline is versioned and documented so datasets can be rebuilt reproducibly. Raw data is not committed to the repository.

## 5. Verification

`anatolia.research` handles report generation together with automated checks:

- every quantitative claim is matched to a source value;
- citations are checked for existence and relevance;
- model assumptions and scenario parameters are attached to each report.

## Design principles

- Modular: each package can be used on its own by researchers.
- Reproducible: deterministic pipelines, pinned data versions and published evaluation code.
- Transparent: assumptions and limitations are part of every output.
