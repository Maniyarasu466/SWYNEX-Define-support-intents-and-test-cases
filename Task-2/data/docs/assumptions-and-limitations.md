# Assumptions and Limitations

## Assumptions
1. The project uses only supplied fictional practice data.
2. The knowledge base is stored in a CSV file.
3. Questions are matched with existing knowledge-base questions.
4. Answers must come only from verified reference records.
5. Unknown or unsupported questions must be rejected.

## Design Decisions
1. Python is used to build the assistant.
2. CSV is used to store knowledge-base records.
3. Exact question matching is used for retrieval.
4. Each answer includes its source case ID.
5. Requests marked for abstention are not answered.

## Limitations
1. The demo does not use a trained AI language model.
2. It supports exact question matching only.
3. It may not recognize differently worded questions.
4. It cannot answer questions outside the supplied knowledge base.
5. It uses fictional data and is not connected to real support systems.

## Safety
The assistant does not disclose another user's records.
It abstains when verified information is unavailable.