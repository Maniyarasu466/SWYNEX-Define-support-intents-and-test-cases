# Assumptions and limitations

- The exercise uses fictional practice data supplied for SWYNEX Task 1.
- The five supplied columns are preserved: case_id, intent, question, reference_answer, expected_action.
- case_id is treated as text, as specified in data-dictionary.csv.
- T01 uses supplied practice record CASE-0001.
- T02 and T03 are clearly labelled synthetic validation inputs because the validation guide requires empty-input and constraint-violation tests.
- The demonstration applies simple documented rules to the supplied intents. It is not a trained model, live chatbot, or production system.
- The constraint test abstains on a request for another user's record. No real account or personal data is accessed.
- Results in validation-results.csv are observed outputs from running support_assistant_demo.py in this local demonstration.
