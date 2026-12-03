import json
from pathlib import Path
from ticket_agent import TicketSupportAgent

BASE_DIR = Path(__file__).resolve().parent

TEST_CASES_PATH = BASE_DIR / "ticket_test_cases.json"
OUTPUT_PATH = BASE_DIR / "ticket_agent_results.json"

def main():

    with open(TEST_CASES_PATH, "r", encoding="utf-8") as file:
        test_cases = json.load(file)

    agent = TicketSupportAgent()

    results = []
    passed = 0
    failed = 0

    print("\n========== TICKET AGENT EVALUATION ==========\n")

    for test in test_cases:

        actual = agent.process_ticket(test["ticket"])

        category_match = (
            actual["category"] == test["expected_category"]
        )

        priority_match = (
            actual["priority"] == test["expected_priority"]
        )

        status = "PASS" if category_match and priority_match else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        result = {
            "test_id": test["id"],
            "ticket": test["ticket"],
            "expected_category": test["expected_category"],
            "actual_category": actual["category"],
            "expected_priority": test["expected_priority"],
            "actual_priority": actual["priority"],
            "status": status,
            "trajectory": actual["trajectory"],
            "response": actual["response"]
        }

        results.append(result)

        print(f"\n{test['id']} - {status}")
        print("Ticket:", test["ticket"])
        print("Expected:", test["expected_category"], "/", test["expected_priority"])
        print("Actual:", actual["category"], "/", actual["priority"])
        print("Trajectory:", " -> ".join(actual["trajectory"]))

    total = len(test_cases)
    accuracy = (passed / total) * 100 if total else 0

    output = {
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "accuracy_percentage": accuracy,
        "results": results
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    print("\n========== FINAL RESULTS ==========")
    print("Total tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print("Accuracy:", f"{accuracy:.2f}%")
    print("\nResults saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    main()