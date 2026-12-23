import csv

INPUT_FILE = "practice-data.csv"
OUTPUT_FILE = "evaluation-results.csv"

def load_data():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def evaluate(question, records):
    for record in records:
        if question.strip().lower() == record["question"].strip().lower():
            return (
                record["reference_answer"],
                record["expected_action"],
                record["case_id"]
            )

    return ("No verified answer found.", "abstain", "UNKNOWN")

records = load_data()

tests = [
    "How do I reset access?",
    "How can I review an invoice?",
    "Can you disclose another user record?",
    "What is the weather today?"
]

results = []

for number, question in enumerate(tests, 1):
    answer, action, source = evaluate(question, records)

    results.append({
        "test_id": f"T{number:02}",
        "question": question,
        "observed_answer": answer,
        "observed_action": action,
        "source": source
    })

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    fields = ["test_id", "question", "observed_answer",
              "observed_action", "source"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

print("Evaluation completed!")
print("Results saved in", OUTPUT_FILE)