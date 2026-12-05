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

## Company Facts selection and caveats

| Internal metric | Standard US GAAP tag candidates |
| --- | --- |
| Revenue | `Revenues`, `RevenueFromContractWithCustomerExcludingAssessedTax` |
| Cash | `CashAndCashEquivalentsAtCarryingValue` |
| Net income or loss | `NetIncomeLoss` |
| Operating cash flow | `NetCashProvidedByUsedInOperatingActivities` |

The collector accepts USD points with `10-Q` or `10-K` forms and a usable end date. It sorts by end date and filing date, selects one metric-period point, and keeps a recent bounded series. Inspect the filing context if multiple facts share the same fiscal label. Fiscal years, full-year values and year-to-date flow periods may differ from discrete calendar quarters.

### Worked example

A synthetic series has cash balances of 120, 108 and 81 in consecutive comparable periods. The first ratio is `(108 - 120) / 120 = -0.10`. The second is `(81 - 108) / 108 = -0.25`. Compare these changes with the original reporting windows before calling the second observation exceptional. The default rolling detector requires more prior points than this example provides.

If a source reports operating cash flow of -15 in the selected period, the derived cash-burn amount is 15 in the same unit. If the flow is +15, no derived burn record is emitted. A burn observation measures recent flow. Management's runway, credit availability, obligations and remediation require separate evidence.

## Outcome evidence review

| Status | Evidence interpretation |
| --- | --- |
| Bankruptcy | Review proceeding type, filing date and which legal entity is named |
| Delisted | Check exchange, security identifier, and whether it was a suspension or completed delisting |
| Wound down | Resolve which business operations ended and whether the entity formally dissolved |
| Going concern | Read the scope and applicable period of the auditor or filing statement |
| Distress without failure | Review cash, losses or other signals without equating them to a terminal outcome |
| Unknown | Record what evidence would be needed to narrow the result |

A committed replay outcome illustrates how the dashboard displays an evidence-backed classification. It cannot establish actual bankruptcy or liquidation in live research. Keep recorded provenance and competing hypotheses intact when adapting reports.

## Verification workflow

1. Open a citation and confirm that it belongs to the run.
2. Check source date, publisher, excerpt and link.
3. Compare each financial token to its stated period, unit and company.
4. Read counterevidence and missing observations alongside the preferred explanation.
5. Retain uncertainty, including the possibility that cause is unresolved.
6. Keep disclosed and derived values identifiable after export.

Unit, currency and amount errors can pass a simple token membership check if the same tokens appear in unrelated context. Document the extracted tag, the transformation and the period comparability when reviewing research output.
