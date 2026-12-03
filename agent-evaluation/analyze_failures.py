import json
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent

INPUT_PATH = BASE_DIR / "ticket_agent_results.json"
OUTPUT_PATH = BASE_DIR / "failure_analysis.json"


def main():

    with open(INPUT_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    failures = []

    for result in data["results"]:

        if result["status"] == "FAIL":

            reasons = []

            if result["expected_category"] != result["actual_category"]:
                reasons.append("Ticket classification mismatch")

            if result["expected_priority"] != result["actual_priority"]:
                reasons.append("Priority assignment mismatch")

            failures.append({
                "test_id": result["test_id"],
                "ticket": result["ticket"],
                "reasons": reasons,
                "expected_category": result["expected_category"],
                "actual_category": result["actual_category"],
                "expected_priority": result["expected_priority"],
                "actual_priority": result["actual_priority"]
            })

    reason_counts = Counter(
        reason
        for failure in failures
        for reason in failure["reasons"]
    )

    analysis = {
        "total_tests": data["total_tests"],
        "total_failures": len(failures),
        "failure_types": dict(reason_counts),
        "failed_test_details": failures,
        "root_cause_notes": [
            {
                "area": "Classification logic",
                "possible_cause": "Keyword-based rules may misclassify tickets containing multiple categories.",
                "recommendation": "Improve classification rules and test ambiguous ticket descriptions."
            },
            {
                "area": "Priority assignment",
                "possible_cause": "Fixed keywords may miss urgency expressed in other ways.",
                "recommendation": "Improve priority detection and test additional urgency expressions."
            },
            {
                "area": "Tool integration",
                "possible_cause": "The simulated agent does not connect to an actual ticket-management tool.",
                "recommendation": "Integrate and test ticket creation, assignment and status-update tools."
            }
        ]
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(analysis, file, indent=4)

    print("\n========== FAILURE ANALYSIS ==========")
    print("Total tests:", data["total_tests"])
    print("Total failures:", len(failures))
    print("Failure types:", dict(reason_counts))

    if failures:
        print("\nFailed test details:")
        for failure in failures:
            print(failure)
    else:
        print("\nNo failures detected in the current test cases.")
        print("Potential limitations are documented for further testing.")

    print("\nAnalysis saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    main()