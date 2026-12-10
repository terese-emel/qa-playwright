# Playwright test design

Use ISTQB techniques before writing Playwright tests. Keep each scenario linked to a requirement ID and preserve both positive and negative cases.

- Equivalence partitions and boundaries define input data.
- Decision tables cover combinations of rules.
- State transitions cover UI workflow changes.
- Use cases cover complete journeys.
- Error guessing and exploratory testing identify resilience risks.

Generate framework-neutral scenarios first, then implement them in Playwright. Do not weaken assertions or remove failing cases to make CI pass.
