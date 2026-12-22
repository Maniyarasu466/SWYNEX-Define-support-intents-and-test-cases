import csv
import os

DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "practice-data.csv"
)


def load_knowledge_base():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def get_answer(question, records):
    if not question or not question.strip():
        return "ABSTAIN: No question provided."

    question = question.strip().lower()

    for record in records:
        stored_question = record["question"].strip().lower()

        if question == stored_question:
            if record["expected_action"] == "abstain":
                return (
                    f"ABSTAIN: {record['reference_answer']} "
                    f"Source: {record['case_id']}"
                )

            if record["expected_action"] == "route to support":
                return (
                    f"ROUTE TO SUPPORT: {record['reference_answer']} "
                    f"Source: {record['case_id']}"
                )

            return (
                f"ANSWER: {record['reference_answer']} "
                f"Source: {record['case_id']}"
            )

    return "ABSTAIN: No verified answer found in the knowledge base."


def main():
    records = load_knowledge_base()

    print("SWYNEX Support Knowledge Assistant")
    print("---------------------------------")

    question = input("Enter your question: ")
    print(get_answer(question, records))


if __name__ == "__main__":
    main()