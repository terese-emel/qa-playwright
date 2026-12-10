# Visual Baselines

Playwright stores screenshot baselines here when `toHaveScreenshot()` runs for the first time.

## Updating snapshots

Re-generate all baselines:

```bash
npx playwright test --update-snapshots
```

Re-generate only the visual regression suite:

```bash
npx playwright test tests/visual-regression.playwright.ts --update-snapshots
```

## CI behaviour

The `playwright.yml` workflow runs Playwright on GitHub's Ubuntu runner so that
snapshots are created and compared in a consistent, headless environment. Use
the manual `update_visual_baselines` input to generate an artifact for review.

Baseline images committed to this directory are the source of truth. If a CI run
fails because a visual diff exceeds the configured threshold, trigger the
workflow with `update_visual_baselines` enabled, review the uploaded artifact,
and commit the approved baseline changes.
