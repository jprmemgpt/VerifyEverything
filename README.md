# AI Governance Ledger

**A strictly factual, primary-source public ledger tracking philanthropic grants, corporate/PAC political spending, legislative thresholds, and revolving-door personnel moves across frontier AI labs, AI policy nonprofits, model evaluators, and government bodies.**

Last verified: **December 12, 2026** | License: **CC-BY-4.0** (data & docs) / **MIT** (scripts)

## Core Principle: Verify Everything — Symmetric Accountability

Public debate over AI governance often blurs three distinct actors—**frontier AI labs**, **Effective Altruism (EA)-aligned policy and evaluation nonprofits**, and **state/federal governments**—under broad labels like "safety" or "national security."

This repository makes no claims about hidden motives or conspiracy. It compiles **verifiable Tier-1 public records**—official `.gov` releases, published foundation grant ledgers, corporate announcements, and FEC-reported PAC filings—so journalists, lawmakers, open-source developers, and researchers can verify institutional overlaps and policy trade-offs directly across **all sides**.

## Repository Structure

| Path | Description |
| :--- | :--- |
| `README.md` | Project overview, summary tables, and verification standards |
| `METHODOLOGY.md` | Evidentiary rules, sourcing hierarchy, and neutral-language policy |
| `CONTRIBUTING.md` | Pull-request checklist for adding or updating verified records |
| `LICENSE` | CC-BY-4.0 (datasets/docs) and MIT (validation scripts) |
| `scripts/verify.py` | Zero-dependency Python validator for CSV schemas, numeric fields, and Tier-1 URLs |
| `docs/EXECUTIVE_BRIEF.md` | Concise synthesis of documented overlaps and open accountability questions |
| `data/funding_grants.csv` | Publicly disclosed SFF grants to AI policy nonprofits, evaluators, and think tanks (2024–2026) |
| `data/political_spending_and_pacs.csv` | Verified lab, executive, and VC political spending (Anthropic -> Public First Action; OpenAI/a16z -> Leading the Future & MAGA, Inc.) |
| `data/legislation_tracker.csv` | Official `.gov`-sourced statutory thresholds and mechanisms across CA SB 53, SB 27, AB 1, and federal TRACE Act |
| `data/personnel_pipeline.csv` | Documented transitions between frontier AI labs, government offices, philanthropy, and policy nonprofits |
| `data/policy_tensions.csv` | Structured log of verifiable fault lines and accountability questions across labs, EA groups, governments, and open source |

## Snapshot of Verified Primary Records (As of December 12, 2026)

### 1. EA Philanthropic Grants & Investor Overlap (`data/funding_grants.csv`)

