# Revision log – Sofa_So_Good_revised.docx

Original report kept unchanged: `Projekt/Sofa_So_Good.docx`. Revised report: `Projekt/Sofa_So_Good_revised.docx` (18 pages).
Financial model: `Projekt/model/financial_model.py` (rules and scenarios), `Projekt/model/model_results.json`, `Projekt/model/financial_model.xlsx` (inputs, summary and one quarterly sheet per scenario with formula checks; every check column equals 0 after recalculation in Excel).

Disposition counts: RESOLVED 48 · PARTIALLY RESOLVED 7 · BLOCKED — MISSING EVIDENCE 6 · AUDIT FINDING REJECTED WITH EVIDENCE 2 · POSITIVE CONTROL VERIFIED 6 · NOT APPLICABLE 0 (69 in total).

| ID | Verified status | Disposition | Evidence | Change made / reason not changed | Revised section / table | Remaining risk |
|---|---|---|---|---|---|---|
| V01 | Confirmed | RESOLVED | Q8 tax 1,169,317.2 = 40 % × (2,953,293 – 30,000); Q12 tax 1,232,848.4 = 40 % × 3,082,121. The game taxes the annual operating result (incl. stock change and extraordinary items), not the cash contribution. | Model rebuilt with stock valuation; tax booked in Q16/Q20 at 40 % of annual operating result, paid in Q17 and the next year. Central tax Q13–Q16: CZK 1,651,003 (was 1,172,923). | §4.2, §7.7, Tables 20–21 | Low: tax rule inferred from two observations; no game manual text on tax. |
| V02 | Confirmed | RESOLVED | Old threshold ignored hire-quarter payroll and storage. | Sixth-machine condition recomputed: fixed cost 2,448,384 (machine + 6 workers to Q20 + hire-quarter payroll + machine operation); 1,566 extra desks per sale quarter within Q20, 1,044 if Q20 output sold in Q21 is counted. Stated as necessary, not sufficient. | §7.1 | Low. |
| V03 | Confirmed | RESOLVED | Purchase in Q17, production from Q18, sales Q19–Q20 = two sale quarters. | Text and threshold use two sale quarters; horizon view shown separately. | §7.1 | Low. |
| V04 | Not reproducible for prior auditor; verified now | RESOLVED | All exports Q4–Q12, DSS workbook and both presentations are in `ssg/` and `Projekt/`; model reproduces Q5–Q12 labour, storage, stock values and tax to the crown. | References list individual files. | §9 | Low. |
| V05 | Confirmed | BLOCKED — MISSING EVIDENCE | No record of team pairwise judgments exists. | Matrices kept and labelled as drafts for team confirmation; not presented as agreed. | Tables 4, 5, 10, 11 | High: report cannot be submitted until the team confirms or replaces the judgments. |
| V06 | Confirmed | RESOLVED | Table 3 ratios come from different quarters with different rival and research prices. | Text now says the data show the direction of the price effect only; CZK 1,169 is no longer called optimal; pricing rule refers to rival prices. | §3.1, §7.2, §8 | Medium: no price experiment exists. |
| V07 | Confirmed | PARTIALLY RESOLVED | Shares 1.57/0.80 are the Q12 observations (Table 3); seasonal averages are computed from surveys Q4–Q12. | Input sources listed (Table 17); pessimistic case uses 1.17/0.73; stress test added. | Tables 3, 17, 21 | Medium: central share is the best observed quarter; future rival behaviour unknown. |
| V08 | Confirmed | RESOLVED | — | Every scenario now has a full quarterly schedule with identical rules (workbook sheets A–K). | Tables 21–22; workbook | Low. |
| V09 | Confirmed | RESOLVED | Q9–Q12 baseline 770,530 per machine; 14.6 % operating margin. | O5 (≥ CZK 800,000 per machine and year) and O6 (≥ 16 % operating margin) added with plan values. | Table 16 | Low. |
| V10 | Confirmed | RESOLVED | With 36 fixed staff, cabinet machine earns 400 × 1,944.4 – 150,000 ≈ CZK 627,744; a new cabinet crew costs 857,616 vs max gain 797,744. | Analysis switched to incremental margin per worker/machine; cabinets kept on spare capacity, never hired for; full cost shown only for comparison. | §7.1, Table 18 | Low. |
| V11 | Confirmed | RESOLVED | Year-3 cash contribution falls because desk stock for Q17 is built in Q16. | Vision no longer sets a cash-contribution floor; it uses demand coverage, PI, no extended credit, profit per machine and margin, consistent with O1–O6. Year-3 dip explained. | §2.2, Table 16, §7.8 | Low. |
| V12 | Confirmed conflict | PARTIALLY RESOLVED (actual charge kept) | Exports show CZK 62,500 charged in Q9, Q11, Q12 for the same research set; S1 tariff gives 65,000. | Kept 62,500 as observed; conflict stated; sensitivity J at 65,000 (–CZK 20,000). | §7.3, Table 21 | Low: if the tariff applies, the plan is CZK 20,000 worse. |
| V13 | Confirmed | RESOLVED | Margin per desk 756.68 + penalty 25 = 781.68; crew 503,808 per quarter. | Threshold 645 desks per operating quarter (incl. storage and avoided penalty); one-off hire-quarter payroll CZK 336,960 stated separately. | §7.1 | Low. |
| V14 | Confirmed | RESOLVED | 36 workers on 5 machines can make up to 7,500 desks; binding constraint is machines. | Capacity basis corrected; product mix optimised before any hiring. | §7.1, §7.4, Table 19 | Low. |
| V15 | Confirmed | RESOLVED | Upside +60 % desk demand tested. | Table 22: no expansion vs 6th machine + 6 hires in Q15 vs automatic rule. Expansion lowers cash by CZK 0.89 m but raises net result by CZK 0.48 m; automatic rule worse than both. | §7.1, Table 22 | Medium: the honest conclusion is that expansion rarely pays within Q20. |
| V16 | Confirmed | RESOLVED | End Q20: 5,659 desks + 400 cabinets = CZK 7,750,800 at game values. | Terminal stock disclosed, not counted as cash; included in equity. | §7.8, Table 21 | Low. |
| V17 | Confirmed | RESOLVED | — | Cash contribution and operating result shown in separate columns everywhere; conclusion uses both with labels. | §7.8, §8, Tables 20–22 | Low. |
| V18 | Not an error | AUDIT FINDING REJECTED WITH EVIDENCE | Q8 export: cash flow "Extraordinary expenses 30,000"; P&L "Extraordinary revenues/expenses –30,000". –422,469 = 776,848 – 30,000 – 1,169,317. | Extraordinary items column and reconciliation added to Table 7 so the reader sees it. | Table 7 | None. |
| V19 | Confirmed | RESOLVED | Q13 offer fixed by Q12 production: 3,140 / 5,631 = 55.8 %. | Vision and O1 start Q14; Q13 constraint stated in O1 note. | §2.2, Table 16 | Low. |
| V20 | Confirmed | RESOLVED | S1 slide 27: penalty applies to layoffs of more than five. | Corrected; hiring treated as permanent; +5,000 per hire surcharge when PI below market noted. | §7.6 | Low. |
| V21 | Confirmed | RESOLVED | PI = WI + ΔWI + training + competition (verified Q5–Q12). | PI 127 stated as conditional on staying above market; stress test with market PI +2.7/quarter and wage rule. | §7.6, §7.9 | Medium: under stress the PI margin falls to 2.1 points, below the O3 target of +5. |
| V22 | Confirmed | RESOLVED | — | One wage rule (PI margin < 5 → wage index +2), used in §7.6 and in the stress model; the "market PI above 125" rule removed. | §7.6, §7.9 | Low. |
| V23 | Confirmed | PARTIALLY RESOLVED | S1 slide 15: one potential item per product except year-end quarters. | Research calendar stated (one item per product, two items in Q16/Q20); expansion condition uses the next two researched quarters. | §7.3, §7.4 | Medium: availability rules beyond slide 15 not tested in the game. |
| V24 | Confirmed | RESOLVED | 800 × 41 = 32,800. | Baseline kept at 2,759; CZK 2,800 labelled an untested option outside the central plan. | §7.2 | Low. |
| V25 | Confirmed | RESOLVED | — | Combined stress test H (pessimistic demand, materials +15 %, rising market PI with wage rule): cash contribution CZK 1.51 m, lowest cash CZK 2.75 m, no credit. | §7.9, Table 21 | Low. |
| V26 | Confirmed | RESOLVED | — | Factor text describes only the external condition; company response moved to the rating reason column (all EFE rows). | Table 5 | Low. |
| V27 | Confirmed | BLOCKED — MISSING EVIDENCE | Descending 10–1 pattern is the draft ordering, not a team result. | Not altered (see R12); flagged as draft. | Tables 4, 10 | High: needs team reasoning. |
| V28 | Confirmed | PARTIALLY RESOLVED | P03 slide 71 and P04 slide 50 conventions. | Every rating now has a one-line evidence-based reason. | Tables 5, 11 | Medium: ratings still a draft. |
| V29 | Confirmed | RESOLVED | E1 +1 point → EFE 3.07 → cell II. | Sensitivity stated in §3.2 and §5; economic case in §7 is independent of the matrix. | §3.2, §5 | Low. |
| V30 | Confirmed | RESOLVED | — | Stable IDs (S1–S5, W1–W5, O1–O5, T1–T5) with EFE/IFE numbers; Tables 14 and 16 use them. | Tables 5, 11–14, 16 | Low. |
| V31 | Confirmed | RESOLVED | Q12 share price CZK 80, rivals 59–65. | O9 ranking objective added; no share-price formula invented. | Table 16 | Low. |
| V32 | Confirmed | RESOLVED | — | O8 research coverage and 15 % deviation review rule added. | Table 16 | Low. |
| V33 | Confirmed | RESOLVED | P04 value chain. | Procurement moved to support activities; inbound logistics and outbound logistics separate primary rows. | Table 6 | Low. |
| V34 | Confirmed | RESOLVED | Penalties Q5 23,125 + Q7 23,200 + Q8 2,800 + Q9 8,600 + Q11 10,600 = CZK 68,325. | Placeholder replaced by computed total. | Table 6 | None. |
| V35 | Confirmed | BLOCKED — MISSING EVIDENCE | No source states team roles. | Placeholders kept, not invented. | Table 1 | High: mandatory template content missing. |
| V36 | Confirmed | RESOLVED | — | Exception rule: buy early only if forecast saving > CZK 0.5/kg storage + lost discount and cash stays ≥ CZK 1 m; Q13/Q14 wood example. | §7.5 | Low. |
| V37 | Confirmed | RESOLVED | — | Scenario E (four machines, identical rules): CZK 5.37 m cash contribution vs 7.04 m. | Table 21, §8 | Low. |
| V38 | Partly verifiable | PARTIALLY RESOLVED | Exports: CZK 150,000 per machine in production; machine bought in Q8/Q12 not charged in its purchase quarter. No observation of an operational idle machine. | Installed vs used machines shown; sensitivity I (idle also charged): –CZK 0.30 m. | Tables 19, 21 | Low–medium. |
| V39 | Verified | POSITIVE CONTROL VERIFIED | Q13: 58,500 kg wood need – 20,000 opening = 38,500 bought; metal 39,000 – 20,000 = 19,000. | No change needed; opening stock stated in Table 19 note. | Table 19 | None. |
| V40 | Confirmed | RESOLVED | S1 slides 29–30. | Four-step escalation ending with investment credit at 3 %; extended credit to be avoided. | §7.7 | Low. |
| V41 | Confirmed | RESOLVED (as disclosed limitation) | Exports show "–" for competitor sales in every quarter; DSS B13 = 0. | Limitation stated; purchase of competitor sales only before a capacity decision. | §3.1, §7.3 | Medium: rivalry assessment remains price-based. |
| V42 | Confirmed | PARTIALLY RESOLVED | P07 slides 5–7. | Quarterly review cadence and indicators added; owners left as a team placeholder. | §7.7 | High: owners must be agreed by the team. |
| V43 | Confirmed | RESOLVED | — | Executive summary names the actual assumptions (researched Q13–Q14, purchased forecasts, averages afterwards). | Executive summary | Low. |
| V44 | Confirmed | RESOLVED | P02. | Mission rewritten around reliable supply, competitive prices, sound finances; vision kept measurable and separate. | §2.1–2.2 | Low. |
| V45 | Confirmed | RESOLVED | Q4 export contains only market research, so no Q5 opening balance. | Limitation explained under Table 8. | §4.2 | Low. |
| V46 | Confirmed | RESOLVED | Q12 tax liability CZK 1,232,848. | "No interest-bearing debt" used throughout. | Whole report | None. |
| V47 | Confirmed | RESOLVED | — | All totals now calculated from unrounded values in one model; workbook holds exact figures; Table 20 shown in CZK thousand. | Tables 20–21; workbook | Low. |
| V48 | Confirmed | RESOLVED | — | Weights shown as exact fractions (x/55) and rounded values; note on calculation from exact values. | §3.2, Tables 4, 10 | None. |
| V49 | Confirmed | RESOLVED | — | Individual ISO 690 entries for each lecture, seminar, workbook and export file, with slide/sheet references. | §9 | Low: authors of course materials not named in the sources, institution used as author. |
| V50 | Confirmed | BLOCKED — MISSING EVIDENCE | Quality gate fails (roles, team judgments, owners). | Final `Sofa_So_Good.pdf` not created; a check PDF was rendered outside the project only for layout review. | — | High: deadline 11 Dec 2026 per schedule (one day after this revision). |
| V51 | Confirmed | RESOLVED | P08 slide 3. | Note moved into the Table 15 source line; cell V unaffected. | Table 15 | None. |
| V52 | Verified | POSITIVE CONTROL VERIFIED | Original template `Projekt/ENA-SMA-Project-Structure.docx` used as the base; only its styles; headings cloned from the template. | No change needed. | Whole report | Low. |
| V53 | Verified | POSITIVE CONTROL VERIFIED | EFE 2.8909, IFE 2.7455, cell V reproduced; central cash contribution 7,039,791 and pessimistic 4,231,632 reproduced by the new model. | No change needed. | Tables 5, 11, 15, 21 | None. |
| R01 | Confirmed | BLOCKED — MISSING EVIDENCE | Same as V35. | Placeholders kept; no role categories suggested in the report. | Table 1 | High. |
| R02 | Confirmed | RESOLVED | Total from exports is CZK 68,325; the reviewer's CZK 56,925 example is not supported by the exports. | 68,325 used. | Table 6 | None. |
| R03 | Confirmed | BLOCKED — MISSING EVIDENCE | Same as V05/V27. | Draft labels kept. | Tables 4, 5, 10, 11 | High. |
| R04 | Confirmed (with nuance) | RESOLVED | Q15 and Q19 demand does not need the fifth machine; no machine is "missing". | Tables 19 and §7.4 show machines used vs installed and explain the idle machine. | Table 19, §7.4 | Low. |
| R05 | Confirmed | RESOLVED | — | Same as V24. | §7.2 | Low. |
| R06 | Confirmed error; reviewer estimate rejected | AUDIT FINDING REJECTED WITH EVIDENCE (amount) | Model: operating result Q13–Q16 CZK 4,127,507 vs cash contribution 2,932,307 (+1.20 m, not +3.4 m); Q16 stock change +2.45 m is partly reversed in Q17 (–1.97 m) within the same tax logic. | Tax recomputed from the full annual operating result (see V01). | §7.8, Table 20 | Low. |
| R07 | Verified | RESOLVED | Discount applied per material at ≥ 50,000 kg. | Discount column added (Table 19); text says which quarters; workbook shows gross, discount and net material. | §7.5, Table 19 | None. |
| R08 | Confirmed | RESOLVED | Weighted Q14–Q20 coverage 93.9 %. | O2 defined as weighted coverage, target ≥ 92 %; Q13 excluded with reason. | Table 16 | Low. |
| R09 | Verified | RESOLVED | DSS Data F3 = 10 "Kč za ks/kg"; Q12 check 3,952 units × 10 = 39,520 = export. | Source given in Table 17. | Table 17 | None. |
| R10 | Confirmed | PARTIALLY RESOLVED | — | References, contents and page numbers updated; PDF withheld because the gate fails (see V50). | §9, contents | High: submission steps remain. |
| R11 | Confirmed | RESOLVED | — | Note shortened and moved to table source (kept, not deleted). | Table 15 | None. |
| R12 | Confirmed | POSITIVE CONTROL VERIFIED | Reviewer's proposal to alter cells for appearance would invent team judgments. | Matrices not altered; only the team can change them. | Tables 4, 10 | See V05. |
| R13 | Confirmed | POSITIVE CONTROL VERIFIED | Precise slide/cell references aid reproducibility. | Kept, written in plain words in tables and source lines. | Whole report | None. |
| R14 | Confirmed | RESOLVED | — | "Triggered expansion" and T1/T2 removed; plain wording ("only if research shows ... and the model gives a higher net result"). | §7 | Low. |
| R15 | Confirmed | RESOLVED | — | No arrows in prose; consistent "CZK x,xxx" and "%" typography. | Whole report | Low. |
| R16 | Verified | POSITIVE CONTROL VERIFIED | Template structure, EFE 2.89, IFE 2.75, cell V, ratios reproduced. | Preserved. | Whole report | None. |

## Open evidence requests (for the team)

1. Team roles of Radek Dvořák, Monika Macháčová and Kristýna Hýžová (Table 1).
2. Team pairwise comparison of the ten external and ten internal factors, and agreement on the reaction ratings (Tables 4, 5, 10, 11). If the scores change, re-check the IE cell (V vs II).
3. Owners of decision areas for the quarterly review (§7.7).
4. Optional: confirmation of the research tariff actually charged for Q13 (62,500 vs 65,000) and of whether an idle installed machine is charged CZK 150,000.

## Quality gate

| Check | Result |
|---|---|
| Template, styles, contents updated | Pass |
| No code placeholders, all numbers from exports or the model | Pass (model identities reconcile to 0 in Excel) |
| Tax, stock valuation, cash and equity reconcile | Pass |
| Team roles present | **Fail** (placeholder) |
| EFE/IFE confirmed by the team | **Fail** (draft) |
| Decision owners | **Fail** (placeholder) |

Result: **not ready for submission**. `Sofa_So_Good.pdf` was not created. After the team fills the three items, update the contents in Word and export the PDF named after the company.
