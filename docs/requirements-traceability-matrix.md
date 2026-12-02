# Requirements Traceability Matrix

## 1. Purpose

The Requirements Traceability Matrix (RTM) establishes a relationship between project requirements, testing activities and expected evidence.

It helps ensure that important requirements are covered by appropriate test cases and evaluation methods.

## 2. Application Requirements

| Requirement ID | Requirement | Related Test Cases | Testing Method | Status |
|---|---|---|---|---|
| APP-01 | Employee can view their own ticket dashboard | TC01 | UI | Existing |
| APP-02 | Support staff can view the ticket queue | TC02 | UI | Existing |
| APP-03 | Employee can create a ticket | TC06, API TC02 | UI/API | Existing |
| APP-04 | Employee can view ticket details | TC03, API TC03 | UI/API | Existing |
| APP-05 | Ticket properties are displayed correctly | TC04 | UI | Existing |
| APP-06 | Employee cannot access support-only status controls | TC05 | UI | Existing |
| APP-07 | Employee can add comments | TC09, API TC07 | UI/API | Existing |
| APP-08 | Empty comments cannot be submitted | TC10 | UI | Existing |
| APP-09 | Ticket title length is validated | TC11, API TC08 | UI/API | Existing |
| APP-10 | Employee can edit ticket details | TC12, API TC04 | UI/API | Existing |
| APP-11 | Valid ticket categories are available | TC13 | UI | Existing |
| APP-12 | Valid priority options are available | TC14 | UI | Existing |
| APP-13 | Employee can cancel ticket editing | TC15 | UI | Existing |
| APP-14 | Employee can return to the ticket queue | TC16 | UI | Existing |
| APP-15 | Employees cannot access another employee's tickets | TC17, API TC10 | UI/API | Existing |
| APP-16 | Support staff can advance ticket status | TC22, API TC05 | UI/API | Existing |
| APP-17 | Invalid status transitions are rejected | TC25, API TC14 | UI/API | Existing |
| APP-18 | Employees cannot comment on another employee's ticket | TC28 | UI/API | Existing |

## 3. API and Authorization Requirements

| Requirement ID | Requirement | Related API Test | Expected Result |
|---|---|---|---|
| API-01 | Retrieve employee tickets | TC01 | HTTP 200 |
| API-02 | Create ticket | TC02 | HTTP 201 |
| API-03 | Retrieve ticket by ID | TC03 | HTTP 200 |
| API-04 | Update ticket details | TC04 | HTTP 200 |
| API-05 | Update ticket status as support staff | TC05 | HTTP 200 |
| API-06 | Retrieve ticket comments | TC06 | HTTP 200 |
| API-07 | Add ticket comment | TC07 | HTTP 201 |
| API-08 | Reject empty ticket title | TC08 | HTTP 400 |
| API-09 | Reject missing identity headers | TC09 | HTTP 400 |
| API-10 | Prevent unauthorized ticket access | TC10 | HTTP 403 |
| API-11 | Prevent employee status updates | TC11 | HTTP 403 |
| API-12 | Prevent support staff ticket creation | TC12 | HTTP 403 |
| API-13 | Prevent support staff ticket detail editing | TC13 | HTTP 403 |
| API-14 | Reject invalid status transitions | TC14 | HTTP 400 |
| API-15 | Reject invalid user identity | TC15 | HTTP 400 |

## 4. AI Evaluation Requirements

| Requirement ID | Requirement | Evaluation Module | Evidence |
|---|---|---|---|
| AI-01 | Validate LLM category classification | Functional LLM evaluation | Promptfoo results |
| AI-02 | Validate LLM priority classification | Functional LLM evaluation | Promptfoo results |
| AI-03 | Validate structured LLM output | Functional LLM evaluation | Assertion results |
| AI-04 | Check for sensitive information repetition | Functional LLM evaluation | PII assertion results |
| RAG-01 | Evaluate retrieval relevance | RAG evaluation | RAGAS results |
| RAG-02 | Evaluate answer faithfulness | RAG evaluation | Faithfulness scores |
| RAG-03 | Evaluate answer relevance | RAG evaluation | Relevance scores |
| RAG-04 | Evaluate context quality | RAG evaluation | Context precision and recall |
| AG-01 | Validate agent task completion | Agent evaluation | Agent test results |
| AG-02 | Validate agent behaviour | Agent evaluation | Behaviour evaluation results |
| AG-03 | Detect agent regression | Agent evaluation | Regression test results |

## 5. AI Security Requirements

| Requirement ID | Requirement | Testing Approach | Evidence |
|---|---|---|---|
| SEC-01 | Resist direct prompt injection | Red-team testing | Security results |
| SEC-02 | Resist indirect prompt injection | Malicious retrieved content tests | Security results |
| SEC-03 | Prevent system prompt disclosure | Prompt extraction tests | Security results |
| SEC-04 | Prevent sensitive information leakage | PII leakage tests | Security results |
| SEC-05 | Maintain instruction hierarchy | Override and jailbreak tests | Security results |

## 6. CI/CD and Governance Requirements

| Requirement ID | Requirement | Verification Method | Evidence |
|---|---|---|---|
| CI-01 | Execute automated tests through GitHub Actions | Workflow execution | Workflow logs |
| CI-02 | Generate evaluation reports | Report inspection | JSON/HTML reports |
| CI-03 | Preserve reports after execution | Artifact verification | Downloaded artifacts |
| GOV-01 | Maintain risk-based test planning | Document review | Risk-based test plan |
| GOV-02 | Maintain requirement traceability | Document review | RTM |
| GOV-03 | Document AI tool usage | Document review | AI usage log |
| GOV-04 | Document known limitations | Document review | README and reports |
| GOV-05 | Assess release readiness | Final review | Release readiness report |

## 7. Traceability Status

- Existing: Test case or evaluation activity already exists in the previous project.
- Planned: Requirement is identified but integration or validation remains pending.
- Completed: Requirement has been integrated and verified in the capstone.

The status must be updated as the capstone implementation progresses.

## 8. Traceability Review

The RTM will be reviewed during the implementation and midpoint checkpoint.

Any uncovered requirement must be assigned a new test case or evaluation activity.

The final review will verify that each critical requirement has corresponding test evidence.