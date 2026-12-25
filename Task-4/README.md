# SWYNEX Task 4 – Deliver Tested Assistant

## 1. Project Objective
To develop and demonstrate a simulated Support Knowledge Assistant that provides verified answers using a supplied knowledge base.

## 2. Tools Used
- Python
- Google Colab
- GitHub
- CSV
- JSON

## 3. Input Files
- practice-data.csv
- data-dictionary.csv
- mock-input.json

## 4. Main Features
- Answer questions using verified reference answers.
- Display source citations using case IDs.
- Route billing questions to support.
- Abstain when no verified answer is available.
- Provide fallback responses for unsupported inputs.

## 5. Testing and Validation
The assistant will be tested using:
- Normal question
- Empty input
- Constraint-violating question

Expected and observed results will be recorded in validation-template.csv.

## 6. Assumptions
- All practice records are synthetic.
- Only supplied data is used.
- Answers must be supported by the knowledge base.

## 7. Limitations
- The assistant uses a limited practice dataset.
- It cannot answer questions outside the available knowledge base.
- It does not access real customer accounts.

## 8. Conclusion
This project demonstrates a tested support knowledge assistant with source citations, fallback responses, and documented limitations.

Evaluation results and validation evidence will be added after testing.