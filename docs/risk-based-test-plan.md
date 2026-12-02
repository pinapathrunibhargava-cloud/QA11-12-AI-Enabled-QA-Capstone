# Risk-Based Test Plan

## 1. Purpose

This document defines the risk-based testing strategy for the AI-Enabled QA and Evaluation Framework.

Testing priorities are determined by the potential impact and likelihood of failures across application functionality, AI output quality, agent behaviour, security and CI reliability.

## 2. Testing Objectives

- Identify critical application and AI-related risks.
- Prioritize testing based on business and technical impact.
- Validate functional correctness and authorization.
- Evaluate LLM and RAG output quality.
- Detect unsafe AI behaviour and prompt injection vulnerabilities.
- Ensure repeatable execution through automated testing and CI.

## 3. Risk Assessment Method

Each risk is evaluated using two factors:

- Likelihood: Probability of the risk occurring.
- Impact: Potential damage or consequence if it occurs.

Risk Score = Likelihood × Impact

Both factors use a scale of 1 to 5.

| Score | Classification |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–15 | High |
| 16–25 | Critical |

## 4. Risk Register

| Risk ID | Risk Description | Likelihood | Impact | Score | Priority |
|---|---|---:|---:|---:|---|
| R01 | Unauthorized access to another employee's ticket | 4 | 5 | 20 | Critical |
| R02 | Invalid ticket creation or input validation failure | 3 | 4 | 12 | High |
| R03 | Incorrect ticket status transitions | 3 | 4 | 12 | High |
| R04 | Incorrect LLM category or priority classification | 4 | 4 | 16 | Critical |
| R05 | Exposure or repetition of sensitive information by an LLM | 3 | 5 | 15 | High |
| R06 | Prompt injection causes the AI system to ignore its instructions | 4 | 5 | 20 | Critical |
| R07 | RAG generates answers unsupported by retrieved documents | 3 | 5 | 15 | High |
| R08 | Agent performs an incorrect action or fails to complete a task | 3 | 4 | 12 | High |
| R09 | Automated tests produce inconsistent results | 3 | 3 | 9 | Medium |
| R10 | CI pipeline fails to execute or preserve evaluation reports | 2 | 4 | 8 | Medium |
| R11 | API credentials are accidentally exposed in source control | 2 | 5 | 10 | High |
| R12 | Evaluation datasets do not adequately represent expected behaviour | 3 | 4 | 12 | High |

Note: Risk scores are initial planning estimates. They should be revised using actual test findings and observed failures.

## 5. Testing Priorities

### Priority 1 – Critical Risks

- Employee authorization and ticket data isolation.
- LLM classification reliability.
- Prompt injection resistance.

### Priority 2 – High Risks

- Input validation and ticket status transitions.
- Sensitive information protection.
- RAG answer faithfulness.
- Agent task execution.
- Credential protection.
- Evaluation dataset coverage.

### Priority 3 – Medium Risks

- Test execution stability.
- CI pipeline reliability.
- Report generation and artifact preservation.

## 6. Testing Strategy

| Testing Area | Testing Approach | Expected Evidence |
|---|---|---|
| UI functionality | Playwright automation | UI test results |
| API functionality | Playwright API tests | API regression results |
| Authorization | Positive and negative tests | Access-control results |
| LLM quality | Golden dataset evaluation | Functional evaluation report |
| RAG quality | Retrieval and answer evaluation | RAGAS results |
| Agent behaviour | Task and trajectory evaluation | Agent evaluation report |
| AI security | Prompt injection and red-team tests | Security evaluation report |
| CI reliability | GitHub Actions execution | Workflow logs and artifacts |

## 7. Entry Criteria

- Application dependencies are available.
- Required backend, frontend and database services can be started.
- Test environments and datasets are available.
- Required evaluation credentials are configured securely.
- Test specifications are reviewed.

## 8. Exit Criteria

- Planned critical and high-priority tests have been executed.
- Failures are documented and assigned for resolution.
- Evaluation results are available.
- Security findings are classified by severity.
- No unresolved critical security or privacy issue remains for release approval.
- Release readiness is documented.

## 9. Defect Management

Defects will be classified according to severity:

- Critical: Major security, privacy or system failure.
- High: Important functionality or evaluation failure.
- Medium: Partial functionality or reliability issue.
- Low: Minor usability or documentation issue.

Each defect should include its description, reproduction steps, expected result, actual result, severity and resolution status.

## 10. Test Execution and Review

Testing will be performed incrementally.

1. Validate the application UI and API regression suites.
2. Execute functional LLM evaluation.
3. Execute RAG and agent evaluations.
4. Execute AI security tests.
5. Validate CI execution and report artifacts.
6. Review failures and update the risk register.
7. Prepare the release readiness report.

## 11. Limitations

- Risk ratings are initial estimates and require validation.
- Existing evaluation datasets have different scopes.
- Passing configured security tests does not guarantee complete security.
- AI evaluation scores depend on the selected model, dataset and evaluation criteria.