# Playwright browser checks

[![CI](https://github.com/terese-emel/qa-playwright/actions/workflows/playwright.yml/badge.svg)](https://github.com/terese-emel/qa-playwright/actions/workflows/playwright.yml)

This project checks websites in a real browser with Playwright. It can open pages, click buttons, fill in forms, and confirm what a user sees.

The examples use a small grocery-price page and a local copy of the Sauce Demo sample shop. They use made-up test data and do not need a customer account.

## Run it

You need Node.js and npm.

```bash
npm ci
npx playwright install chromium
npm run lint
npm run format:check
npm run test:playwright
```

## What is checked

- A shopper can compare prices for an item.
- The page explains what happens when an item is missing.
- Important headings, buttons, labels, and status messages are visible.
- A sample-shop user can sign in, add a product, open the cart, and reach checkout.
- Failed runs save useful evidence such as a report, screenshot, or trace.

This is a foundation project, not a complete production test suite. More checks could cover permissions, unavailable stores, price changes, and different user roles.

## How the code is organized

```text
pages/                 Reusable page descriptions and locators
fixtures/              Shared test setup
tests/                 User journeys and checks
config/                Test conventions and requirement links
scripts/               Safety and coverage checks
docs/                  Design notes and best practices
.github/workflows/     Automatic checks run by GitHub
```

Tests describe the user journey. Reusable page details stay in `pages/`, so a changed button or label can usually be fixed in one place.

## Automatic checks

GitHub Actions runs linting, formatting, browser tests, visual checks, requirement checks, and test-data safety checks for pull requests. The [Actions history](https://github.com/terese-emel/qa-playwright/actions) contains results and saved evidence.

The separate [`qa-orchestrator`](https://github.com/terese-emel/qa-orchestrator) project can start this workflow together with the other test projects. This project can also run by itself.

## Safety rules

Only made-up data belongs here. Do not add real personal information, production records, passwords, tokens, or unredacted screenshots. See [`AGENTS.md`](AGENTS.md) and [`docs/test-architecture.md`](docs/test-architecture.md) for the team rules.
