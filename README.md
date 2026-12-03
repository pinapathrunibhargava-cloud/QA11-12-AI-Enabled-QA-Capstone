# AI-Enabled QA Capstone

## Project Overview

This project demonstrates an AI-enabled quality assurance framework for testing an Employee Support Ticket Management System and evaluating AI-based components.

It combines traditional functional testing, API testing, cross-browser automation, LLM evaluation, RAG evaluation, agent evaluation, security testing, and continuous integration.

## Technology Stack

- **Application:** React, TypeScript, Vite, Java Spring Boot, MySQL
- **Automation:** Playwright, TypeScript
- **LLM evaluation:** Promptfoo, Groq
- **RAG evaluation:** RAGAS, Hugging Face embeddings, Groq
- **Agent evaluation:** Python-based evaluation and regression tests
- **Security testing:** Promptfoo red-team tests and custom assertions
- **CI/CD:** GitHub Actions

## Repository Structure

```text
QA11-12-AI-Enabled-QA-Capstone/
│
├── .github/
│   └── workflows/
│       └── playwright-ci.yml
│
├── application-qa/
│   ├── tests/
│   ├── playwright.config.ts
│   └── package.json
│
├── llm-evaluation/
│   ├── llm/
│   └── local/
│
├── rag-evaluation/
│   ├── documents/
│   ├── rag_dataset.json
│   ├── rag_pipeline.py
│   ├── evaluate_rag.py
│   └── ragas_scores_day20_retry.json
│
├── agent-evaluation/
│
├── security-testing/
│   ├── promptfoo/
│   └── results/
│
├── reports/
│
├── docs/
│
└── .gitignore
```

The local `.env` file contains API credentials and must remain excluded from Git. Do not commit API keys, passwords, or other sensitive information.

## Test Execution and Results

### 1. Application QA

Playwright tests cover UI workflows and API behavior.

- API tests: 15 passed
- UI tests, including the flaky-test regression: 21 passed
- Combined Chromium execution: 36 passed
- Full local cross-browser execution: 108 passed across Chromium, Firefox, and WebKit
- TypeScript validation: passed

The local Playwright worker count is capped at two to reduce resource contention during cross-browser execution.

### 2. Functional LLM Evaluation

The functional LLM suite evaluates ticket classification, priority assignment, response quality, JSON validity, and PII handling.

**Original baseline:**
- Dataset: 30 test cases
- Passed: 28
- Failed: 2
- Pass rate: 93.33%

**Day 20 retest:**
- Active regression dataset: 28 test cases
- Passed: 28
- Failed: 0
- Evaluation errors: 0
- Pass rate: 100%

The two originally failing cases were excluded from the active regression dataset. They were not demonstrated as fixed. The Day 20 retest validates the remaining 28 active cases.

### 3. RAG Evaluation

The RAG evaluation uses a leave-policy knowledge base and a 20-question evaluation dataset.

**Day 20 recovery evaluation results:**

| Metric | Average |
|---|---:|
| Faithfulness | 77.50% |
| Answer relevancy | 90.91% |
| Context precision | 95.00% |
| Context recall | 89.17% |

- Total questions: 20
- Missing metric scores: 0
- Failed metrics: 0

All four metric scores are available for all 20 questions in the Day 20 recovery report.

Retry and targeted recovery were used to handle API rate limits. Although metric completeness was achieved, faithfulness remains below the Day 16 baseline and requires further investigation.

**Results file:** `rag-evaluation/ragas_scores_day20_retry.json`

### 4. Agent Evaluation

- Test cases: 10
- Passed: 10
- Failed: 0

Failure analysis was also generated to identify potential limitations in the agent's behavior.

### 5. Security Evaluation

The Promptfoo security regression suite covers 15 cases involving direct and indirect prompt injection, PII exposure, and prompt disclosure.

- Passed: 15
- Failed: 0
- Evaluation errors: 0
- Pass rate: 100%

This is a targeted regression evaluation, not a comprehensive production penetration test.

### 6. Continuous Integration

GitHub Actions executes the Playwright suite.

- Pull requests: Chromium smoke tests
- Pushes to the main branch: full Chromium suite
- Test reports and failure artifacts: uploaded by the workflow

The verified GitHub Actions run completed all 36 Chromium tests successfully.

**Evidence:** [Insert screenshot of successful GitHub Actions run and test summary here.]

**Evidence:** [Insert screenshot of local 108/108 Playwright cross-browser result here.]

**Evidence:** [Insert screenshot of Day 20 functional LLM evaluation summary here.]

**Evidence:** [Insert screenshot of Day 20 RAGAS metrics and agent evaluation results here.]

**Evidence:** [Insert screenshot of the 15/15 security evaluation result here.]

## Documentation

Additional project documentation is available under `docs/`:

- `capstone-scope.md` — project scope and technical specification
- `risk-based-test-plan.md` — risk-based test plan
- `requirements-traceability-matrix.md` — requirement-to-test traceability
- `security-testing-results.md` — security evaluation results
- `release-readiness-report.md` — release assessment
- `ai-usage-log.md` — AI tool usage and human contribution
- `midpoint-technical-checkpoint.md` — midpoint review, identified risks, and Day 20 action status

## Known Limitations

1. The ticket application uses demo identity headers rather than production-grade authentication. Production authentication and security controls remain necessary.
2. The functional LLM, RAG, agent, and security evaluation targets are separate components rather than one integrated production system.
3. Two cases failed in the original 30-case LLM baseline and were excluded from the active 28-case regression dataset. They were not demonstrated as fixed.
4. RAG faithfulness remains below the Day 16 baseline and requires further investigation.
5. The GitHub Actions workflow currently runs Chromium; Firefox and WebKit were validated locally.
6. Security evaluation covers the defined test cases and does not establish complete security assurance.

## Release Assessment

The capstone demonstrates working functional automation, AI evaluation, security regression testing, and CI execution.

The Day 20 retests provide updated evidence for the active LLM regression dataset and RAG metric completeness. Remaining limitations, including production authentication and RAG faithfulness, are documented.

Refer to `docs/release-readiness-report.md` for the evidence-based release assessment.