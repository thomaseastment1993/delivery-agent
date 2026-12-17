# Budget Tracker (currency: GBP, thousands)
<!-- sync:start -->
> **Last synced with Excel:** 2026-12-17T13:39:08+00:00 (markdown -> Excel)
> Source: `project-data-excel/budget-tracker.xlsx` (saved 2026-12-17T13:39:08+00:00, sha256 f96abc920509). Do not edit by hand; edit the workbook and refresh (`/sync-data`).
<!-- sync:end -->

> **DUMMY DATA** (Project Gateway Switch). Position as at 2026-11-14 for all lines except Travel expenses (as-at date not stated; added 2026-12-17). **Stale at 2026-12-17: about 5 weeks (33 days) old; finance cadence is monthly.** A refreshed actuals and forecast is outstanding (see Update 2026-12-17b).
> EAC = Actuals to date + Commitments + Forecast to complete. Variance = Budget − EAC (positive = underspend, negative = overspend).

| Cost line | Budget | Actuals to date | Commitments | Forecast to complete | EAC | Variance | Comment |
|---|---|---|---|---|---|---|---|
| Programme management | 300 | 190 | 20 | 100 | 310 | -10 | Extended PM cover for the 3-week sandbox slip (I-001). |
| Engineering & integration | 900 | 520 | 80 | 340 | 940 | -40 | Second integration squad added to mitigate R-001. Main overspend driver. |
| Testing & PCI DSS | 350 | 110 | 60 | 190 | 360 | -10 | QSA fees not yet confirmed (DEP-001); estimate may change. |
| Data migration | 200 | 70 | 10 | 110 | 190 | 10 | Three rehearsals planned (R-002). Small underspend forecast. |
| Operations change & training | 150 | 25 | 0 | 120 | 145 | 5 | Spend is back-loaded to Jan–Mar 2027. |
| Vendor onboarding & licences | 300 | 180 | 40 | 70 | 290 | 10 | NovaPay setup and first-year licence at agreed rates. |
| Contingency (held) | 200 | 0 | 0 | 0 | 0 | 200 | Unallocated. Recommend holding against R-001, R-002, R-003. |
| Travel expenses | 400 | 80 | 320 | 0 | 400 | 0 | Added 2026-12-17 by the delivery lead. Additional budget (not funded from the 2,400); no approval reference recorded. Forecast to complete set to 0 so EAC = 80 + 320 + 0 = 400, per the delivery lead. As-at date of the actuals and commitments not stated. |
| **Total** | **2,800** | **1,175** | **530** | **930** | **2,635** | **165** | Delivery lines alone (Travel treated as a delivery line, assumption): budget 2,600, EAC 2,635, overspend 35 (1.3%). Within ±5% tolerance. Total budget 2,800 includes Travel (+400); the charter still states 2,400. |

## Notes
- Overspend of £35k on delivery lines is within the £120k tolerance and can be absorbed by contingency if needed.
- Risk exposure not in the forecast: R-001 (slip cost estimate about £80–120k) and R-004 (PayLink early-exit penalty, value to be confirmed by Legal).
- Open question: the PayLink run-cost saving from decommissioning is not in this budget (see benefits register B-001).

## Review 2026-11-17 (finance health check)
> Position data remains as at 2026-11-14. **No actuals later than 2026-11-14 exist**, so the figures above are unchanged. The review below is a risk-adjusted view only.

**Arithmetic check:** every row (Actuals + Commitments + FTC = EAC; Budget − EAC = Variance) and every total re-computed and correct. Totals: Budget 2,400; Actuals 1,095; Commitments 210; FTC 930; EAC 2,235; Variance +165.

**Reading the +165:** it is not an underspend of delivery. It is the 200 unspent contingency (EAC held at 0) less the 35 delivery overspend. Delivery lines: budget 2,200, EAC 2,235, 35 over (1.6%).

**Risk-adjusted view (GBP k, unmitigated exposure at full value, not probability-weighted):**

| View | Low | High | Vs budget 2,400 | Contingency used (of 200) | Contingency left |
|---|---|---|---|---|---|
| Current EAC (incl. 200 contingency unspent) | 2,235 | 2,235 | +165 under | n/a | 200 |
| Delivery overspend charged to contingency | 2,200 + 35 | 2,200 + 35 | | 35 (18%) | 165 |
| + R-001 slip cost 80-120 | 2,315 | 2,355 | +85 to +45 under | 115 to 155 (58% to 78%) | 85 to 45 |
| + R-004 penalty | 550 (delivery lead estimate, 2026-12-17, not confirmed by Legal) | TBC | not quantifiable | | |
| + QSA fee variance (DEP-001) | 500 (delivery lead estimate, 2026-12-17, not confirmed by Security) | TBC | not quantifiable | | |

