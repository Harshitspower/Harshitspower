# Harshit | AI engineering for financial documents

I build software for finance and compliance teams at ComplyRelax. My work covers three questions that come up when a document reaches a reviewer: **Where did this figure come from? Which source supports the answer? What did the request cost?**

**[Open the live evidence desk](https://harshitspower.github.io/Harshitspower/)** · [Latest engineering checks](https://harshitspower.github.io/Harshitspower/#checks)

## CompanyAI in practice

Two reports can agree while displaying completely different numbers. In this three-document example, the financial statements and Board's Report agree after unit conversion. The Auditor's Report differs by **INR 50,000**. Open the case to generate the Office files, inspect the cited cells, and rerun the comparison.

[![Three fictional reports compared in INR. Financial statements and Board's Report agree at 6,250,000. Auditor's Report shows 6,200,000.](./assets/companyai-case.svg)](https://github.com/Harshitspower/companyai-document-intelligence)

[Run the CompanyAI case](https://github.com/Harshitspower/companyai-document-intelligence#run-the-case) · [Read the system architecture](https://github.com/Harshitspower/companyai-document-intelligence/blob/main/docs/architecture.md) · [Visit ComplyRelax AI](https://ai.complyrelax.com/)

## Selected projects

| Project | What you can verify |
| --- | --- |
| [CompanyAI Document Intelligence](https://github.com/Harshitspower/companyai-document-intelligence) · Python and JavaScript | Trace a difference back to its workbook cell or report table. Inspect the production P&L helper that checks whether a model-generated number appears in the visible rows. |
| [Retrieval Eval Lab](https://github.com/Harshitspower/retrieval-eval-lab) · Python | Compare two retrieval runs on identical questions. Find the query that regresses even as overall recall improves. |
| [LLM Usage Audit](https://github.com/Harshitspower/llm-usage-audit) · Python | Reconcile duplicate telemetry, distinct model responses, cached tokens and search charges against an explicit rate card. |
| [Streamed Review Client](https://github.com/Harshitspower/streamed-review-client) · JavaScript | Replay a report stream in seven-byte chunks. See how progress, partial text, interruption and completion appear to the client. |

The CompanyAI repository pairs a production code excerpt with a synthetic case. The three engineering labs are standalone reference implementations. Each project includes a command to reproduce its example and a GitHub Actions workflow to verify the code.

## Daily verification

[Browse AI Engineering Labs](https://github.com/Harshitspower/ai-engineering-labs/tree/main/projects) for small, tested tools with runnable examples. The first lab checks whether each claim in a report cites a known source. The hosted maintainer also updates the four featured projects and verifies the output shown in their guides.

[![Latest dated engineering check and daily case difference. Open the evidence desk for current results.](https://harshitspower.github.io/Harshitspower/daily-brief.svg)](https://harshitspower.github.io/Harshitspower/#checks)

Every morning a hosted workflow reruns the four projects and generates a new fictional case. On the evidence desk you can switch reporting periods, download the three source files and inspect the exact revisions that passed. [Read the maintainer](./agent/README.md) · [View run history](https://github.com/Harshitspower/Harshitspower/actions/workflows/portfolio.yml).
