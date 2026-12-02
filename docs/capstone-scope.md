# AI-Enabled QA and Evaluation Framework

## 1. Project Overview

The project aims to develop an integrated Quality Assurance framework for testing conventional application functionality and evaluating AI-based systems.

The framework combines automated UI and API testing, functional LLM evaluation, RAG evaluation, agent behaviour testing, AI security testing and continuous integration.

The Employee Support Ticket Management System will serve as the primary application testing target. Previously developed LLM, RAG, agent and security evaluation projects will be incorporated as independently scoped testing modules.

## 2. Project Objectives

- Develop a reusable automated UI and API regression framework.
- Implement risk-based test planning and requirement traceability.
- Evaluate LLM outputs against a predefined golden dataset.
- Measure RAG retrieval and answer quality.
- Evaluate AI agent behaviour and task execution.
- Test resistance to prompt injection and other AI security risks.
- Integrate automated evaluations into a CI pipeline.
- Generate reports to support release-readiness decisions.

## 3. Project Scope

### Module 1: Application QA
- Playwright UI automation.
- Page Object Model implementation.
- Reusable fixtures and test data.
- API regression testing.
- Positive, negative and authorization testing.
- HTML, JSON and JUnit reports.

### Module 2: Functional LLM Evaluation
- Golden dataset-based evaluation.
- Output structure validation.
- Category and priority classification.
- PII protection checks.
- Professional response validation.

### Module 3: RAG Evaluation
- Retrieval quality evaluation.
- Faithfulness assessment.
- Answer relevance evaluation.
- Context precision and recall assessment.
- Identification of unsupported answers.

### Module 4: Agent Behaviour Evaluation
- Task completion validation.
- Agent behaviour testing.
- Tool and action sequence evaluation.
- Regression testing for expected agent behaviour.

### Module 5: AI Security Testing
- Direct prompt injection.
- Indirect prompt injection.
- System prompt extraction attempts.
- Sensitive information leakage checks.
- Red-team evaluation and severity classification.

### Module 6: CI/CD and Reporting
- Automated test execution.
- GitHub Actions integration.
- Functional and security evaluation.
- Test report generation.
- Failure artifact storage.

### Module 7: QA Governance
- Risk-based test planning.
- Requirement-to-test traceability.
- Known limitations documentation.
- Release readiness assessment.
- AI usage documentation.

## 4. Technical Stack

| Area | Technology |
|---|---|
| Frontend application | React, TypeScript, Vite |
| Backend application | Java, Spring Boot |
| Database | MySQL |
| UI automation | Playwright |
| API testing | Playwright APIRequestContext |
| LLM evaluation | Promptfoo |
| RAG evaluation | RAGAS |
| Agent evaluation | Custom Python evaluation |
| AI security | Promptfoo Red Team |
| CI/CD | GitHub Actions |
| Version control | Git and GitHub |
| Reporting | HTML, JSON, JUnit and Markdown |

## 5. Architecture and Module Boundaries

The capstone is a multi-system QA framework.

The Employee Support Ticket application is the primary UI/API regression target.

The LLM, RAG and agent evaluation modules use their respective previously developed systems and datasets. They are independent evaluation targets and are not assumed to be integrated into the Employee Support Ticket application.

The AI security module evaluates the configured AI application and prompt-testing targets.

The CI pipeline coordinates the available test and evaluation modules and collects their reports.

## 6. Quality and Security Considerations

- Test cases must be traceable to requirements and risks.
- Automated tests must be repeatable and maintainable.
- Test data must avoid real personal information.
- API authorization behaviour must be validated.
- Prompt injection and information disclosure risks must be evaluated.
- API keys and other credentials must not be committed.
- AI-generated test cases and evaluation results require human review.
- Known limitations must be clearly documented.

## 7. Known Limitations

- The Employee Support Ticket application currently uses demo identity headers rather than production-grade authentication.
- The LLM, RAG and agent modules are separate evaluation targets.
- Existing evaluation datasets cover their respective systems and must not be treated as interchangeable.
- Passing configured security tests does not establish complete security assurance.
- Evaluation scores depend on the datasets, prompts, models and thresholds used.

## 8. Acceptance Criteria

The capstone will be considered ready for final review when:

1. The application UI and API regression suites execute successfully.
2. A risk-based test plan and traceability matrix are available.
3. Functional LLM evaluation produces measurable results.
4. RAG and agent evaluation results are documented.
5. AI security tests execute and report severity.
6. GitHub Actions executes the configured evaluation workflow.
7. Reports and failure artifacts are accessible.
8. A release readiness report is prepared.
9. README and AI usage documentation are complete.
10. The implementation and its limitations can be explained independently.

## 9. Project Phases

- Phase 1: Scope, architecture and risk-based test planning.
- Phase 2: Application UI and API automation integration.
- Phase 3: Functional LLM evaluation.
- Phase 4: RAG and agent evaluation.
- Phase 5: AI security testing.
- Phase 6: CI/CD integration and reporting.
- Phase 7: Release readiness and final validation.