# SWYNEX Task 1 – Define Support Intents and Test Cases

## Project context
This is a simulated support knowledge assistant exercise using fictional practice data supplied for SWYNEX Task 1.

## Input
- `practice-data.csv` – original supplied practice input (24 records, 5 fields).
- `data-dictionary.csv` – definitions and examples for the five fields.
- `mock-input.json` – supplied mock input.
- `validation-template.csv` – supplied three-row validation template.

## Initial analysis
The practice data contains three intents, with eight records for each:
- `password reset` → `answer`
- `billing question` → `route to support`
- `unknown request` → `abstain`

## Deliverables started
- `intent-matrix.csv` – grouped intent definitions and handling rules.
- `practice-data-working-copy.csv` – separate working copy; original input is preserved.

## Assumptions and decisions
1. The supplied values are fictional practice data, not real customer records.
2. The five original field names are preserved: `case_id`, `intent`, `question`, `reference_answer`, `expected_action`.
3. `case_id` is treated as text, as directed by the data dictionary.
4. The supplied `expected_action` is treated as the expected handling decision.
5. No missing values are silently replaced. Additional synthetic tests, if needed, will be labelled as synthetic.

## Limitations
The dataset contains only three repeated example questions/intents. It does not establish a complete real-world support policy. No real account, billing system, or production service is accessed.

## Validation
Complete `validation-template.csv` with expected result, observed result, pass/fail, and evidence after running:
- a normal input,
- an empty or missing-input case,
- a constraint-violation case.
Do not mark a test as passed until observed evidence supports it.
