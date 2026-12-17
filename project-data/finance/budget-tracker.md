# Budget Tracker (currency: GBP, thousands)
<!-- sync:start -->
> **Last synced with Excel:** 2026-12-17T13:15:23+00:00 (markdown -> Excel)
> Source: `project-data-excel/budget-tracker.xlsx` (saved 2026-12-17T13:15:23+00:00, sha256 657c9b37f25b). Do not edit by hand; edit the workbook and refresh (`/sync-data`).
<!-- sync:end -->

> **DUMMY DATA** (Project Gateway Switch). Position as at 2026-11-14.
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
