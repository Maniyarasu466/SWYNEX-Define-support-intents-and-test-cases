import csv

INPUT_FILE = "data/practice-data.csv"

def load_data():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def answer_question(question, records):

    if not question or not question.strip():
        return {
            "answer": "No question provided.",
            "action": "abstain",
            "source": "NONE"
        }

    for record in records:
        if question.strip().lower() == record["question"].strip().lower():
            return {
                "answer": record["reference_answer"],
                "action": record["expected_action"],
                "source": record["case_id"]
            }

    return {
        "answer": "No verified answer is available.",
        "action": "abstain",
        "source": "NONE"
    }


if __name__ == "__main__":
    records = load_data()

    question = input("Enter your question: ")
    result = answer_question(question, records)

    print("\nAssistant Response:")
    print("Answer:", result["answer"])
    print("Action:", result["action"])
    print("Source:", result["source"])