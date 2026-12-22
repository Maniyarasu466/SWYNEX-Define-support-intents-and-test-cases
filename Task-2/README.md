# SWYNEX Task 2 – Integrate Model with Knowledge Base

## Project Overview
This project develops a simulated Support Knowledge Assistant.

## Objective
Retrieve relevant reference records and constrain answers to supplied evidence.

## Input Files
- practice-data.csv
- data-dictionary.csv
- mock-input.json
- validation-template.csv

## Main Intents
1. Password reset
2. Billing question
3. Unknown request

## Tools
- Python
- GitHub
- CSV
- JSON

## Workflow
1. Load the supplied knowledge base.
2. Retrieve relevant records.
3. Match the user question.
4. Return an evidence-based response.
5. Abstain when verified information is unavailable.
6. Validate the assistant.

## Assumptions
Only supplied fictional practice data is used.

## Limitations
The assistant cannot answer questions that are not supported by its knowledge base.