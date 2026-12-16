# QA Playwright browser checks

[![CI](https://github.com/terese-emel/qa-playwright/actions/workflows/playwright.yml/badge.svg)](https://github.com/terese-emel/qa-playwright/actions/workflows/playwright.yml)

This project checks websites in a real browser with Playwright. It can open pages, click buttons, fill in forms, and confirm what a user sees.

It is the repository to open first for this portfolio: the examples show Playwright UI automation, Page Object Model structure, isolated synthetic data, and CI evidence in one small project.

## Architecture

Project knowledge and test conventions guide the suite, while CI runs framework-owned tests in parallel and aggregates normalized execution evidence for the coordinator. Visual baselines, synthetic data, and traceability checks are treated as reviewable quality gates.

The examples use a small grocery-price page and, optionally, a local copy of the Sauce Demo sample shop. The default tests use synthetic in-memory pages and do not need a running application or customer account.

## Run it

You need Node.js and npm.

```bash
npm ci
npx playwright install chromium
npm run lint
npm run format:check
npm run test:playwright
```

The default suite is self-contained. To run the optional Sauce Demo journey locally, start the pinned demo application in one terminal, then provide the demo credentials through environment variables in another:

```bash
bash scripts/start-demo-app.sh
DEMO_USER="..." DEMO_PASSWORD="..." npm run test:live-demo
```

The live-demo check is opt-in and is not required for the default suite. Never commit credentials; use the values supplied by the demo environment.

## What is checked

- A shopper can compare prices for an item.
- The page explains what happens when an item is missing.
- Important headings, buttons, labels, and status messages are visible.
- A sample-shop user can sign in, add a product, open the cart, and reach checkout.
- Failed runs save useful evidence such as a report, screenshot, or trace.

This is a foundation project, not a complete production test suite. More checks could cover permissions, unavailable stores, price changes, and different user roles.

## How the code is organized

```text
src/pages/             Page objects and locators
src/components/        Reusable UI component objects
src/fixtures/           Shared browser and API setup
src/helpers/            Focused reusable helper functions
src/lib/                Core libraries and contracts
src/utils/              Constants, types, and generic utilities
data/                   Synthetic test data and payloads
tests/e2e/              End-to-end browser journeys
tests/api/              API checks
tests/visual/           Visual regression checks
tests/smoke/            Fast smoke checks and setup
playwright/.auth/       Local session storage (ignored)
test-results/           Playwright artifacts (generated)
reports/                HTML and JUnit reports (generated)
config/                 Test conventions and requirement links
scripts/                Safety and coverage checks
docs/                   Design notes and best practices
```

Tests describe the user journey. Reusable page details stay in `src/pages/`, so a changed button or label can usually be fixed in one place.

For a quick review, start with `tests/e2e/grocery-compare.spec.ts` and `src/pages/GroceryComparePage.ts`. Then open `tests/e2e/saucedemo.demo.spec.ts` to see the end-to-end journey and `playwright.config.ts` to see browser projects, retries, reporters, traces, and screenshots.

## Automatic checks

GitHub Actions runs linting, formatting, browser tests, visual regression, requirement checks, and test-data safety checks for pull requests. The [Actions history](https://github.com/terese-emel/qa-playwright/actions) contains results and saved evidence.

The workflow runs the suite across four parallel shards, runs the visual gate against committed baselines, aggregates the Playwright blob and JUnit reports, and uploads failure evidence. The optional Sauce Demo journey runs only when both `DEMO_USER` and `DEMO_PASSWORD` are configured as GitHub Actions variables; otherwise the synthetic default suite remains runnable.

To create or review baselines, manually run the workflow with `update_visual_baselines` enabled, inspect the uploaded PNG artifact, and commit approved images under `visual-baselines/`.

The separate [`qa-orchestrator`](https://github.com/terese-emel/qa-orchestrator) project can start this workflow together with the other test projects. This project can also run by itself.

## Safety rules

Only made-up data belongs here. Do not add real personal information, production records, passwords, tokens, or unredacted screenshots. See [`AGENTS.md`](AGENTS.md) and [`docs/test-architecture.md`](docs/test-architecture.md) for the team rules.

Before requesting review, run the repository checks as well as the suite:

```bash
python3 scripts/validate_test_data.py --root .
python3 scripts/check_test_coverage.py
```

These checks validate the synthetic-data policy and declared requirement traceability; they are not substitutes for actual test execution.
