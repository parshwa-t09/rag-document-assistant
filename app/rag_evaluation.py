
import time
from app.llm_service import generate_answer


test_cases = [
    {
        "question": "How many vacation days do I get?",
        "expected": "24"
    },
    {
        "question": "Can I work from home?",
        "expected": "twice"
    },
    {
        "question": "What is the notice period?",
        "expected": "60"
    },
    {
        "question": "How many sick leaves are provided?",
        "expected": "12"
    },
    {
        "question": "What is the CEO's salary?",
        "expected": "not available"
    }
]

passed = 0
total_time = 0

for test in test_cases:

    start_time = time.perf_counter()

    answer = generate_answer(test["question"])

    duration = time.perf_counter() - start_time
    total_time += duration

    success = test["expected"].lower() in answer.lower()

    if success:
        passed += 1

    print("\n" + "=" * 60)
    print("Question:", test["question"])
    print("Answer:", answer)
    print("Expected:", test["expected"])
    print("Result:", "PASS" if success else "FAIL")
    print(f"Response time: {duration:.2f} seconds")


accuracy = (passed / len(test_cases)) * 100

print("\n" + "=" * 60)
print("EVALUATION SUMMARY")
print("Total tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", len(test_cases) - passed)
print(f"Keyword match rate: {accuracy:.2f}%")
print(f"Average latency: {total_time / len(test_cases):.2f}s")