- Overspend against delivery budget (2,200): 115 to 155 (5.2% to 7.0%). Against the 120 tolerance this is borderline at the low end and a breach at the high end if tolerance is read on the delivery baseline. Read on the total budget (2,400), EAC stays inside tolerance.
- Contingency remaining (45-85) must also cover R-002 (score 15, unquantified), R-003 (QSA), R-004 and R-005, none of which are costed.
- Possible double count: the 40 second-squad cost (already in EAC) may overlap with the R-001 slip estimate of 80-120. Needs confirming with Engineering Lead.
- The existing note that the 35 "can be absorbed by contingency" is valid only if the 200 contingency line is treated as drawn; the EAC currently shows it as 0 drawn.

**Finance RAG: AMBER.** Headline EAC is inside tolerance, but known unbudgeted exposure would consume most of contingency, leaving little for unquantified risks, and the delivery-line view could breach 120. The 2026-11-14 status report shows Budget Green; recommend moving to Amber.

**Assumptions / gaps:** R-001 estimate 80-120 taken as stated, no source or basis in the data; no cost estimates for R-004 or QSA fees; tolerance basis (total 2,400 vs delivery 2,200) not defined in the charter; PayLink run-cost saving not in budget.

**Actions (proposed):** Legal (Lena Fischer) to confirm R-004 penalty by 2026-12-08; Security (Sam Okafor) to confirm QSA fee with slot by 2026-12-01; Engineering (Dev Patel) to confirm R-001 estimate basis and squad overlap by R-001 review 2026-11-24; Sponsor to confirm tolerance basis and any contingency release rule.

## Update 2026-12-17 (Travel expenses and delivery lead estimates)
> Source: delivery lead, in chat on 2026-12-17. No new actuals or forecast for the other lines. Position for the other lines remains as at 2026-11-14.

- **Travel expenses (new line):** budget 400, actuals 80, commitments 320, forecast to complete 0, EAC 400, variance 0. The workbook originally showed forecast to complete 320, which did not add up to the EAC of 400; the delivery lead confirmed EAC 400 is right. Treated as additional budget, so total budget is 2,800 and total EAC 2,635 (variance +165, unchanged). Treated as a delivery line, so delivery lines are budget 2,600, EAC 2,635, overspend 35 (1.3%).
- **R-004 penalty 550 and QSA fee 500** in the risk-adjusted table are the delivery lead's own estimates, not confirmed by Legal (Lena Fischer, due 2026-12-08) or Security (Sam Okafor, due 2026-12-01).
- **Effect if both estimates materialised in full on top of R-001** (unmitigated, not probability-weighted; R-004 is scored 2 x 4): 2,635 + 80 to 120 + 550 + 500 = 3,765 to 3,805, against a total budget of 2,800, so 965 to 1,005 over. R-001 and the 35 delivery overspend alone use 115 to 155 of the 200 contingency; either estimate on its own exceeds what remains (45 to 85).
- **Finance RAG:** recorded as AMBER on 2026-11-17 and not changed here. The tolerance of 120 is defined in the charter (5% of 2,400) and has not been re-based; whether it applies to 2,400, 2,800 or the delivery lines is still undecided. The delivery lead should decide whether the estimates justify raising the RAG and a sponsor escalation.

**Assumptions / gaps:**
- No approval or change request is recorded for the extra 400 of budget. The charter (budget 2,400, tolerance 120) is not updated.
- Whether the QSA 500 is the whole fee or only the increase is unclear. If it is the whole fee, it may overlap with the Testing & PCI DSS line (EAC 360), which already assumes QSA costs.
- The tracker's Position date (2026-11-14) does not describe the Travel figures; their as-at date is not stated.

**Actions (proposed):** Sponsor (Priya Raman) to confirm approval and funding source for Travel and whether total budget is 2,800; delivery lead to confirm the as-at date of the Travel actuals and commitments; Legal and Security to replace the two estimates with confirmed figures by their existing dates.

## Update 2026-12-17b (weekly forecast refresh, finance manager)
> No existing figure has been changed. No actuals exist after 2026-11-14 for any line other than Travel (as-at date not stated). The position is about 5 weeks (33 days) stale and exceeds the monthly finance cadence. **A refreshed actuals and forecast is a gap**; no actuals have been invented. Workbook: `project-data/previous_outputs/2026-12-17-finance.xlsx`.

**Arithmetic check (all rows and totals re-computed, GBP k):** every row satisfies Actuals + Commitments + FTC = EAC and Budget - EAC = Variance (PM 310/-10, Engineering 940/-40, Testing 360/-10, Data 190/+10, Ops 145/+5, Vendor 290/+10, Contingency 0/+200, Travel 400/0). Totals verified: Budget 2,800; Actuals 1,175; Commitments 530; FTC 930; EAC 2,635; Variance +165. Delivery lines (Travel treated as delivery, assumption): budget 2,600, EAC 2,635, 35 over (1.3%). The +165 is the 200 contingency (EAC held at 0) less the 35 delivery overspend, not a delivery underspend.

