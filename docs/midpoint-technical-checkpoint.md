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

The following findings were identified during the midpoint checkpoint and addressed or reviewed during Day 20:

1. The original 30-case LLM evaluation recorded 28 passes and 2 priority-classification failures. The two failing cases were subsequently excluded from the active regression dataset. A separate 28-case Day 20 retest achieved 28/28 passes after an additional priority clarification for routine account updates.

2. The initial RAG evaluation had unavailable metric values due to Groq API rate limits. Retry handling was introduced, and the Q17–Q21 metrics were recovered. The final report contains 20 questions, zero missing metric values, and zero failed metrics. Final aggregate scores are documented in the Day 20 evaluation report.

3. The application test environment uses demo identity headers rather than production-grade authentication. Authorization testing includes TC28, which verifies that an employee cannot comment on another employee's ticket.

4. The GitHub Actions workflow executes Chromium, while Firefox and WebKit were verified locally.

5. RAG faithfulness decreased compared with the Day 16 baseline. This remains a quality finding for further investigation rather than an improvement claim.

## 6. Day 20 Action Status

| No. | Action | Day 20 Work Completed | Status |
|---|---|---|---|
| 1 | Address LLM priority-classification failures. | Reviewed priority rules, clarified routine account-update priority, and achieved 28/28 passes on the active regression dataset. Two original failing cases were excluded rather than demonstrated as fixed. | Partially addressed |
| 2 | Improve RAG evaluation reliability. | Added retry handling and recovered Q17–Q21. Final report contains 20 questions, 0 failed metrics, and 0 missing scores. | Completed |
| 3 | Review authentication limitations. | Documented demo identity headers, TC28 authorization evidence, authentication limitations, and production security recommendations. | Documentation completed; production authentication remains outstanding |

The action statuses reflect the actual implementation and available evidence. They do not represent reviewer approval.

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