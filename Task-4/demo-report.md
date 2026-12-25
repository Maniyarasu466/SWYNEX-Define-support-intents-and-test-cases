# SWYNEX Task 4 – Demo and Evaluation Report

## 1. Project Overview
A simulated Support Knowledge Assistant using a synthetic CSV knowledge base.

## 2. Tools
- Python
- Google Colab
- GitHub
- CSV
- JSON

## 3. Assistant Features
- Provides answers from verified reference data.
- Displays case ID as a source citation.
- Routes billing questions to support.
- Abstains when no verified answer is found.
- Handles empty input.

## 4. Input
The assistant reads practice-data.csv.

## 5. Output
The assistant displays:
- Answer
- Action
- Source case ID

## 6. Testing
Four validation cases are planned:
1. Normal question
2. Empty input
3. Unknown question
4. Billing question

## 7. Limitations
- Uses exact question matching.
- Cannot understand different wording.
- Uses only the supplied synthetic dataset.
- Does not connect to real accounts.

## 8. Conclusion
The project demonstrates a basic support assistant with source citations, fallback responses and validation testing.