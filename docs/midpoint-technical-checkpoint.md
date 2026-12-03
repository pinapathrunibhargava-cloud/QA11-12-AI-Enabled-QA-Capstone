# Day 19 – Midpoint Technical Checkpoint

## 1. Concept Understanding

A midpoint technical checkpoint is a review conducted during capstone development to identify design, functionality, quality, and security issues before final completion.

The purpose is to verify that the project specification is available, the core application flow works, the test plan is established, and governance risks are documented.

The checkpoint also establishes clear priorities for the remaining development and hardening work.

## 2. Checkpoint Objective

To review the current state of the AI-Enabled QA Capstone, validate its implementation evidence, identify outstanding issues, and agree on three priority actions for Day 20.

## 3. Project Review

| Review Area | Evidence | Current Status |
|---|---|---|
| Project specification | `docs/capstone-scope.md` | Prepared |
| Core application functionality | Playwright cross-browser results | 108/108 passed |
| CI execution | GitHub Actions | 36/36 passed |
| Risk-based test plan | `docs/risk-based-test-plan.md` | Prepared |
| Requirements traceability | `docs/requirements-traceability-matrix.md` | Prepared |
| AI evaluation | LLM, RAG, and agent evaluation results | Completed with documented findings |
| Security testing | `docs/security-testing-results.md` | 15/15 passed |
| Governance risks | Risk plan and release-readiness report | Documented |

## 4. Core Flow Demonstration

The Employee Support Ticket Management System was selected as the primary application for the capstone.

The core workflow selected for demonstration includes:

1. Accessing the application using the available demo setup.
2. Creating a support ticket.
3. Verifying ticket creation.
4. Viewing tickets through the support dashboard.
5. Updating and verifying ticket status.

Automated Playwright tests provide additional verification of application UI and API behavior.

## 5. Identified Issues and Risks

The following findings were identified during the checkpoint preparation:

1. Two functional LLM evaluation cases failed because of priority-classification mismatches.
2. Two RAG metric values were unavailable because of Groq token-rate limits.
3. The application uses demo identity headers rather than production-grade authentication.
4. The current GitHub Actions workflow executes Chromium, while Firefox and WebKit were verified locally.

These findings are documented for transparent review and prioritization.

## 6. Proposed Top Three Day 20 Actions

| No. | Action | Planned Resolution | Proposed Owner | Priority |
|---|---|---|---|---|
| 1 | Address two LLM priority-classification failures. | Review priority rules and validate the identified regression cases. | QA / LLM Evaluation | High |
| 2 | Improve RAG evaluation reliability. | Add suitable rate-limit recovery or targeted evaluation for unavailable metrics. | RAG Evaluation | Medium |
| 3 | Review application authentication limitations. | Strengthen authorization-related test evidence and document production authentication requirements. | Application / Security QA | High |

These are proposed actions and should be confirmed or updated during the checkpoint review.

## 7. Reviewer Agreement

**Reviewer Name:** __________________________________

**Review Date:** __________________________________

**Specification approved:** Yes / No

**Core application flow demonstrated:** Yes / No

**Test plan reviewed:** Yes / No

**Governance risks reviewed:** Yes / No

### Final Agreed Actions

| No. | Reviewer-approved action | Owner | Target |
|---|---|---|---|
| 1 | __________________________________ | __________________ | Day 20 |
| 2 | __________________________________ | __________________ | Day 20 |
| 3 | __________________________________ | __________________ | Day 20 |

**Critical issue identified:** Yes / No

**If yes, owner and resolution plan:**
__________________________________________________

**Reviewer comments:**

__________________________________________________

__________________________________________________

**Checkpoint Decision:** Pass / Needs Further Action

## 8. Conclusion

The capstone has an established project specification, a working automated application test suite, a risk-based test plan, requirements traceability, AI evaluation results, and documented governance risks.

The midpoint checkpoint is intended to confirm these deliverables with the reviewer and establish three agreed actions for Day 20.

Final checkpoint approval and action agreement must be recorded after the reviewer completes the assessment.