Both **Encode AI** and **METR** publicly state strict policies prohibiting direct funding from frontier AI companies and their executives. Encode AI explicitly notes on its [Who we are](https://encodeai.org/who-we-are/) page that it accepts donations from **rank-and-file employees at frontier AI companies**. Both organizations also receive grants via the **Survival and Flourishing Fund (SFF)**, whose primary funders—**Jaan Tallinn** and **Dustin Moskovitz**—are investors in Anthropic.

| Round | Funder (via SFF) | Recipient | Base Grant | Matching Pledge | Primary Source |
| :--- | :--- | :--- | ---: | ---: | :--- |
| SFF-2024 | Jaan Tallinn | Encode Justice (via March On Foundation) | $50,000 | $0 | [SFF-2024](https://survivalandflourishing.fund/2024/recommendations) |
| SFF-2025 | Jaan Tallinn | Encode AI Corporation | $516,000 | $0 | [SFF Ledger](https://survivalandflourishing.fund/recommendations) |
| SFF-2025 | Jaan Tallinn | AI Futures Project | $2,035,000 | $500,000 | [SFF Ledger](https://survivalandflourishing.fund/recommendations) |
| SFF-2025 | Jaan Tallinn | AI Policy Institute (AIPI) | $1,635,000 | $0 | [SFF Ledger](https://survivalandflourishing.fund/recommendations) |
| SFF-2026 | Jaan Tallinn | Model Evaluation & Threat Research (METR) | $775,000 | $1,426,000 | [SFF Ledger](https://survivalandflourishing.fund/recommendations) |
| SFF-2026 | Jaan Tallinn & Dustin Moskovitz | Palisade Research | $1,842,000 | $0 | [SFF Ledger](https://survivalandflourishing.fund/recommendations) |

*(Full 13-row verified SFF dataset in `data/funding_grants.csv`.)*

### 2. Lab, Executive & VC Political Spending (`data/political_spending_and_pacs.csv`)

| Period | Donor | Recipient | Amount | Primary Source |
| :--- | :--- | :--- | ---: | :--- |
| Feb & Jul 2026 | Anthropic | Public First Action Inc. (501(c)(4)) | $40,000,000 | [Anthropic](https://www.anthropic.com/news/donation-public-first-action) |
| 2025–Nov 2026 | Marc Andreessen & Ben Horowitz (a16z) | Leading the Future (`C00916114`) | $50,000,000 | [FEC / Transformer](https://elections.transformernews.ai/pacs/C00916114) |
| 2025–Nov 2026 | Greg & Anna Brockman (OpenAI) | Leading the Future (`C00916114`) | $25,000,000 | [FEC / Transformer](https://elections.transformernews.ai/pacs/C00916114) |
| 2025 | Greg & Anna Brockman (OpenAI) | MAGA, Inc. | $25,000,000 | [Campaign Legal Center](https://campaignlegal.org/sites/default/files/2026-09/AI%20Case%20Study.pdf) |
| Feb 2025–Mar 2026 | Marc Andreessen & Ben Horowitz (a16z) | MAGA, Inc. | $12,000,000 | [Campaign Legal Center](https://campaignlegal.org/sites/default/files/2026-09/AI%20Case%20Study.pdf) |
| Early 2025 | Tools for Humanity (Sam Altman) | MAGA, Inc. | $5,000,000 | [Campaign Legal Center](https://campaignlegal.org/sites/default/files/2026-09/AI%20Case%20Study.pdf) |

*(Full 8-row verified political spending dataset in `data/political_spending_and_pacs.csv`.)*

### 3. Active Legislative Escalation & Threshold Gaps (`data/legislation_tracker.csv`)

| Bill | Jurisdiction | Status (Dec 12, 2026) | Stated Threshold | Official Primary Source |
| :--- | :--- | :--- | :--- | :--- |
| **SB 53** | California | Enacted (eff. Jan 1, 2026) | >10^26 FLOPs & >$500M rev | [CA Governor](https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/) |
| **SB 27** | California | Introduced Dec 7, 2026 | Blank in initial rollout | [CA Attorney General](https://oag.ca.gov/news/press-releases/attorney-general-bonta-sponsors-ai-bills-urgently-needed-respond-evolving-risks) |
| **AB 1** | California | Introduced Dec 7, 2026 | Frontier developers (TBD) | [CA Attorney General](https://oag.ca.gov/news/press-releases/attorney-general-bonta-sponsors-ai-bills-urgently-needed-respond-evolving-risks) |
| **TRACE Act** | U.S. Federal | Introduced Dec 9, 2026 | Foreign-adversary / high-risk models | [Rep. Gottheimer (.house.gov)](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) |

### 4. Quick Verification

Run the built-in validator locally before committing updates:

```bash
python3 scripts/verify.py
```

## Companion Modules (Updated 2026-12-14)
- **Operational & Liability Risk Bridge (Tier-1 Primary Sources):** [`docs/operational_and_liability_risk_bridge.md`](docs/operational_and_liability_risk_bridge.md)
- **Financial & Credit Companion Ledger (Public, 0 Staging Warnings):** [jprmemgpt/VerifyEverything-Finance](https://github.com/jprmemgpt/VerifyEverything-Finance)
