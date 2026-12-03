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
│   └── evaluate_rag.py
│
├── agent-evaluation/
│
├── security-testing/
│   ├── promptfoo/
│   ├── results/
│   └── reports/
│
├── reports/
│
├── docs/
│
├── .env
└── .gitignore
```

The local `.env` file contains API credentials and is excluded from Git.

## Test Execution and Results

### 1. Application QA

Playwright tests cover UI workflows and API behavior.

- API tests: 15 passed
- UI tests, including the flaky-test regression: 21 passed
- Combined Chromium execution: 36 passed
- Full local cross-browser execution: 108 passed across Chromium, Firefox, and WebKit.
- TypeScript validation: passed.

The local Playwright worker count is capped at two to reduce resource contention during cross-browser execution.

### 2. Functional LLM Evaluation

The functional LLM suite evaluates ticket classification, priority assignment, response quality, JSON validity, and PII handling.

- Dataset: 30 test cases
- Passed: 28
- Failed: 2
- Pass rate: 93.33%
- Evaluation errors: 0

Individual test assertions provide the acceptance checks for the expected output.

### 3. RAG Evaluation

The RAG evaluation uses a leave-policy knowledge base and a 20-question evaluation dataset.

| Metric | Average |
|---|---:|
| Faithfulness | 87.72% |
| Answer relevancy | 90.23% |
| Context precision | 96.67% |
| Context recall | 88.33% |

Two individual metric values were unavailable because of Groq rate limits: one faithfulness value and one answer-relevancy value. The reported averages use valid scores.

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

**Evidence:** [Insert screenshot of functional LLM evaluation summary here.]

**Evidence:** [Insert screenshot of RAGAS metrics and agent evaluation results here.]

**Evidence:** [Insert screenshot of the 15/15 security evaluation result here.]

## Documentation

Additional project documentation is available under `docs/`:

- `capstone-scope.md` — project scope and technical specification
- `risk-based-test-plan.md` — risk-based test plan
- `requirements-traceability-matrix.md` — requirement-to-test traceability
- `security-testing-results.md` — security evaluation results
- `release-readiness-report.md` — release assessment
- `ai-usage-log.md` — AI tool usage and human contribution

## Known Limitations

1. The ticket application uses demo identity headers rather than production-grade authentication.
2. The functional LLM, RAG, agent, and security evaluation targets are separate components rather than one integrated production system.
3. The functional LLM suite has two failing cases in the recorded 30-case evaluation.
4. Two RAG metric values were unavailable because of API rate limits.
5. The GitHub Actions workflow currently runs Chromium; Firefox and WebKit were validated locally.
6. Security evaluation covers the defined test cases and does not establish complete security assurance.

## Release Assessment

The capstone demonstrates working functional automation, AI evaluation, security regression testing, and CI execution. Refer to `docs/release-readiness-report.md` for the evidence-based release assessment.