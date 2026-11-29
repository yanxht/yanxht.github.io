# Website audit

A standing process for judging `yanxht.github.io` before and after changes. It has
two layers, mechanical and human, and it is meant to be run incrementally until
the site reaches full readiness.

- `rubric.md` is the bar: the dimensions, the reader personas, and what full
  readiness looks like for each.
- `check.py` is the mechanical layer. It runs against a Jekyll build and reports
  facts, not taste: broken internal links, missing images, missing descriptions
  or social tags, empty alt text, banned terms, sitemap coverage.
- `report-YYYY-MM-DD.md` is the dated record of each run, with findings and the
  action taken on each.

## How to run

```bash
# from the repo root, after any content or design change
bundle exec jekyll build --destination /tmp/site-build
python3 _audit/check.py --site /tmp/site-build
```

`check.py` prints a summary and writes `_audit/report-<date>.md`. Read the report,
fix what the mechanical layer can see, then apply the rubric's human dimensions by
hand, or by walking each page in the personas below.

## Cadence

Run `check.py` on every design or content change. Revisit the full rubric
(human dimensions) before any milestone: publishing a new project, a job-search
push, or a redesign.
