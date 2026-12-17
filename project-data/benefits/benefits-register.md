# Benefits Register
<!-- sync:start -->
> **Last synced with Excel:** 2026-12-17T13:39:08+00:00 (markdown -> Excel)
> Source: `project-data-excel/benefits-register.xlsx` (saved 2026-12-17T13:39:08+00:00, sha256 6d22a90a817b). Do not edit by hand; edit the workbook and refresh (`/sync-data`).
<!-- sync:end -->

> **DUMMY DATA** (Project Gateway Switch). No benefits are realised before cutover (2027-03-27), so Actual is "—" for now.

| ID | Benefit | Measure | Baseline | Target | Forecast | Actual | Owner | Realisation date | Status |
|---|---|---|---|---|---|---|---|---|---|
| B-001 | Lower payment processing cost | Blended cost per transaction (GBP) | 0.42 | 0.31 | 0.32 | — | Lena Fischer | 2027-06-30 (after PayLink decommission) | At risk (corrected 2026-11-17 from On track: forecast 0.32 is 0.01 short of target 0.31; volume tier assumption AS-004 still open) |
| B-002 | Higher authorisation rate | % of attempted transactions approved | 91.5% | 93.5% | 93.0% | — | Dev Patel | 2027-06-30 | At risk (3DS2 issue I-002 may hold the uplift back) |
| B-003 | Faster settlement | Days from transaction to funds received | T+3 | T+1 | T+1 | — | Omar Haddad | 2027-04-30 | On track |
| B-004 | Better platform availability | Gateway downtime, minutes per year | 480 | 120 | 150 | — | Dev Patel | 2027-12-31 (12 months of data needed; see note 6) | At risk (corrected 2026-11-17 from On track: forecast 150 min is 30 min above target 120; date gives under 12 months of post-cutover data) |
| B-005 | Lower manual reconciliation effort | Finance FTE-days per month | 22 | 8 | 10 | — | Omar Haddad | 2027-06-30 | At risk (reconciliation build behind plan, I-004) |
| B-006 | Annual cost saving (financial) | £k per year, run-rate | 0 | 540 | 480 | — | Priya Raman | 2027-12-31 | At risk (forecast about £60k below target) |

## Notes
- B-006 is stated to be derived from B-001 at an assumed 18m transactions a year. The volume figure is an assumption to validate with Finance. **It does not reconcile (review 2026-11-17):** 18m x (0.42 - 0.31) = GBP 1,980k against a B-006 target of 540k; 18m x (0.42 - 0.32) = GBP 1,800k against a forecast of 480k; the stated gap of 60k compares with 180k implied by 18m x 0.01. Back-solving gives about 4.9m (target) and 4.8m (forecast) transactions, which differ from each other and from 18m. The true volume is not in project-data and is not assumed here. Treat B-006 figures as unvalidated until Finance confirms the volume and whether B-006 is net of other items (for example NovaPay licence/run costs or PayLink run-cost saving, which is not in the budget).
- Benefits are measured against the baseline period Nov 2025–Oct 2026.
- Status rule applied (2026-11-17): a benefit whose forecast misses target is At risk (Amber). No benefit tolerance is defined in the charter, so none is Red.
- Counts after review: On track 1 (B-003), At risk 5 (B-001, B-002, B-004, B-005, B-006), Off track 0. The 2026-11-14 status report says three of six at risk and should be updated.
- Charter traceability: B-001, B-002, B-003 map to objectives 2, 3, 4. B-004, B-005, B-006 have no charter objective (B-006 is the financial expression of B-001); confirm with the sponsor whether to add them. Objectives 1 and 5 are delivery outcomes, not benefits.
- Timing: B-003 (2027-04-30) falls about 5 weeks after cutover 2027-03-27 and relies on settlement data in that window. B-001 and B-006 depend on PayLink decommission (2027-06-30); B-006 is dated 2027-12-31 while B-001 is 2027-06-30, so confirm the run-rate basis. Schedule tolerance on cutover is 2 weeks; a slip moves all dates.
- Note 6: 12 months of data from cutover 2027-03-27 ends about 2028-03-27, so B-004 at 2027-12-31 gives about 9 months. Either re-date or accept a shorter measurement window (owner decision).

## Review 2026-12-17 (benefits review, benefits-tracking)
> **Stale-data flag:** no benefit data later than 2026-11-17 exists (last content review 2026-11-17, 30 days ago). No Actual exists for any benefit and none can before cutover 2027-03-27. Forecasts and statuses in the table are therefore unchanged and unconfirmed since 2026-11-17. Table figures and statuses were not edited in this review; the evidence below does not change a status.

