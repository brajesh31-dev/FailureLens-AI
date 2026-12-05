# Financial methodology and research evidence

## Filing resolution

[Company search](../api/app/routes/companies.py) checks local companies and can consult the [SEC adapter](../api/app/providers/sec.py). CIK is the durable lookup key for fixtures and filings. Verify company identity before collecting public evidence, particularly when ticker or company names change.

[`_xbrl_points`](../api/app/graph/runner.py) maps selected company-facts tags into observations. Check denomination, filing accession, original tag, observation date and reporting period before interpreting a point. Exa provides discovery signals. Filing and disclosure provenance remains central to interpreting a financial measure.

## Measures

| Derived item | Calculation | Caveat |
| --- | --- | --- |
| Cash burn | Absolute value of negative operating cash flow | Positive flow produces no burn point |
| Period change | `(current - previous) / abs(previous)` | Adjacent sorted points can span gaps |
| Change from zero | Omit comparison | A zero denominator has undefined percentage change |
| Inflection | Rolling median absolute deviation of period changes | Baseline must have enough observations and nonzero MAD |

[`MetricPoint`](../api/app/analysis/metrics.py) retains the unit, period and evidence key. A derived observation is labeled separately from a disclosed amount. [Inflections](../api/app/analysis/inflections.py) use up to eight prior changes by default, require six prior changes, and threshold the absolute robust z-score at 3.0. Turning points direct a reader to investigate timing and possible contributors.

## Outcome and claim verification

[Outcome rules](../api/app/analysis/outcomes.py) prioritize bankruptcy, delisting, winding down and going-concern indicators. Independently inspect confidence and evidence verification. Financial pressure alone yields distress without demonstrated failure. The Carvana control fixture exercises that distinction.

```mermaid
flowchart LR
  Source --> Excerpt --> Evidence["Run evidence key"] --> Claim
  Claim --> Gate["Citation membership and numeric checks"]
  Gate --> Ledger --> Report
```

The [repository](../api/app/services/repository.py) maintains source hashes and evidence records. A short evidence key can recur in another run. Use the selected run identifier so it resolves in context. The [verification guard](../api/app/analysis/verification.py) rejects missing citations, unrecognized evidence and numeric tokens absent from cited snippets. Matching numbers can belong to different dates, entities or units, so inspect context before trusting an interpretation.

Read support and counterevidence together. [Comparison cases](../knowledge/README.md) are heuristics with explicit similarities and differences. Retain the synthetic disclosure in any shared fixture material.
