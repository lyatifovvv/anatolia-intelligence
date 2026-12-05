# Data

Raw and processed data files are **not** committed to this repository. This folder documents each source and how to rebuild the datasets with the pipelines in `src/anatolia/ingestion`.

| Source | Content | Access | Licence / terms | Update frequency |
|---|---|---|---|---|
| TÜİK (TurkStat) | Inflation, GDP, labour market, trade | Public portal | See source terms | Monthly / quarterly |
| TCMB EVDS | Policy rates, exchange rates, monetary data | Public API | See source terms | Daily / monthly |
| Resmî Gazete | Laws and regulations | Public website | Public domain (official texts) | Daily |
| KAP | Public company disclosures and financial statements | Public platform | See source terms | Continuous |
| IMF / World Bank / OECD | International macro data | Public APIs | Source-specific | Varies |

For each dataset, document the following:

- the original source and its URL;
- the date of retrieval;
- the processing steps applied;
- the licence.