**Completeness check (measure, baseline, target, owner, timing):** all six benefits have each field populated. Gaps: B-004 date is under review (note 6); B-006 volume basis is unvalidated; B-004, B-005, B-006 have no charter objective.

**Realisation summary (planned vs forecast vs actual):**

| ID | Measure | Baseline | Planned (target) | Forecast | Actual | Date | Status (unchanged) |
|---|---|---|---|---|---|---|---|
| B-001 | Cost per transaction (GBP) | 0.42 | 0.31 | 0.32 | — | 2027-06-30 | At risk (Amber) |
| B-002 | Authorisation rate | 91.5% | 93.5% | 93.0% | — | 2027-06-30 | At risk (Amber) |
| B-003 | Settlement time | T+3 | T+1 | T+1 | — | 2027-04-30 | On track (Green) |
| B-004 | Downtime, min per year | 480 | 120 | 150 | — | 2027-12-31 | At risk (Amber) |
| B-005 | Reconciliation FTE-days per month | 22 | 8 | 10 | — | 2027-06-30 | At risk (Amber) |
| B-006 | Annual saving, GBP k run-rate | 0 | 540 | 480 | — | 2027-12-31 | At risk (Amber); figures unvalidated |

Counts: On track 1 (B-003), At risk 5 (B-001, B-002, B-004, B-005, B-006), Off track 0. Dis-benefits: none recorded in the register. Dis-benefit candidates not assessed (no data): temporary dual-running cost and PayLink throttling (I-005); not recorded as dis-benefits.

**Evidence considered 2026-12-17:**
1. **Cost not reflected in any benefit net-of-cost view (gap).** The budget tracker (2026-12-17 update) shows total budget 2,800 (Travel +400, no recorded approval) and EAC 2,635 (GBP k). The delivery lead's unconfirmed estimates, R-004 PayLink early-exit penalty 550 and QSA fee 500, are not confirmed by Legal or Security. The register carries gross benefits only; no benefit is shown net of project cost, and no payback or net benefit is calculated here because the cost basis is unsettled and B-006 is unvalidated. The PayLink run-cost saving remains outside both the budget and B-001/B-006. The B-001 forecast also still relies on AS-004 (volume tier, open, due 2027-01-31, not overdue).
2. **B-006 stays unvalidated.** The PayLink run-cost saving and the transaction volume basis remain unreconciled (see B-006 note above: 18m assumed vs about 4.8m to 4.9m back-solved). Not re-derived; the true volume is not in project-data.
3. **I-006 (High, raised 2026-11-17, target 2027-01-09, open):** a third-party vendor can no longer support cutover events, which delays a cutover dress rehearsal. The log marks it as requiring immediate escalation, and no escalation outcome is recorded. This register does not assert a slip. It is a proposal and sensitivity only: if cutover or pilot slipped, all realisation dates would move (charter schedule tolerance on full cutover is 2 weeks). Illustration, not a forecast: a 2-week slip to about 2027-04-10 would leave about 3 weeks of post-cutover data before B-003's 2027-04-30 date (about 5 weeks today), and about 8.7 months rather than 9 for B-004 at 2027-12-31. The I-006 link to benefits is the reviewer's inference; the log names no benefit. The I-006 owner is recorded as "Tommy Easty" while the delivery lead is Thomas Eastment; confirm the name.
4. **Overdue with no recorded outcome (not assumed resolved or failed):** I-002 3DS2 fix (due 2026-12-04, affects B-002, Amber kept) and I-004 reconciliation feed (due 2026-12-11, affects B-005, Amber kept). AS-004 (B-001 volume tier) is due 2027-01-31 and is not overdue.

**Proposed (not applied):** if the sponsor accepts a cutover slip, re-baseline the B-001 to B-006 realisation dates and re-check B-003 data sufficiency.

**Open owner decisions:**
- B-004 (Dev Patel, with sponsor): re-date from 2027-12-31 to give 12 months of post-cutover data, or accept a shorter measurement window (note 6).
- B-006 (Priya Raman, with Finance): confirm the annual transaction volume, whether the figure is net of other items, and the run-rate date versus B-001.
- Charter traceability (sponsor): add objectives for B-004, B-005, B-006 or record them as supporting benefits.
- Sponsor: confirm approval and funding of Travel (+400) and whether total budget is 2,800, as this sets the cost side of any net view.
- Dev Patel and Omar Haddad: record the outcomes of I-002 and I-004; the delivery lead to confirm I-006 escalation and the dress-rehearsal date.

**Gaps and assumptions:** no benefit actuals or forecast updates after 2026-11-17; baseline period Nov 2025 to Oct 2026 is stated but the underlying baseline data is not in project-data; no benefit tolerance is defined, so none is Red; the 2026-11-14 status report is superseded on benefit counts (5 of 6 at risk).