**Tolerance under three bases (illustrations only, not decisions; the charter is not re-based and still states 2,400 and 120):**

| Basis | Baseline | Tolerance (5%) | EAC 2,635 vs baseline | Inside tolerance? | With R-001 80-120 added (EAC 2,715-2,755) |
|---|---|---|---|---|---|
| A. Charter as written | 2,400 | 120 | 235 over (9.8%) | No | 315 to 355 over |
| B. Re-based total (if the extra 400 is approved) | 2,800 | 140 | 165 under | Yes | 45 to 85 under |
| C. Delivery lines only (Travel as delivery) | 2,600 | 130 | 35 over (1.3%) | Yes | 115 to 155 over: inside at 115, breach at 155 |

Basis A is the only baseline with a documented approval; it is breached by the Travel line alone (the extra 400 has no approval reference). Which basis applies is for the sponsor/delivery lead to decide.

**Exposure scenarios (unmitigated, full value, not probability-weighted; GBP k; contingency 200 less 35 delivery overspend = 165 available):**

| Scenario | Added exposure | Contingency left | Note |
|---|---|---|---|
| 0. Current EAC | 0 | 165 | |
| 1. + R-001 slip 80 to 120 | 80 to 120 | 85 to 45 | Estimate has no recorded basis |
| 2. R-001 net of possible second squad overlap (40) | 40 to 80 | 125 to 85 | Overlap unconfirmed with Engineering |
| 3. 1 + R-004 penalty 550 | 630 to 670 | -465 to -505 | 550 is the delivery lead's estimate, not Legal-confirmed |
| 4. 1 + QSA fee 500 | 580 to 620 | -415 to -455 | 500 is the delivery lead's estimate; may overlap Testing & PCI DSS (EAC 360), overlap not quantifiable |
| 5. 1 + R-004 + QSA | 1,130 to 1,170 | -965 to -1,005 | Ceiling case; overlaps would reduce it |

Any single unconfirmed estimate (550 or 500) exceeds the remaining contingency (45 to 85). R-002, R-003, R-005 remain uncosted.

**Finance RAG recommendation (recorded RAG stays AMBER; decision rests with the delivery lead):** the evidence supports raising to RED on the charter baseline, for three reasons. (1) The conventions define Red as breached tolerance with escalation needed; against the only approved baseline (2,400, tolerance 120) EAC is 235 over, and the extra 400 has no approval reference. (2) Delivery-line view with R-001 reaches 115 to 155 over a 130 tolerance. (3) The position is 5 weeks stale and three owner confirmations are overdue, so confidence in the 2,635 is low. I would not base Red on the 550 and 500 estimates alone because they are unconfirmed. If the sponsor confirms and documents the 2,800 budget (Basis B), Amber is defensible, and would hold until actuals are refreshed and the estimates confirmed; Green is not supported either way.

**Passed dates with no recorded outcome (overdue; outcomes not assumed):**

| Item | Owner | Due | Days overdue at 2026-12-17 |
|---|---|---|---|
| QSA fee and slot confirmation (DEP-001, R-003) | Sam Okafor (Security) | 2026-12-01 | 16 |
| R-004 penalty confirmation | Lena Fischer (Legal) | 2026-12-08 | 9 |
| R-001 estimate basis and squad overlap | Dev Patel (Engineering) | 2026-11-24 | 23 |

**Forecast changes the risk-manager must reflect:** Travel line (budget +400, EAC 400, total budget 2,800, total EAC 2,635, unapproved); R-004 550 and QSA 500 are unconfirmed delivery-lead estimates (R-004 is scored 2 x 4 = 8, R-003 3 x 4 = 12); R-001 cost 80-120 may overlap the 40 second squad; contingency headroom 45 to 85 after R-001; the overdue confirmations above; finance RAG recommendation pending delivery lead decision.

**Gaps and assumptions:** no actuals after 2026-11-14; Travel as-at date unknown; no approval or change request for the extra 400; charter not re-based; Travel treated as a delivery line (assumption); QSA 500 whole-fee or increment unclear; R-001 estimate unsourced; no confirmed R-004 or QSA figures; PayLink run-cost saving not in budget; Last-synced stamp (2026-12-17T13:15:23, markdown -> Excel) predates these edits, so the tracker must be pushed with `/sync-data to-excel --force`.

**Actions (proposed):** delivery lead to decide RAG and tolerance basis; Sponsor (Priya Raman) to approve or reject the extra 400 and re-base or not; Security, Legal and Engineering to supply the three overdue confirmations immediately; Finance/delivery lead to provide refreshed actuals and forecast to 2026-12 month end.
