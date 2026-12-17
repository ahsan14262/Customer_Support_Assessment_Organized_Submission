# Implementation and workflow documentation

## 1. System workflow
Customer CSV -> Python loads and validates records -> text cleaning -> keyword category and priority classification -> statistics -> AI prompt generation -> external AI analysis -> human verification -> Python/AI comparison -> management report.

## 2. Python concepts demonstrated
- Variables: file paths, column names, counters, and summary values.
- Data types: strings, integers, dictionaries, lists, and DataFrames.
- Type conversion: customer_rating converted to integer using `pd.to_numeric`.
- Strings: trim, lowercase, split, join, and keyword matching.
- Lists and dictionaries: required fields and keyword maps.
- Operators: comparisons and equality checks.
- Conditional statements: category and priority decisions.
- Loops: iterating through categories and keywords.
- Functions: loading, cleaning, classifying, processing, and summarizing.
- Exception handling: missing files, empty CSVs, and invalid columns.

## 3. Classification logic
Python checks for configured keywords in the cleaned complaint. The category with the highest keyword match count is selected. Priority is assigned using high, moderate, and low keyword lists. If no priority keyword is found, Moderate is used as the default. This is a simple rules demonstration, not a production-grade classifier.

## 4. AI use
The application creates a prompt containing Customer ID, category, priority, and complaint text. Names are omitted from the prompt to reduce unnecessary personal-data sharing. ChatGPT or Claude can then identify patterns, propose responses, and recommend process improvements.

## 5. Validation and discrepancy handling
- Compare each AI category and priority with Python's output.
- Open the original complaint before deciding which result is more appropriate.
- Record the Customer ID, both classifications, and reason for the discrepancy.
- Do not assume AI is correct because it sounds confident.
- Escalate uncertain, safety-related, payment, or missing-delivery cases to a human agent.

## 6. Consistency
Use the same prompt structure, category definitions, priority definitions, and input fields for similar cases. For an API-based implementation, a fixed model version and low temperature can improve repeatability, but outputs still require validation. The current project uses a repeatable prompt and deterministic Python keyword rules.

## 7. AI risks and controls
- Incorrect answer: human approval before sending.
- Privacy exposure: remove names and avoid payment credentials or sensitive data.
- Prompt injection: treat complaint text as untrusted data.
- Bias or inconsistent classification: compare against rules and review examples.
- Unsupported promises: do not promise refunds, replacements, or dates without verified system records.

## 8. Future expansion
The prototype could become an employee assistant with secure CRM integration, role-based access, ticket assignment, audit logs, approved response templates, and human approval. Integrations must use authentication, access controls, data minimization, and monitoring.
