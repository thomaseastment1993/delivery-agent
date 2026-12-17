# Issue Log
<!-- sync:start -->
> **Last synced with Excel:** 2026-12-17T13:39:08+00:00 (markdown -> Excel)
> Source: `project-data-excel/issue-log.xlsx` (saved 2026-12-17T13:39:08+00:00, sha256 2ebb46cd8a6f). Do not edit by hand; edit the workbook and refresh (`/sync-data`).
<!-- sync:end -->

> **DUMMY DATA** (Project Gateway Switch).

| ID | Description | Severity | Impact | Owner | Raised | Target date | Status | Escalation |
|---|---|---|---|---|---|---|---|---|
| I-001 | NovaPay sandbox was unstable for 9 working days in October (intermittent 503s on the authorisation endpoint). | High | Sandbox integration milestone slipped from 2026-10-31 to 2026-11-21 (3 weeks). Feeds R-001. | Dev Patel | 2026-10-12 | 2026-11-21 | In progress (vendor fix deployed 2026-11-10, retesting). OVERDUE 26 days at 2026-12-17: target 2026-11-21 passed, no outcome recorded (not assumed met or missed) | Raised with NovaPay account director; SteerCo informed |
| I-002 | 3DS2 challenge flow fails for a subset of issuer banks (about 4% of test cards). | High | Could reduce authorisation rate benefit (B-002) if not fixed before pilot. Also relates to DEP-002 (certified 3DS2 configuration). | Dev Patel | 2026-11-03 | 2026-12-04 | In progress. OVERDUE 13 days at 2026-12-17: target passed, no outcome recorded (not assumed met or missed) | None at present |
| I-003 | Test data refresh from production is blocked pending data-protection sign-off for masked card data. | High (raised from Medium 2026-11-17: blocks a critical-path milestone) | UAT environment cannot be populated; UAT start 2027-01-18 at risk. Peak freeze (2026-11-20 to 2027-01-04) leaves little time to recover. Feeds R-001; depends on DEP-004; test-env availability during freeze relies on AS-002 (unvalidated). | Sam Okafor | 2026-11-06 | 2026-11-27 | Open. OVERDUE 20 days at 2026-12-17: target passed, no outcome recorded (not assumed met or missed) | Escalate to sponsor if not resolved by 2026-11-27 (sponsor ask already in 2026-11-14 status for SteerCo). TRIGGER PASSED 2026-11-27: no record that the escalation was made or its outcome |
| I-004 | Finance Systems developer on long-term leave; reconciliation feed build behind plan by about 2 weeks. | Medium | Pressure on R-005, DEP-005 (feed build due 2027-01-29, before pilot 2027-02-08), B-005 and the finance sign-off gate. | Omar Haddad | 2026-11-10 | 2026-12-11 | Open. OVERDUE 6 days at 2026-12-17: target passed, no outcome recorded (not assumed met or missed) | None at present |
| I-005 | PayLink API rate-limit changes announced for January, affecting the dual-running period. | Low | May throttle migration rehearsals (R-002) and the DEP-003 history export. Exact January date not recorded. | Mei Tanaka | 2026-11-12 | 2026-12-18 | Open. Due 2026-12-18 (tomorrow), not yet overdue | None |
| I-006 | 3rd Party Vendor is no longer able to support cutover events | High | We are delayed in executing a dress rehearsal of how we would cutover | Tommy Easty | 2026-11-17 | 2027-01-09 | Open. Not in the 2026-11-17 health check (4 weeks on the log at 2026-12-17; raised date 2026-11-17 confirmed by the delivery lead) | Requires immediately escalation  (no escalation target, forum, owner or date recorded; see review below) |

## Review 2026-12-17 (weekly RAID refresh)

Basis: delivery lead facts of 2026-12-17; no project data is dated after 2026-11-14 apart from the I-006 entry, the 2026-11-17 and 2026-11-23 notes and the 2026-12-17 budget updates. Statuses and severities are unchanged and unconfirmed. Passed target dates with no recorded outcome are flagged overdue, not assumed met or missed.

### Overdue (target passed, no outcome recorded)
| ID | Sev | Target | Days overdue | Proposed action (proposal, not agreed) | Proposed owner |
|---|---|---|---|---|---|
| I-003 | High | 2026-11-27 | 20 | Confirm DEP-004 sign-off status; the sponsor escalation trigger passed on 2026-11-27 with no record of escalation. Escalate to Priya Raman now if unresolved. Blocks UAT start 2027-01-18. | Sam Okafor, escalation by delivery lead |
| I-001 | High | 2026-11-21 | 26 | Confirm sandbox exit outcome (milestone re-baselined to 2026-11-21) and retest result; update R-001. | Dev Patel |
| I-002 | High | 2026-12-04 | 13 | Confirm 3DS2 fix and certification status, and a new date if missed; update R-008 and DEP-002. | Dev Patel |
| I-004 | Medium | 2026-12-11 | 6 | Confirm reconciliation feed catch-up and cover for the developer on leave; check DEP-005 (2027-01-29). | Omar Haddad |
Due tomorrow, not yet overdue: I-005 (2026-12-18, Low, Mei Tanaka); confirm the exact January rate-limit date, which is not recorded.

### I-006 review (High, open, escalation flagged "immediately")
- **Age:** raised 2026-11-17 (confirmed by the delivery lead), so 30 days on the log. It was not in the 2026-11-17 health check (which lists I-001 to I-005 only); flagged, not explained.
- **Owner:** recorded as "Tommy Easty", which is not a recognised project owner (delivery lead is Thomas Eastment). Not corrected. Proposal: delivery lead to confirm the owner name.
- **Vendor not named.** Existing text is kept; the vendor is not inferred. Not linked to any risk, milestone or dependency in the data.
- **Proposed links (to be confirmed, not recorded):** R-001 (cutover and UAT schedule pressure), full cutover 2027-03-27, pilot 2027-02-08 (cutover rehearsal precedes both), and a possible new risk if the vendor gap is not resolved. Vendor identity needed to check against DEP items.
- **Dates:** target 2027-01-09 is after the peak freeze ends (2027-01-04), by 5 days, so it is not inside the freeze; it is a Saturday, and 9 days before UAT start 2027-01-18. 23 days from today. No dress-rehearsal date is recorded, so schedule float is unknown.
- **Escalation:** flagged "immediately" but no target, forum, owner or date is recorded, and the next SteerCo date is unknown (SteerCo is fortnightly, charter). Recommendation: delivery lead to escalate directly to the sponsor, Priya Raman, now, without waiting for SteerCo, with a request for (1) vendor identity and contract owner, (2) a replacement or recovery plan for cutover support, (3) a decision on the dress rehearsal date. Record the date and outcome here.
- **Cost:** no cost impact recorded for I-006. Budget tracker updates of 2026-12-17 (Travel 400; unconfirmed estimates R-004 550 and QSA 500) are not linked to it by the data.

### Gaps and assumptions
- No issue data after 2026-11-14 apart from I-006; all statuses are 5 weeks old or more and unconfirmed.
- I-001 to I-004 outcomes and any I-003 escalation are not recorded.
- Risk register states "Last reviewed 2026-11-17" (next review 2026-11-24 not evidenced); R-001 review date is therefore also overdue.
