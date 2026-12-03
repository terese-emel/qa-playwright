# Flaky Test Analysis skill

This skill lives in `qa-playwright/.agents/skills/flaky-test-analysis/`. The repository already has a flaky-test analyzer agent and deterministic JUnit history script; the updated skill complements them. Runtime enforcement of the approval gate has not been tested. Keep the directory name and `SKILL.md` frontmatter name identical.

```text
flaky-test-analysis/
├── SKILL.md
├── README.md
├── references/
│   └── report.schema.json
└── templates/
    ├── report.md
    └── report.example.json
```

Example invocation: “Use flaky-test-analysis to investigate the intermittent appointment test in CI run 123. Read the available authorized evidence, propose a fix, and stop for my approval before making code changes. Produce Markdown and JSON reports.”

For orchestrator integration, pass an investigation ID, test identity, revision and authorized evidence references. Have the orchestrator enforce a read-only investigation stage and require explicit human approval before enabling scoped writes. Do not rely on the Markdown instructions alone as a security boundary.

The schema is JSON Schema Draft 2020-12. Rate values are fractions from 0 to 1 (0.1 = 10%). It validates report shape and selected status gates; it cannot verify genuine approval, actual CI execution, evidence integrity, cross-field arithmetic or runtime permissions. Enforce those separately. The sample JSON uses fictional data and is not an actual investigation.
