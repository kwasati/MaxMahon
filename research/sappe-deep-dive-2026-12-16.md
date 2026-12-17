# SAPPE deep dive 2026-12-16 — "buy this every month for 10–20 years as the 4th dividend stock: is it on the right track?"

- Created 2026-12-16 · job job-02-dd-sappe (desk 5s3t) · candidate for the 4th stock, **not held** (no cost basis; every "cost" below = today's price)
- Reference price **32.40 baht = close of 2026-12-15** (fact sheet FS dated 2026-12-16; yahoo closes 11 / 14 / 15 Dec 2026: 32.80 / 32.80 / 32.40). The candidates file round 2 used 32.80 (close 2026-12-11)
- Latest data: Q3/2026 statements and MD&A (13 Nov 2026) and FY2025 audited statements / One Report 2025. Latest complete dividend year = FY2025 (1.75). SAPPE pays once a year (no interim found for 2026), so there is no incomplete-year figure to mix in
- Written under docs/deep-dive.md: growth rates are earnings-based (normal EPS) with the base year stated, D15 belief table with falsifiers. The owner's 7–12% yield-on-cost target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether the target is reached. No buy / sell order (R6)
- Format = the layout of research/pttep-deep-dive-2026-12-14.md (layout only; no number carried over except the peer DCA rows, which are recomputed)
- Every Niwes reference = docs/niwes-principles.md (codes C/Q/P/F/H/X · T1–T6 · D1–D18). Niwes is not on record about SAPPE or beverages in that file; every judgement here is ours, standing on his general rules
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · `snippet` = search-result text, page not opened · "not found" where a source was unreachable

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/5s3t/files/facts/SAPPE_2026-12-16.md` (price 32.40 close 2026-12-15) — A1–A12, flags | FY2025 | 2026-12-16 |
| Y | yahoo via yfinance 1.2.1 (`_desk/maxmahon/5s3t/files/sappe/probe.py` → `probe_out.txt`) — annual 2022–2025, quarterly to Q3/2026, dividends, closes | Q3/2026 (30 Sep 2026); closes to 15 Dec 2026 | 2026-12-16 |
| SC | Screener cache `data/screener_cache/2026-12-16/SAPPE.BK.json` (`yearly_metrics`, thaifin/SETSMART) 2012–2025, as printed in FS A5 / A6 | FY2025 | 2026-12-16 |
| OR25 | 56-1 One Report 2025 (Thai) https://www.sappe.com/wp-content/uploads/2026/05/2025_56-1-One-report-2025_TH_compressed.pdf — §1.1 history / projects, §1.2.1 revenue by market and product group, §1.3.4 shareholders, §1.6 dividend policy, §2.2.4 FX, property section, §4 MD&A, ratio table p.22 (local `dl/…TH_compressed.txt`, `or25_mda.txt`) | FY2025 | 2026-12-16 |
| OR24 | 56-1 One Report 2024 (Thai), local `dl/or2024.pdf` (source URL not recorded) | FY2024 | 2026-12-16 |
| FS25 | FY2025 audited statements (EN) https://www.sappe.com/wp-content/uploads/2026/06/Sappe_FS-Signed-EN-YE25.pdf — scanned; note 46 segment table, FX exposure pp.52–54 read from page images | FY2025 | 2026-12-16 |
| FS24 | FY2024 statements https://www.sappe.com/wp-content/uploads/2026/05/2024q4.pdf (p.46 geography) | FY2024 | 2026-12-16 |
| Q3FS | Q3/2026 statements (EN) https://www.sappe.com/wp-content/uploads/2026/11/SAPPE-Q3.26_FS-EN-13-Nov-26.pdf — note 8 geography, note 5 capex | 30 Sep 2026 | 2026-12-16 |
| MDQ3 | MD&A Q3/2026 https://www.sappe.com/wp-content/uploads/2026/11/MDA-Q3_2026-EN.pdf (13 Nov 2026) | Q3/2026 | 2026-12-16 |
| MDQ2 / MDQ1 | MD&A Q2/2026 https://www.sappe.com/wp-content/uploads/2026/08/MDA-Q2_2026-EN-R2-1.pdf (11 Aug 2026) · MD&A Q1/2026 https://www.sappe.com/wp-content/uploads/2026/05/md2026q1.pdf (14 May 2026) | as dated | 2026-12-16 |
| MD24 / MD23 / MD22 | Full-year MD&As https://www.sappe.com/wp-content/uploads/2026/05/md2024q4.pdf (24 Feb 2025) and the FY2023 / FY2022 equivalents (local `dl/md2023q4.txt`, `md2022q4.txt`) | as dated | 2026-12-16 |
| DK | Analyst-meeting decks Q3/2024 and Q1–Q4/2025, e.g. https://www.sappe.com/wp-content/uploads/2026/05/am2025q4.pdf (≈Mar 2026) | as dated | 2026-12-16 |
| F561 | Form 56-1 FY2016 (Thai) https://www.sappe.com/wp-content/uploads/2020/12/%E0%B9%81%E0%B8%9A%E0%B8%9A%E0%B8%9F%E0%B8%AD%E0%B8%A3%E0%B9%8C%E0%B8%A1-56-1_2559-TH.pdf (local `dl/f561_2559.txt`) — registration date, family history, par split | FY2016 | 2026-12-16 |
| ACN | ACN Newswire IPO release https://www.acnnewswire.com/press-release/english/17171/ (June 2014) | Jun 2014 | 2026-12-16 |
| KI | Kaohoon International https://www.kaohooninternational.com/markets/595996 (3 Dec 2026, TISCO forecast + management 2027 view) · 16 Mar 2026 article (2026 target) | as dated | 2026-12-16 |
| PP | panphol.com and stockanalysis.com dividend tables (DPS per fiscal year) | Dec 2026 | 2026-12-16 |
| TX | Sugar-tax items, all `snippet`: Thailand final phase 1 Apr 2025 (Nation Thailand / Bangkok Post) · Philippines DoF proposal 6 → 20 PHP/litre (Philstar 17 Sep 2026) · Indonesia sugary-drink tax postponed to H2 2027 (Jakarta Post 24 Oct 2026) | as dated | 2026-12-16 |
| CN | research/niwes-candidates-2026-12-14.md section 4 (PTTEP / KTC / AMATA / BBL / TCAP mid scenarios and DCA numbers) | 2026-12-11 closes | 2026-12-16 |
| CALC | Our arithmetic: `_desk/maxmahon/5s3t/files/sappe/calc.py` → `calc_out.txt` (imports `dca_yoc` from scripts/fact_sheet.py) | — | 2026-12-16 |

Web research for OR25 / FS25 / Q3FS / DK / KI / TX was run by a sub-agent on 2026-12-16; the company PDFs were downloaded to `_desk/maxmahon/5s3t/files/sappe/dl/` and the figures used below were re-read from the local text where text exists (MD&As, OR25, F561). The audited statements are scanned images — figures from them (geography, capex, FX exposure, assets under construction) were read from rendered pages and have one source only unless a second is named.

Unreachable / not found this round: Mogu Mogu's own share of revenue (the company reports product groups, not brands) · revenue by individual country · an independent market-size series for RTD juice / functional drinks · copycat competitors by name · SET Form 59 (director trading) filings · SEC Thailand database query (search level only) · set.or.th (JS), kaohoon.com / bangkokpost / prachachat (blocked).

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% target is not judged):**

1. **Yield today clears the 5% rule, on profit that is almost all normal.** FY2025 DPS 1.75 ÷ 32.40 = **5.4%** · 3-year average 6.4% (FS A10, CALC). FY2025 reported EPS 2.53; **normal EPS 2.47** after removing the fair-value gain on money-market funds (8.5 m) and the net FX gain (14.0 m), after tax (section 2.3). Payout 69% of reported / 71% of normal profit.
2. **Must-answer 1 — T4 is lit because of a one-off factory build paid out of the cash pile, not because operations stopped producing cash.** Capex 779 / 1,418 / 545 m in 2023–25 (Y; statements agree to the decimal with PPE + intangibles) against two board-approved projects of 1,630 m (Jun 2023) and 750 m (Mar 2024) (OR25). OCF − capex vs dividends paid: 2022 2.07× · 2023 1.74× · **2024 −0.16× · 2025 0.42×** · 9M/2026 1.20×. Dividends were paid by running cash + money-market funds down from 2,532 m (2023) to 1,218 m (2025); 1,300 m at Q3/2026. Capex is falling (≈250 m annualised in 2026) — **but** both projects are still "under construction" and their start dates slipped to 2027 and 2028–29 (DK Q4/2025), the plant ran at 53% utilisation in 2025, and capital commitments were 258 m at end-2025 (FS25). Temporary on the evidence so far; the second project is not yet spent.
3. **Must-answer 2 — export is 70–80% of sales, Asia half of it; one product group is 71%; the FX hit came through costs.** 2025: Thailand 29.5% · Asia 45.0% · Europe 15.0% · America 7.0% · others 3.5% (FS25). Fruit juice / juice drinks (Mogu Mogu, Sappe Aloe Vera) = 70.6% of sales (83.4% in 2023). Mogu Mogu alone: not found. Two customers ≈24% of sales (FS25). Export is priced mostly in USD with baht costs; the stronger baht (USD/THB 35.2 → 32.7) cost 198.9 m in 2025 cost of sales (DK Q4/2025).
4. **Must-answer 3 — growth since 2015 came about two-thirds from earnings and one-third from paying out more.** DPS 0.42 → 1.75 (+15.3%/yr) while EPS 1.00 → 2.53 (+9.7%/yr) and payout 42% → 69% (CALC). And the earnings growth came in one burst: EPS was flat 2016 → 2021 (1.36 → 1.34), jumped to 4.06 in 2024 on an export boom, fell back to 2.53 in 2025 and ≈2.28 on the trailing four quarters (9M/2026 profit −12.9%). Scenarios proposed: **0 / 4 / 7%** (section 4.1), against the fact sheet's mechanical 9.7 / 9.9 / 10%.
5. **Year-5 dividend (FY2030): 1.75 / 2.13 / 2.45 baht** = 5.4% / 6.6% / 7.6% of today's price — the C2 line (5%) is met in all three cases, the bad case only just.
6. **Must-answer 4 — family control.** The four Ruckariyapong family members hold 68.3% directly, 74.8% with two nominee accounts (OR25, register 30 Dec 2025); four of ten directors; CEO Piyajit since 2015 (`snippet`). CGR 5 stars (MDQ3). The Klong 13 factory and the Bangchan office stand on land leased from the major-shareholder group (OR25). Dividend policy floor = 40% of company-only net profit (OR25 §1.6); actual payout 40–82% of consolidated EPS every year 2015–2025. No SEC case found (search level).
7. **Balance sheet: no borrowing.** Interest-bearing debt = leases only (49 m, Q3/2026); total liabilities / equity 0.26 (FS A6, OR25 0.25).
8. **Fact for the 4-stock plan:** a consumer / export business — a new industry next to AMATA and two banks. Its cut years (2018 −4%, 2025 −22%) do not coincide with the 2009 / 2015 / 2020 cut years of AMATA, PTTEP or the banks; in 2020 SAPPE raised its dividend (+23%). Its own risk is different: one product family sold mostly abroad, and a share price that went 86.50 → 30.75 in two year-ends (2023 → 2025).

**Decisions left to Art + head:** (a) accept 0 / 4 / 7% as earnings-based scenarios or set others; (b) whether the 2025 drop is a one-off destock (temporary, H2) or the end of a boom that was itself the abnormal part — FY2026 results (≈Feb 2027) and the FY2026 DPS are the first test; (c) whether a 70%-export, one-product-family company fits "buy every month for 10–20 years"; (d) whether the related-party land lease and 40% policy floor matter for a family-controlled holding.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year — two sources + EPS + payout

One payment a year, XD in April–May of year N+1 for FY N (Y dividend dates). No interim and no special dividend found in any source (PP, Y, OR25). Par 1 baht since 2013 (F561); no split since listing (Y).

| FY | DPS (PP / FS A1) | yahoo (Y), XD date | YoY | EPS (SC) | Net profit to owners, m (Y / MD&A) | Payout on EPS |
|---|---:|---|---:|---:|---|---:|
| 2014 | 0.31 | 0.307, 29 Apr 2015 | — | not in SC | 361 (SC) | — |
| 2015 | 0.42 | 0.42, 28 Apr 2016 | +37% | 1.00 | 301 (SC) | 42% |
| 2016 | 0.54 | 0.54, 3 May 2017 | +29% | 1.36 | 410 (SC) | 40% |
| 2017 | 0.69 | 0.69, 7 May 2018 | +28% | 1.32 | 401 (SC) | 52% |
| 2018 | 0.66 | 0.66, 29 Apr 2019 | −4% | 1.17 | 352 (SC) | 56% |
| 2019 | 0.83 | 0.83, 9 Apr 2020 | +26% | 1.33 | 403 (SC) | 62% |
| 2020 | 1.02 | 1.02, 10 May 2021 | +23% | 1.25 | 380 (SC) | 82% |
| 2021 | 1.10 | 1.10, 6 May 2022 | +8% | 1.34 | 411 (SC) | 82% |
| 2022 | 1.65 | 1.65, 9 May 2023 | +50% | 2.12 | 653.2 / 653 (Y / SC) | 78% |
| 2023 | 2.18 | 2.18, 24 Apr 2024 | +32% | 3.49 | 1,074.2 (Y = MD24) | 62% |
| 2024 | 2.25 | 2.25, 22 Apr 2025 | +3% | 4.06 | 1,252.5 (Y = MD24) | 55% |
| 2025 | **1.75** | 1.75, 29 Apr 2026 | **−22%** | 2.53 | 776.2 (Y = OR25 §4) | 69% |
| 2026 | no interim | — | — | 9M 570.4 m (MDQ3) | — | — |

Reading: every year agrees on two sources (PP + Y; FS A1 uses set.or.th for 2021–2025 and yahoo before; DC-1 met). Cuts: 2018 (−4%) and 2025 (−22%) — one cut ≥10% in 12 years. The FY2025 dividend cash-out was 531.4 m (Y, Q2/2026 cash flow); a total of 539.5 m in the company notice (sappe.com/?p=40083, via sub-agent) — the gap fits treasury shares not receiving the dividend (`guess:`). The company's own ratio table prints payout 86.63% (2025), 52.98%, 48.42%, 51.66% (2024–22) (OR25 p.22) — higher than the consolidated figures above in 2025; `guess:` it is measured on company-only profit, which the policy uses.

Dividend CAGR by window (FS A3): 5y 11.4% · 10y 15.3% — both include payout widening (section 2.2).

### 2.2 Growth since 2015 — from earnings or from payout? (Must-answer 3)

| Window | EPS | EPS CAGR | DPS | DPS CAGR | Payout | Base year normal? |
|---|---|---:|---|---:|---|---|
| 2015 → 2025 (10 y) | 1.00 → 2.53 | **9.7%** | 0.42 → 1.75 | 15.3% | 42% → 69% | 2015 profit fell from 361 m (2014) — low-ish base |
| 2016 → 2025 (9 y) | 1.36 → 2.53 | **7.1%** | 0.54 → 1.75 | 14.0% | 40% → 69% | yes |
| 2015 → 2021 (pre-boom, 6 y) | 1.00 → 1.34 | 5.0% | 0.42 → 1.10 | 17.4% | 42% → 82% | yes |
| 2016 → 2021 (5 y) | 1.36 → 1.34 | **−0.3%** | 0.54 → 1.10 | 15.3% | 40% → 82% | yes — flat earnings, dividend doubled on payout |
| 2021 → 2025 (4 y) | 1.34 → 2.53 | 17.2% | 1.10 → 1.75 | 12.3% | 82% → 69% | the export boom window |
| 2024 → 2025 | 4.06 → 2.53 | −37.7% | 2.25 → 1.75 | −22.2% | 55% → 69% | 2024 = boom peak |
| Trailing 4 quarters to Q3/2026 | 2.28 (691.7 m ÷ 302.8 m shares) | −10% vs FY2025 | — | — | — | 9M/2026 profit −12.9% (MDQ3) |
| Revenue 2015 → 2025 | 2,514 → 5,253 m | 7.6% | — | — | — | 2016 → 2021 4.9%; 2021 → 2025 11.1% |

Split of the 2015 → 2025 dividend growth (log shares, CALC): **earnings 65%, payout widening 35%**. The payout share is larger in the 2016 → 2021 window (all of it). Under deep-dive.md, payout widening does not repeat; with payout already 69–71% (82% in 2020–21), there is limited room left to widen.

### 2.3 Normal EPS — reported profit minus non-operating items

SAPPE's MD&A has no "normal profit" line. Items in the P&L that do not come from making and selling drinks: fair-value gain on current financial assets (money-market funds), net FX gain / loss, loss on disposal of a subsidiary (2024, Sappe Europe). Removed after tax at each year's effective rate; shares = net profit ÷ SC EPS.

| FY | Net profit to owners, m | FV gain | FX gain (loss) | Other | Removed after tax | Normal profit, m | Reported EPS | **Normal EPS** | Source |
|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| 2022 | 653.2 | 7.5 | (8.5) | — | −0.8 | 654.0 | 2.12 | **2.12** | OR25 other-income table · MD22 |
| 2023 | 1,074.2 | 22.7 | 9.3 | — | 25.4 | 1,048.8 | 3.49 | **3.41** | OR25 · MD23 |
| 2024 | 1,252.5 | 25.4 | 19.2 | disposal loss (2.5) | 34.1 | 1,218.4 | 4.06 | **3.95** | OR25 · MD24 |
| 2025 | 776.2 | 8.5 | 14.0 | — | 18.7 | 757.5 | 2.53 | **2.47** | OR25 §4 · OR25 ratio table |

Cross-check: yahoo's "normalized income" 756.7 m (2025) / 1,216.3 m (2024) (Y) vs ours 757.5 / 1,218.4. Not removed: the 2023 JV loss (20.1 m, WOPE JV, being wound up from Aug 2024) and the 2023 impairment charge (19.7 m) — both operating-related, small; removing them would raise 2023 normal EPS to ≈3.52. The bigger FX effect sits in cost of sales (198.9 m in 2025, DK Q4/2025) and is not a one-off: it is the cost of a baht-cost / USD-revenue business.

### 2.4 Revenue, profit, cash (million baht; Y for 2022–2026, SC earlier)

| Year | Revenue | Gross margin | Net profit to owners | OCF | Capex | OCF − capex | Dividends paid | Cover | Cash + money-market funds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2016 | 2,712 | — | 410 | 671 | 277 | 394 | ≈166 (FS est.) | 2.4× | — |
| 2019 | 3,299 | — | 403 | 606 | 388 | 218 | ≈256 (est.) | 0.9× | — |
| 2021 | 3,444 | — | 411 | 693 | 216 | 478 | ≈339 (est.) | 1.4× | — |
| 2022 | 4,566 | 40.8% | 653.2 | 1,015.0 | 316.1 | 698.9 | 338.1 | 2.07× | 2,128.5 |
| 2023 | 6,053 | 44.8% | 1,074.2 | 1,663.7 | 779.4 | 884.2 | 508.7 | 1.74× | 2,531.6 |
| 2024 | 6,775 | 46.4% | 1,252.5 | 1,308.0 | 1,417.8 | **−109.8** | 670.7 | **−0.16×** | 1,775.3 |
| 2025 | 5,253 | 44.3% | 776.2 | 836.2 | 545.4 | **290.8** | 693.6 | **0.42×** | 1,217.8 |
| 9M/2026 | 4,371 | 44.7% | 570.4 | 825.1 | 188.5 | 636.6 | 531.4 | 1.20× | 1,300.2 (30 Sep) |

Two-source check: revenue, net profit = Y = OR25 MD&A tables for 2022–2025 · OCF 2025 836.2 (Y) vs 838 (SC) · capex 2025 545.4 (Y) = 495.6 PPE + 49.8 intangibles (FS25 via sub-agent) and 545 (SC) · 2024 1,417.8 (Y) = 1,388.7 + 29.0 · 2023 779.4 = 776.5 + 3.0 · 9M/2026 capex 188.5 (Y quarters) vs 218.1 PPE (Q3FS note 5 via sub-agent) — not reconciled. Buybacks on top: 26.4 m (2024), 169.2 m (2025), 13.3 m (9M/2026) (Y).

### 2.5 Debt and liabilities (million baht)

| | 2022 | 2023 | 2024 | 2025 | Q3/2026 |
|---|---:|---:|---:|---:|---:|
| Total liabilities (Y = FS A6) | 1,201 | 1,784 | 1,430 | 1,129 | 1,271 |
| Equity to owners (Y) | 3,258 | 3,818 | 4,392 | 4,335 | 4,375 |
| Total liabilities / equity | 0.37 | 0.47 | 0.33 | 0.26 (OR25: 0.25) | 0.29 |
| Interest-bearing debt (all leases, Y) | 82 | 70 | 52 | 57 | 49 |
| Interest cover (OR25 p.22) | 553× | 831× | 514× | 491× | — |

No bank borrowing or debentures in any year shown. The 2023 rise in liabilities was payables and accruals at the boom peak (OR25 §4: 2025 decline "mainly other current payables").

---

## 3. D1–D18 one by one

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **Yes: 5.4%** (1.75 ÷ 32.40) · 3-year average 6.4% (2.18 / 2.25 / 1.75 on today's price) · **Normal EPS FY2025 = 2.47** vs reported 2.53: removed the fair-value gain on money-market funds 8.5 m and the net FX gain 14.0 m (pre-tax; 18.7 m after tax at 16.9%) because neither comes from selling drinks and both move with markets (section 2.3) · DPS 1.75 = 71% of normal EPS → paid from normal profit · no loss year in the data (2012–2025, FS A5) | FS A10 A12 · OR25 §4 (FY2025) · Y | number+person | high |
| D2 year-5 dividend ≥5% of today's price? | **Yes in all three cases; bad case at the line.** Base FY2025 DPS 1.75, payout held at the FY2025 level, normal-EPS growth 0 / 4 / 7% (section 4.1) → FY2030 DPS **1.75 / 2.13 / 2.45** = 5.4% / **6.6%** / 7.6% of 32.40 (CALC) · DPS could fall 7% (to 1.62) and still be 5% of today's price · Confidence rests on: brand sold in 100+ countries (MD24), domestic sales up every year 2022–2025 (1,055 → 1,551 m, OR25), 9M/2026 sales +8.2% with Q3 +17.1% (MDQ3), no debt · **Obstacles:** (1) 9M/2026 profit −12.9% even with sales up, because selling expenses rose 29.6% (MDQ3) — the trailing EPS 2.28 is already 10% under the base; (2) export demand swings with importer stocking (2024 overstock → 2025 −31.5% export, OR25); (3) baht strength (2025 COGS +198.9 m, DK); (4) sugar taxes — Thailand final step Apr 2025, Philippines proposal 6 → 20 PHP/litre, Indonesia from H2 2027 (TX `snippet`); (5) payout already 69–71% — no room to lift DPS faster than EPS | CALC · OR25 · MDQ3 · DK · TX | number+person | medium |
| D3 (only if yield 2–3%) | Not applicable — yield 5.4%, SAPPE enters through C1, not C3. For the record: dividend streak = 0 years (FY2025 −22%); 35% of 2015–25 dividend growth was payout widening (section 2.2) | FS A1 A12 · CALC | number | high |
| D4 if business dips, can the dividend hold? | **Partly — it did not hold in 2025.** EPS can fall 30.8% (29.1% on normal EPS) before payout hits 100% (FS A5, CALC) · worst EPS year = 2025 (−37.7%), and the board cut DPS 22% rather than pay from cash · 2018 EPS −11% → DPS −4% · 2020 EPS −6% → DPS +23% (payout 62% → 82%) · cash + money-market funds 1,300 m at Q3/2026 = 2.45 years of the FY2025 dividend (531 m) (Y, CALC); FS prints 1.0 year on cash alone · Niwes C4 asks that the level is kept "even if the business falls somewhat" — the one real fall (2025) produced a 22% cut | FS A2 A5 · Y · CALC | number+person | high |
| D5 revenue / profit / dividend streaks, breaks, why | Revenue up 9 of 13 years; streak 0 (2025 −22.5%) · EPS streak 0 (2025 −37.7%) · DPS streak 0 (2025 −22%) · breaks: 2015 (revenue −11%, profit −17%), 2017–18 (EPS 1.36 → 1.17), 2020 (−1% revenue), 2025 · 2025 cause per OR25 §4: export orders slowed on geopolitics (Middle East, Europe), importers ran down stock after heavy 2024 buying, FX; gross margin 46.4% → 44.3%, utilisation 61% → 53% (DK) · DK 2025 quarterly detail: Indonesian distributors overstocked before an early Ramadan, UK / France carried 2024 stock (cleared by Q2/2025), Korea weak + competition, US tariffs from Q2 · 2026: sales back up (+8.2% 9M), profit not (−12.9%) · temporary vs permanent: not yet provable — see D15 B1 | FS A1 A5 · OR25 §4 · DK · MDQ1–Q3 | number+person | medium |
| D6 how old, how big | Family business since **1973** (Piyajit snack brand); company registered **10 May 1988** as Sap Anan General Food Co., Ltd.; public company 5 Sep 2013 (F561 lines 86–89, OR25 §1.1) · listed on SET **June 2014** — first trading 25 Jun 2014 at 13.50 (ACN); yahoo price history and first dividend (XD Apr 2015) start there (Y) → 38 years incorporated, 12 years listed · dividend paid 12 years without a gap (every year since listing, FS A1) · market cap 9,811 m at 32.40 × 302.8 m shares (CALC; Y 9,810 m) — above our 5 bn gate, the smallest of the names studied this round · written to manual_facts | F561 · OR25 · ACN · Y · FS | number | high (listing date: one dated source + price history) |
| D7 does management look after shareholders? | Section 3B (Must-answer 4). Short: policy "not less than 40% of net profit after corporate income tax and all legal reserves, on the company-only statements" (OR25 §1.6) · paid 40–82% of consolidated EPS every year 2015–2025, never below the floor · buyback 2025 (up to 5 m shares / 250 m; treasury 5.4–5.5 m shares, Y) · family 68–75%, related-party land lease, 5-star CGR, no SEC case found | OR25 · Y · MDQ3 | person | medium |
| D8a is the industry declining? | **No figure found for the industry itself.** Independent RTD-juice / functional-drink market data: not found (looked at: OR25 industry section, DK decks, web search; one `snippet` of a CEO quote "functional drink market ≈7 bn baht in 2023") · company proxy: domestic sales +13.1% (2025) and +1.6% (9M/2026); export −31.5% (2025) then +11.1% for 9M/2026 (sum of export regions, Q3FS) · Sappe Beauti #2 functional drink in Thailand with 33% share (Nielsen via DK Q4/2025) · nothing in the data shows a shrinking category; the swing is in SAPPE's export orders | OR25 · Q3FS · DK | person | low |
| D8b what disrupts it easily, already happening? | (1) **Importer stocking cycles** — happened 2024–25 · (2) **FX** — baht strength 2025 (happening) · (3) **Sugar taxes** — Thailand in force (top rate 5 baht/litre for >18 g/100 ml from Apr 2025); Philippines bill 6 → 20 PHP/litre (not law); Indonesia planned H2 2027 (TX `snippet`) — Mogu Mogu is a sweetened juice drink; OR25 lists reformulation as a risk · (4) **Copycats / local brands** — OR25 risk section names "intense competition" and DK names Korea; named rivals not found · (5) **Trade measures** — US tariffs from Q2/2025 (DK) · (6) **Raw-material / packaging prices** — resin and plastic up since Q2/2026 on the Middle East (MDQ3) | DK · OR25 · MDQ3 · TX | person | medium |
| D9 market leader? why can't rivals catch up? | **Niche leader, not a dominant one.** Mogu Mogu: exported to 100+ countries, best-selling export product with Sappe Aloe Vera (MD24); its market share: not found · Sappe Beauti #2 functional drink in Thailand, 33% (DK, Nielsen FY2025) · gross margin 44–46% (2023–25) is a sign of brand pricing in a drinks business, but the product (juice with nata de coco chunks) is not protected by anything we found — a Niwes-style "No. 1 that competitors cannot fight" (Q2, unconfirmed wording) is not shown | MD24 · DK · OR25 | person | low |
| D10 cash ample? | **Yes, but thinner than in 2023.** Cash 680 m + money-market funds 620 m = 1,300 m (30 Sep 2026, Y) vs current liabilities ≈1,000 m (current ratio 2.2, OR25) and a dividend of ≈530 m · cash + funds 2,532 (2023) → 1,775 (2024) → 1,218 (2025) as dividends + buyback + the factory build exceeded free cash flow · A7 (FS): below 1× in 2014, 2015, 2017, 2019, 2020 (estimated dividends) and 2024, 2025 (actual) | Y · FS A7 · OR25 | number | high |
| D11 low debt vs industry? | **Yes.** No borrowings; leases 49 m; total liabilities / equity 0.26 (FS A6) / 0.25 (OR25) · peer ratio not looked up this round (no peer with the same profile on the SET was checked) · T6 not flagged | FS A6 · Y · OR25 | number | high |
| D12 crises 2008 / 2020: paid? cut? recovered? | **2008: not listed (IPO 2014), no data.** 2020: paid and **raised** (DPS 0.83 → 1.02) while EPS fell 6% (1.33 → 1.25) and revenue 1% — payout 62% → 82% (FS A1 A5) · the real stress test was 2025 (export bust): DPS −22%, not back yet | FS A1 A2 A5 | number | high (2020) |
| D13 hidden assets? | **None of size found.** Cash + funds 1,300 m = 13% of market cap · associates / JVs: Danone Sappe 25%, ConnectX 14.9% (after swapping part of M-Intelligence), All Coco Group 51% (consolidated; net profit 51 m in 2025, DK) · the factory land is **not owned** (leased from the family, purchase option at appraisal unused, OR25) — no hidden land · assets under construction ≈1,128 m (FS25 page image, figure cut off → approximate) = capacity not yet earning | Y · OR25 · DK · FS25 | number+person | medium |
| D14 is today's price reasonable? | PE 12.8 on FY2025 reported EPS · **13.1 on normal EPS 2.47** · 14.2 on trailing EPS 2.28 (CALC; FS: system PE 14.2) · PBV 2.24 (Q3/2026 equity; FS 2.31 on FY2025) · yield 5.4% = 90th percentile of its own 10 year-end yields → FS label **"cheap vs itself"** (our rule) · year-end PE 2016–2025: 23.4 · 20.5 · 11.7 · 15.0 · 15.4 · 19.5 · 20.9 · 24.8 · 16.7 · 12.2 (FS A10) · P3 "PE < 10" (weak evidence): not met · 52-week close range 29.00–38.00 → 36% of the range (Y) · a 20–30% fall = 22.7–25.9 baht → 6.8–7.7% on the FY2025 DPS | FS A10 · Y · CALC · section 7 | number+person | high |
| D15 what do we want to believe? | Table in section 5A (4 beliefs, each with counter-evidence + falsifier tied to a T flag) | — | person | — |
| D16 "wrong-track" flags | Section 6: T1–T6 defined for an export beverage maker, each mapped to a D15 belief; state today: T1 ✅ (one year down) · T2 ✅ (8.0% mid) · C2 ✅ (6.6% mid) · T3 watch (normal EPS −37% in 2025, trailing −10% more) · **T4 lit (2024, 2025)** — cause in section 3A · T5 watch · T6 ✅ | FS · CALC | number+person | — |
| D17 good enough to add? what concentration grows? | Facts, no recommendation: it would be the only consumer-goods / export name next to AMATA (industrial estates) and two banks — a new industry and a cut history that does not overlap theirs (2018, 2025 vs 2009 / 2015 / 2020) · starting yield 5.4% vs AMATA 4.5 / BBL 5.6 / TCAP 4.6 / PTTEP 6.2 / KTC 5.0% (CN) · mid-case DCA year 10 6.6 / 8.0% vs PTTEP 7.2 / 8.3 and KTC 6.2 / 7.4 (section 4.3) · but: smallest company of the six (9.8 bn), family-controlled, one product family = 71% of sales, export 70%+, and its 2025 fall (EPS −38%) is bigger than any one-year fall of the banks · Art does not use the 5-stock / 5-industry rule (2026-10-19) | CN · CALC · OR25 | person | — |
| D18 (AMATA-specific) lumpy revenue / suspicious cache EPS | Not an AMATA question; the analogous check: cache EPS 2022–2025 = net profit ÷ shares to the cent (2.12 / 3.49 / 4.06 / 2.53 vs 653.2 / 1,074.2 / 1,252.5 / 776.2 m on 306.8–308.5 m shares) — no cache error found · SAPPE's "lumpy" element is export ordering (importer stocking) — answered in D5 and 3A/3C · FY2014 EPS not in SC (IPO year, share count changed mid-year) | SC · Y | number | high |

---

## 3A. T4 is lit — why, and is it temporary? (Must-answer 1)

T4 (FS): cash after investment below dividends paid two years running — 2024: −110 vs 671 m; 2025: 293 vs 694 m.

| | 2022 | 2023 | 2024 | 2025 | 9M/2026 | Source |
|---|---:|---:|---:|---:|---:|---|
| OCF | 1,015 | 1,664 | 1,308 | 836 | 825 | Y (SC 1,015 / 1,664 / 1,308 / 838) |
| Capex (PPE + intangibles) | 316 | 779 | **1,418** | 545 | 189 | Y = FS25 (2023–25) |
| OCF − capex | 699 | 884 | −110 | 291 | 637 | Y |
| Dividends paid | 338 | 509 | 671 | 694 | 531 | Y |
| Buyback | 0 | 13 | 26 | 169 | 13 | Y |
| Cash + money-market funds, year end | 2,129 | 2,532 | 1,775 | 1,218 | 1,300 | Y |
| Net PPE | 1,132 | 1,718 | 2,923 | 3,126 | 3,125 | Y |

**Why:** two board-approved projects — (1) new factory building, warehouse and machinery, up to **1,630 m** (board June 2023); (2) machinery, up to **750 m** (board March 2024); both funded from operating cash (OR24, OR25 §1.1.2). Capex 2023–25 totalled 2,743 m, of which the excess over the 2022 level (316 m) is ≈1,800 m. Net PPE nearly tripled (1,132 → 3,126 m). In 2025 operating cash also fell (1,308 → 836 m) with profit. Dividends + buyback were paid from the cash / fund pile: −1,314 m from end-2023 to end-2025.

**Is it temporary?**
- For temporary: capex fell to 545 m (2025) and 189 m in 9M/2026 (≈250 m annualised); 9M/2026 OCF − capex covered dividends paid 1.20×; cash + funds rose back to 1,300 m at Q3/2026; management told KI (3 Dec 2026) there are "no large-scale capital projects planned for 2027", spending goes to automation / AI.
- Against / unknown: the two projects are still listed as "under construction", with start dates moved from 2025 / 2026 (DK Q3/2024) to **2027 (+25–30% capacity, 1,630 m)** and **2028–29 (+20–25%, 750 m)** (DK Q4/2025); assets under construction ≈1,128 m at end-2025 (FS25, approximate) and capital commitments 258.4 m (187.3 m end-2024) (FS25) → some spending remains; the plant ran at **53% utilisation** in 2025 (DK), so the new capacity (≈202k → ≈329k tons/year) is not needed until export volumes return well above the 2024 level.
- `guess:` T4 turns off in FY2026 (9M already 1.20×); it relights only if the 750 m machinery project is spent in one year while profit stays at the 2025 level.

## 3B. Family / management control and governance record (Must-answer 4)

| Item | Fact | Source + date |
|---|---|---|
| Ownership | Piyajit 17.81% · Adisak 16.90% · Arnupap 15.30% · Thanarat 15.08% (family, Ruckariyapong) → 65.1% · Anant 1.65% (family) · plus UBS Singapore 3.28% (of which Arnupap 3.24%) and BNP Singapore 3.24% (Thanarat) → family **68.29% direct, 74.78% incl. nominees** · DBS 3.20% · Thai NVDR 1.56% · free float ≈25% | OR25 §1.3.4, register 30 Dec 2025 (via sub-agent; single source) |
| Board / management | 10 directors, 4 from the family; Chairman Natee On-In (independent); Vice-Chairman / Executive-Committee Chairman Adisak; President Anant; CEO Piyajit (since Feb 2015, `snippet` MarketScreener); CTO Arnupap · no leadership change found in 2026 | OR25 · MDQ3 |
| Family dealing in shares | 2025 director table shows only small increases (+0.02% to +0.11%); no sale found 2023–2026 (search level; SET Form 59 not checked) | OR25 · search 2026-12-16 |
| Related-party | Klong 13 factory (since 2012) and Bangchan office stand on land of the **major-shareholder group**, leased (20-year lease Oct 2013 – Sep 2033); the company holds an option to buy at an independent appraisal price, not used; rent ≈190–194 k baht/month (OR25 property section, line 2722 of the local text confirms the major-shareholder lease) | OR25 |
| Dividend policy | "not less than 40% of net profit after corporate income tax and after all legal reserves, based on the company-only statements" (translation; Thai wording in manual_facts) — paid 40–82% of consolidated EPS 2015–2025 | OR25 §1.6 |
| Buyback | June–Dec 2025 programme, up to 5 m shares / 250 m; treasury 5.4–5.5 m shares (Y); Share Issued falls 308.3 → 302.8 m at Q3/2026 (Y) — `guess:` treasury shares cancelled | OR25 · Y |
| Governance ratings | CGR 5 stars (MDQ3, 13 Nov 2026; MDQ2 said 4 stars) · SET ESG Rating A · CAC certified | MDQ3 · MDQ2 |
| Regulator cases | No SEC Thailand enforcement found on the company, directors or the family (Thai + English search, `snippet` level; sec.or.th not queried — DC-4 not fully met) | search 2026-12-16 |
| Deals that touch minorities | Sappe Europe s.r.o. sold Mar 2024 (loss 2.5 m); WOPE JV with Workpoint (60%) wound up from Aug 2024; M-Intelligence 70 m for 16.21%, part swapped into ConnectX (14.9%); new PT Mogu Mogu Indonesia (Aug 2026) and SAPPE Philippines capital increase — none with the family as counterparty found | OR25 · MDQ3 |

Reading (person): the family controls the company outright; minorities depend on the board's dividend choice above a 40% floor that is measured on company-only profit. Record so far: payout never near the floor in 11 years; the land lease is the one standing related-party flow.

## 3C. Export by country, brand concentration, FX (Must-answer 2)

**Revenue by market (% of sales; statements note 46 / Q3FS note 8, single source each, the totals equal OR25 §1.2.1):**

| | 2023 | 2024 | 2025 | 2025 YoY | 9M/2025 | 9M/2026 | 9M YoY |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sales, m | 6,052.6 | 6,775.4 | 5,252.6 | −22.5% | 4,038.9 | 4,371.1 | +8.2% |
| Thailand | 19.0% | 20.2% | 29.5% | +13.1% | 30.2% | 28.3% | +1.6% |
| Asia (annual: incl. Middle East) | 50.0% | 51.6% | 45.0% | −32.3% | 35.9% | 39.0% | +17.5% |
| Europe | 23.4% | 18.6% | 15.0% | −37.5% | 15.4% | 13.9% | −2.6% |
| America | 4.5% | 6.6% | 7.0% | −17.8% | 6.5% | 8.7% | +44.1% |
| Others (9M: Middle East & others) | 3.1% | 3.0% | 3.5% | −11.1% | 12.0% | 10.2% | −8.3% |
| **Export total** | 81.0% | 79.8% | 70.5% | −31.5% | 69.8% | 71.7% | +11.1% |

The Q4/2025 deck splits the Middle East out of Asia for 2025: Asia 35.7% (−25.9%), Europe 15.5% (−35.3%), Middle East & others 12.3% (−44.8%), America 7.0% (−17.7%) (DK). Country level: not found; growth named in MDQ3 = Philippines and India (Q3/2026); 2024 growth = Middle East +195.8% (MD24) — the region that then fell most in 2025.

**Product / brand concentration (OR25 §1.2.1):**

| Product group | 2023 | 2024 | 2025 |
|---|---:|---:|---:|
| Fruit juice / juice drinks (Mogu Mogu, Sappe Aloe Vera …) | 83.4% | 78.8% | **70.6%** (3,709 m) |
| Functional drinks (Sappe Beauti, B'lue) | 8.7% | 13.8% | 21.0% (1,100 m) |
| Functional powder | 4.5% | 4.7% | 5.8% |
| Healthier snack | 3.4% | 2.6% | 2.5% |
| Supplements / other | 0.1% | 0.1% | 0.1% |

Mogu Mogu alone: **not found** (looked at OR24, OR25, five decks, MD&As, web). Customer concentration: two major customers ≈1,467 / 1,406 / 1,277 m = 24.2% / 20.8% / 24.3% of sales (2023–25, statements via sub-agent, CALC).

**FX exposure:**
- Export invoiced mostly in USD; main raw materials bought in baht (OR25 §2.2.4) → a stronger baht cuts margin
- Policy: forward contracts up to 75% of expected FX sales over the next 6 months; export customers pay in advance or by L/C (OR25). Open forwards 33.2 m at end-2024, none at end-2025 (FS25)
- Net FX gain in the P&L: 9.3 m (2023) · 19.2 m (2024) · 14.0 m (2025) · 12.0 m (9M/2026) (OR25, MD24, MDQ3 — two sources agree)
- Economic effect: USD/THB average 35.2 (2024) → 32.7 (2025); FX added 198.9 m to 2025 cost of sales; sales −22.5% reported vs −19.6% at constant FX (DK Q4/2025)

---

## 4. Dividend vs cost — facts only (the 7–12% target is a direction; no verdict)

### 4.1 Earnings-based growth scenarios (ours, not Niwes; for Art to confirm → config)

Rule (deep-dive.md): forward growth = normal-EPS growth, payout held at the FY2025 level (69–71%); dividend growth from payout widening does not count; abnormal base years excluded. FY2025 is the base: it is after the boom but before the 2026 margin squeeze — trailing EPS 2.28 is 10% lower, so the base is not a trough.

| Window | Base → end | CAGR | Base year normal? |
|---|---|---:|---|
| EPS 2016 → 2025 (9 y) | 1.36 → 2.53 | **7.1%** | yes |
| EPS 2015 → 2025 (10 y) | 1.00 → 2.53 | 9.7% | 2015 profit −17% vs 2014 → low base, flatters |
| EPS 2015 → 2021 (6 y, pre-boom) | 1.00 → 1.34 | 5.0% | same low base |
| EPS 2016 → 2021 (5 y) | 1.36 → 1.34 | −0.3% | yes — five flat years |
| EPS 2021 → 2025 (4 y) | 1.34 → 2.53 | 17.2% | one-off step-up from export expansion |
| Normal EPS 2022 → 2025 | 2.12 → 2.47 | 5.2% | 2022 normal; path went via a 3.95 peak |
| Revenue 2015 → 2025 | 2,514 → 5,253 m | 7.6% | — |
| Management: revenue ≥10%/yr for 3–5 years (OR25 §1.1.1); 2026 +10–15% → "low end" (KI 3 Dec 2026); 2027 ≈+15% (KI) · 2025 target was +5%, actual −22.5% (DK Q1/2025) | — | — | targets, not results |
| Broker (TISCO via KI 3 Dec 2026): 2026 net profit 767 m (−1%) | — | — | one forecast |
| Fact sheet A3 as printed: 5 y 15.1% · 10 y 9.7% → scenarios 9.7 / 9.9 / 10% | — | — | 5 y base FY2020 then the boom; mechanical rule — **replaced** |

| Case | Normal-EPS growth | Why this number | What has to be true |
|---|---:|---|---|
| Bad | **0%** | 2016–2021 EPS was flat for five years; 2026 trailing EPS is below the base; selling expenses are rising faster than sales | export stays near the 2025 level, marketing spend keeps rising |
| Mid | **4%** | Between the flat 2016–21 record and the 7.1% 2016–25 record; below management's ≥10% revenue target because 9M/2026 showed sales +8% turning into profit −13%; first years start from an EPS already under the base | sales grow ≈6–8%/yr with margins at the 2025 level; FX roughly stable |
| Good | **7%** | The 2016–2025 EPS record (7.1%) and the 10-year revenue record (7.6%) repeat | new capacity (2027, 2028–29) fills; Asia / Philippines / India growth holds; no sugar-tax hit |

All three sit under our 10% ceiling. The fact sheet's 9.7 / 9.9 / 10% is replaced.

### 4.2 Lump at today's price (yield = DPS of that year ÷ cost; CALC)

| Case | g | Year 5 (FY2030) DPS | @32.40 | @25.92 (−20%) | @19.44 (−40%) | Year 10 DPS | @32.40 | Year 15 DPS | @32.40 | Year 20 DPS | @32.40 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad | 0% | 1.750 | 5.4% | 6.8% | 9.0% | 1.750 | 5.4% | 1.750 | 5.4% | 1.750 | 5.4% |
| Mid | 4% | 2.129 | 6.6% | 8.2% | 11.0% | 2.590 | 8.0% | 3.152 | 9.7% | 3.834 | 11.8% |
| Good | 7% | 2.454 | 7.6% | 9.5% | 12.6% | 3.443 | 10.6% | 4.828 | 14.9% | 6.772 | 20.9% |

### 4.3 Monthly DCA — 10 / 15 / 20-year yield on all money invested

Same function as the fact sheet (`dca_yoc`, scripts/fact_sheet.py): equal money every month; yield = dividend received in year N ÷ all money put in by then. (A) buy for 10 years, then hold (fact-sheet rule; CN's year-20 column) · (B) keep buying every month through year N (the owner's 10–20-year plan). Each cell = **price grows with DPS / price flat**. The owner's real pattern (1–2 uneven buys a month) is not modelled.

| Case | g | Year 5 | Year 10 (A = B) | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---|---|---|---|---|---|
| Bad | 0% | 5.4% / 5.4% | 5.4% / 5.4% | 5.4% / 5.4% | 5.4% / 5.4% | 5.4% / 5.4% | 5.4% / 5.4% |
| Mid | 4% | 6.0% / 6.6% | **6.6% / 8.0%** | 8.1% / 9.7% | 7.4% / 9.7% | **9.8% / 11.8%** | 8.2% / 11.8% |
| Good | 7% | 6.4% / 7.6% | 7.7% / 10.6% | 10.9% / 14.9% | 9.4% / 14.9% | 15.2% / 20.9% | 11.5% / 20.9% |
| Mechanical 9.9% (FS, replaced) | 9.9% | 6.9% / 8.7% | 9.0% / 13.9% | 14.5% / 22.3% | 12.0% / 22.3% | 23.2% / 35.7% | 16.1% / 35.7% |

**Side by side — mid case of each (SAPPE close 2026-12-15; others close 2026-12-11 as in CN section 4; every row recomputed by CALC with the same function; year 10 and year 20 (A) reproduce CN exactly):**

| | Price | Base DPS FY2025 | Yield today | Mid growth (basis) | Year 10 | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---:|---:|---|---|---|---|---|---|
| **SAPPE** | 32.40 | 1.75 | 5.4% | 4% (this book) | 6.6% / 8.0% | 8.1% / 9.7% | 7.4% / 9.7% | 9.8% / 11.8% | 8.2% / 11.8% |
| PTTEP | 141.00 | 8.75 | 6.2% | 3% (book 2026-12-14) | 7.2% / 8.3% | 8.4% / 9.7% | 7.8% / 9.7% | 9.7% / 11.2% | 8.5% / 11.2% |
| KTC | 35.20 | 1.77 | 5.0% | 4% (book 2026-12-14) | 6.2% / 7.4% | 7.5% / 9.1% | 6.9% / 9.1% | 9.1% / 11.0% | 7.6% / 11.0% |
| AMATA (held) | 24.50 | 1.10 | 4.5% | 5% (deep dive) | 5.8% / 7.3% | 7.4% / 9.3% | 6.6% / 9.3% | 9.4% / 11.9% | 7.6% / 11.9% |
| BBL (held) | 179.00 | 10.00 | 5.6% | 2.5% (deep dive) | 6.3% / 7.2% | 7.2% / 8.1% | 6.8% / 8.1% | 8.1% / 9.2% | 7.2% / 9.2% |
| TCAP (held) | 76.75 | 3.50 | 4.6% | 4% (deep dive) | 5.6% / 6.8% | 6.8% / 8.2% | 6.2% / 8.2% | 8.3% / 10.0% | 6.9% / 10.0% |

Bad / good for SAPPE at year 10 / 15 (A) / 20 (A): bad 5.4 / 5.4 / 5.4% flat in every column · good 7.7 / 10.6 · 10.9 / 14.9 · 15.2 / 20.9%.

Reading (facts): on the same earnings-based footing SAPPE's mid row sits between PTTEP and KTC at year 10, and at or above PTTEP by year 20 — because its mid growth (4%) is higher than PTTEP's (3%) while its starting yield is lower. The table assumes a smooth dividend; SAPPE's last two years (+3%, −22%) were not smooth.

### 4.4 What the smooth line hides (stress, not a scenario)

| If the year looks like… | DPS | % of 32.40 | Basis |
|---|---:|---:|---|
| FY2025 repeated (export bust) | 1.75 | 5.4% | actual |
| `guess:` FY2026 EPS ≈2.3–2.5 at 70% payout | 1.6–1.75 | 4.9–5.4% | 9M EPS ≈1.88 (570.4 m / 302.8 m) + Q4 (Q4/2025 was 121 m); KI broker 767 m; the board decides ≈Feb 2027 |
| A 2016–2021-style flat run with payout back to 55% | 1.36–1.39 | 4.2–4.3% | EPS 2.47–2.53 × 55% — payout returned to 55–62% in 2023–24 when profit was high |
| FY2024 repeated (boom) | 2.25 | 6.9% | actual |

### 4.5 Numbers still unknown that would move the answer
- FY2026 full-year profit and DPS (results / board ≈Feb 2027) — first test of whether 2025 was the bottom
- Whether the 750 m machinery project is spent in 2027–29 and at what pace
- Mogu Mogu's own share of sales and any country above ~10% of sales
- Sugar-tax outcomes in the Philippines and Indonesia

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (all odds = `guess:`; "temporary" = dividend back within ≤5 years; "permanent" = X1)

| # | Cause | 10-yr odds | Damage to DPS | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | Export ordering swings again (importer over- / under-stocking, geopolitics in the Middle East / Europe) | guess: high, 70% | −20 to −30% in a year (as 2025) | temporary | OR25 §4 · DK |
| 2 | Margin squeeze: selling expenses rising faster than sales to defend the brand abroad (9M/2026 +29.6% vs sales +8.2%) | guess: 50% | flat EPS for years (bad case) | permanent if structural | MDQ3 |
| 3 | Baht strength (USD revenue, baht cost) | guess: 40% | 5–10% of profit per 2–3 baht move | temporary | DK Q4/2025 |
| 4 | Sugar taxes in export markets (Philippines bill, Indonesia H2 2027) forcing reformulation / price rises | guess: 40% | regional sales −10%+ | permanent step | TX `snippet` |
| 5 | Copycat juice-with-chunks products / fading brand appeal (fashion risk in a single product family = 71% of sales) | guess: 30% | slow decline | permanent | OR25 risk section; no named rival found |
| 6 | Capacity overhang: 2027 / 2028–29 projects add 45–55% capacity at 53% utilisation → depreciation without volume | guess: 35% | 5–10% of profit | temporary to permanent | DK Q4/2025 |
| 7 | Family decides a lower payout (policy floor 40% of company-only profit) to fund expansion / acquisitions | guess: 20% | −20 to −40% | permanent while it lasts | OR25 §1.6 |
| 8 | Loss of one of the two large customers (≈24% of sales) | guess: 15% | −10 to −20% | permanent | FS25 |

Normal cycle vs wrong track: normal = DPS cut in a year when export sales fell ≥15% on stocking / geopolitics, domestic sales still growing, payout 60–80%, no debt → Niwes "temporary, do nothing" (H2) · wrong track = DPS down two years running with export flat or up (margin problem), or payout falling toward the 40% floor while profit holds, or export falling two years running across Asia → X1.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "2025 was a one-off importer destock; Mogu Mogu is a global brand in 100+ countries, so profit returns to the growth path" | 9M/2026 sales +8.2% but profit −12.9%, selling expenses +29.6% (MDQ3, 13 Nov 2026); trailing EPS 2.28 vs base 2.53; Europe still −2.6% in 9M/2026 (Q3FS); EPS was flat 2016–2021 before the boom (FS A5); the 2025 target was +5% and the year came in −22.5% (DK Q1/2025 vs OR25) | FY2026 normal EPS < 2.47 **and** FY2027 normal EPS below FY2026 (**T3**) · FY2026 DPS < 1.75 then FY2027 lower again (**T1**) |
| B2 | "The T4 cash drain was the one-time factory build; with capex done, free cash flow covers the dividend again" | Both projects (1,630 m + 750 m) still "under construction", dates moved to 2027 and 2028–29 (DK Q4/2025); assets under construction ≈1,128 m and commitments 258 m at end-2025 (FS25); cash + funds halved 2,532 → 1,218 m in two years (Y) | OCF − capex below dividends paid in FY2026 and FY2027 (**T4**) · cash + money-market funds below one year of dividends (≈530 m) (**T4**) |
| B3 | "Family owners with 68–75% and a 5-star CG score are aligned with minority holders and will keep paying out ~70%" | Payout went 82% (2021) → 55% (2024) when profit boomed (FS A12) — the board does not hold a fixed ratio; policy floor only 40% of company-only profit (OR25 §1.6); the factory land is leased from the major-shareholder group with an unused buy option (OR25); free float ≈25% | Payout on normal EPS below 55% in a year when normal EPS did not fall (**T3** — DPS falls for a policy reason) · any SEC case or a land purchase from the family not at independent appraisal (**T5**, governance) |
| B4 | "Juice drinks are an everyday, low-disruption product, so the category will not shrink" | One product group = 70.6% of sales (OR25); sugar taxes: Thailand in force since Apr 2025, Philippines proposal 6 → 20 PHP/litre (Philstar 17 Sep 2026), Indonesia H2 2027 (Jakarta Post 24 Oct 2026) — `snippet`; no independent market-size series found; two customers ≈24% of sales | Juice-drink group revenue down two years running (**T5**) · Asia region sales down two years running (**T5**) · a sugar tax enacted in the Philippines or Indonesia followed by a ≥10% fall in that region (**T5**) |

"Niwes holds it / a guru holds it": not claimed in our sources — nothing to test.

---

## 6. "Wrong-track" flags T1–T6 for an export beverage maker (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS down how many years | Full-year DPS vs prior year | board notice ≈Feb, XD Apr–May | FY2025 −22% (1 year) → ✅ not lit (FS) | FY2026 DPS < 1.75 | down 2 years running **and** export sales not down ≥15% in the same years | B1 |
| T2 yield on cost year 10 (mid case) | DPS FY2035 ÷ cost with the agreed mid growth | FS A4 after config entry | 2.590 ÷ 32.40 = 8.0% at 4% → ✅ (FS prints 13.8% at the mechanical 9.9%) | < 7% in the mid case (system line; target is a direction) | < 5% in the good case | B1 |
| C2 year-5 yield on today's price | DPS FY2030 ÷ 32.40, mid case | FS A4 | 6.6% → ✅ | < 5% in the mid case | < 5% in the good case | B1 |
| T3 why did the dividend fall | (a) normal EPS (section 2.3 method) (b) payout on normal EPS (c) export vs domestic sales | MD&A each quarter, OR §4 | FY2025 normal EPS 2.47 (−37%), payout 71%, export −31.5% · trailing EPS 2.28 | normal EPS down in a year when export sales rose | normal EPS below 2.47 two years running · payout < 55% with normal EPS flat | B1, B3 |
| T4 paid from real cash | dividends paid vs OCF − capex (full year) + cash & money-market funds | Y annual / quarterly cash flow | **⛔ lit: 2024 −0.16×, 2025 0.42×** · 9M/2026 1.20× · cash + funds 1,300 m | another full year < 1× | 2 more years < 1× with cash + funds < 530 m | B2 |
| T5 industry / brand / governance | juice-drink group revenue (OR §1.2.1) · Asia region sales (note on segments) · sugar-tax status (PH, ID) · related-party / SEC events | One Report, statements, news | juice group 70.6% (−30.5% in 2025) · Asia +17.5% 9M/2026 · PH bill pending, ID H2 2027 | juice group or Asia down a 2nd year | down 2 years + tax enacted · governance event | B3, B4 |
| T6 debt vs peers | total liabilities / equity (FS A6); any borrowing | Y balance sheet | 0.26, no borrowing → ✅ | any bank borrowing to pay dividends | liabilities / equity > 0.6 together with T4 | B2 |

Combination rule (niwes-principles section 4): T1 or T2 triggered **and** T3 / T4 / T5 pointing to permanent → open an "adjust portfolio" review · triggered but T3–T5 say temporary (stocking year) → hold ("do nothing" — H2) · no auto-sell · every belief has a flag and every flag a belief (B1 ← T1 T2 C2 T3 · B2 ← T4 T6 · B3 ← T3 T5 · B4 ← T5).

Next dates: FY2026 results + DPS (≈Feb 2027) · One Report 2026 (≈Mar–May 2027: brand / region tables, capex status) · Philippines sugar-tax bill · Indonesia tax start (H2 2027).

---

## 7. Is today's price cheap or expensive (for the cash-for-bargains pocket — not a quality judgement)

History = actual year-end closes, not dividend-adjusted (FS A10, Y — identical: yahoo Close = Adj Close shown for Dec 2026; year-end closes 2014–2025 printed by probe).

| Measure | Today 32.40 (close 2026-12-15) | Own history | Reading |
|---|---:|---|---|
| PE on FY2025 reported EPS 2.53 | 12.8 | year-end 2016–25: 23.4 · 20.5 · 11.7 · 15.0 · 15.4 · 19.5 · 20.9 · 24.8 · 16.7 · 12.2 (FS) | bottom of its range |
| PE on normal EPS 2.47 | 13.1 | — | P3 "PE < 10" (weak evidence) not met |
| PE on trailing EPS 2.28 | 14.2 | — | profit still falling |
| PBV | 2.24 (Q3/2026) · 2.31 (FY2025, FS) | 1.76–7.30 (2016–25, FS) | low end |
| Yield on FY2025 DPS | 5.4% | year-end 1.7–5.7% (2016–25) | 90th percentile → FS label "cheap vs itself" (our rule) |
| 3-year average yield | 6.4% | — | above Niwes' 5% average (C6) — includes the boom-year DPS 2.18 / 2.25 |
| 52-week close range | 29.00–38.00 → 36% | year-end 86.50 (2023) → 67.75 (2024) → 30.75 (2025) | −64% in two year-ends |

A 20–30% fall = 22.7–25.9 baht: yield 6.8–7.7% on the FY2025 dividend, PE ≈9–10 on normal EPS. The fact-sheet rule already labels today "cheap vs itself" — but that label compares with a period when the earnings base was rising; on PE it is cheap only against the boom years.

---

## 8. Weight — what a position would carry (not held; no weight proposed)

Per 100,000 baht bought at 32.40 (3,086 shares): FY2025 dividend 5,401 baht/yr.

| If SAPPE … | Effect per 100,000 baht | Happened before? |
|---|---|---|
| DPS −22% (as 2025) | 5,401 → 4,200/yr | yes — 2025 |
| DPS back to the FY2021 level 1.10 | 5,401 → 3,395/yr | the level of five years ago |
| price −64% over two year-ends (as 2023 → 2025: 86.50 → 30.75) | 100,000 → 35,500 | yes — 2024–25 |
| price −50% within a year (as 2018: 27.00 → 13.70) | 100,000 → 51,000 | yes — 2018 |

Cut years of the names side by side (≥10%): SAPPE 2025 (and −4% in 2018) · PTTEP 2009, 2014, 2015, 2020 · AMATA 2009, 2015, 2018, 2020 · banks 2020 (Bank of Thailand order) · KTC: none in 18 years (CN). The only overlap is AMATA in 2018 (SAPPE −4%). Niwes F1 (≥5 stocks, 5 industries) is not applied by Art; reported for weighing only.

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | Cash + short-term investments | Y balance sheet | A5 / A7 should print cash **plus** money-market funds ("Other Short Term Investments") — SAPPE keeps half its liquidity in funds | FS "cash covers 1.0 year of dividends" vs 2.45 years with funds |
| 2 | T4 cause | Y cash flow + board approvals | print capex vs its 5-year median beside T4, so a one-off build is visible without opening the One Report | T4 lit by a factory build reads like an operating cash problem |
| 3 | Payout widening share | A12 | print the log split of DPS growth into EPS and payout for each A3 window | 10-year DPS CAGR 15.3% looks like earnings growth; 35% of it is payout |
| 4 | Export / geography | statements segment note | optional manual_facts field `revenue_by_region` per year for exporters | region swings explain dividend swings better than totals |
| 5 | DCA horizon | `dca_yoc` | add year 20 and the keep-buying variant (owner plan 10–20 years) — same as PTTEP book item 8 | A4 DCA stops buying at year 10 |

---

## 10. Where the fact sheet / cache was wrong or has been replaced (no earlier SAPPE book exists)

| # | Fact sheet / cache of 2026-12-16 | This book | Type |
|---|---|---|---|
| 1 | A3 / A4: scenarios 9.7 / 9.9 / 10% (EPS 10 y 9.7% from a low 2015 base; 5 y 15.1% through the boom) | earnings-based **0 / 4 / 7%** (section 4.1) | method |
| 2 | A4 DCA year 10 mid 9.0 / 13.8%; T2 13.8%; C2 8.6% | 6.6 / 8.0%; T2 8.0%; C2 6.6% | follows from #1 |
| 3 | A5 tail "cash covers 1.0 year of the dividend if profit is zero" | 2.45 years counting money-market funds (1,300 m at Q3/2026) | definition |
| 4 | A7 dividends paid 2014–2021 = DPS × today's 308 m shares (estimate) | not re-checked year by year; listing year 2014 had fewer shares (225 m before IPO, F561) → 2014 estimate too high | estimate |
| 5 | A1 FY2014 0.3070 (yahoo) | company / PP 0.31 | rounding |
| 6 | A2 crisis rows 2008 / 2009 / 2011 "no data" | company listed June 2014 — no record exists, not a data gap | context |
| 7 | Candidates file round 2: SAPPE price 32.80 (close 2026-12-11) | 32.40 (close 2026-12-15) | date |
| 8 | No cache error found in EPS 2022–2025, revenue, net profit, liabilities | — | check passed |

---

## ค่าที่ต้องจดลง config

Head writes these into config.json (`normal_eps` and `holdings.growth_scenarios`); this job did not edit config.json. After entry run `fact_sheet.py SAPPE --refresh` so A3 / A4 / A12 pick them up. Normal EPS before 2022 is not entered: older years have no fair-value / FX split at hand and the reported EPS (FS A5) is used as is.

```json
{
  "normal_eps": {
    "SAPPE": {
      "2025": 2.47,
      "2024": 3.95,
      "2023": 3.41,
      "2022": 2.12,
      "_source": "research/sappe-deep-dive-2026-12-16.md section 2.3 — net profit to owners minus fair-value gain on current financial assets and net FX gain/loss (and the 2024 loss on disposal of Sappe Europe), after tax at the year's effective rate, divided by the shares implied by reported EPS: FY2025 776.2 - (8.5 + 14.0) x (1 - 16.9%) = 757.5 m / 306.8 m = 2.47 (One Report 2025 section 4 other-income table and MD&A) · FY2024 1,252.5 - (25.4 + 19.2 - 2.5) x 81.0% = 1,218.4 / 308.5 · FY2023 1,074.2 - (22.7 + 9.3) x 79.3% = 1,048.8 / 307.8 · FY2022 653.2 - (7.5 - 8.5) x 80.2% = 654.0 / 308.1. Cross-check yahoo normalized income 2025 756.7 m, 2024 1,216.3 m. FX effect inside cost of sales (198.9 m in 2025) is not removed",
      "_as_of": "2026-12-16"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "SAPPE": {
        "bad": 0.0,
        "mid": 0.04,
        "good": 0.07,
        "source": "research/sappe-deep-dive-2026-12-16.md section 4.1 — earnings-based from the FY2025 base (DPS 1.75, payout 69% of reported / 71% of normal EPS): EPS 2016-2025 7.1%/yr, revenue 2015-2025 7.6%/yr, EPS 2016-2021 -0.3%/yr (flat before the 2022-24 export boom), trailing-4-quarter EPS to Q3/2026 2.28 (-10% vs base). bad = the 2016-21 flat run repeats; mid = sales +6-8% at 2025 margins; good = the 2016-25 EPS record repeats. Payout widening (35% of 2015-25 DPS growth) excluded",
        "as_of": "2026-12-16"
      }
    }
  }
}
```

`special_dividends`: none — no source labels any payment as special. SAPPE is not held: `holdings.costs` has no entry and none is proposed.

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows (D3 and D18 answered as "not applicable" with the equivalent check done; D12 2008 = not listed)
- D1 normal EPS of FY2025 with what was removed and why: 2.47 vs reported 2.53 — fair-value gain 8.5 m and FX gain 14.0 m, after tax (section 2.3, D1)
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: 1.75 / 2.13 / 2.45 (FY2030) at 0 / 4 / 7%; five obstacles listed
- D15 ≥2 beliefs with sourced counter-evidence and a falsifier tied to a T flag: 4 beliefs in 5A
- Must-answer 1 (T4 why / temporary / capex plan): section 3A
- Must-answer 2 (export by country, brand concentration, FX): section 3C — country level and Mogu Mogu share "not found" with where we looked
- Must-answer 3 (growth since 2015, earnings or payout): section 2.2
- Must-answer 4 (family / management control, governance): section 3B
- DCA 10 / 15 / 20 years for bad / mid / good, next to PTTEP, KTC, AMATA, BBL, TCAP mid: section 4.3
- Config JSON block: above, parses as JSON (checked with `json.loads` after writing)
- Owner's 7–12% target: numbers reported only; no sentence concludes whether it is reached
- Files written: research/sappe-deep-dive-2026-12-16.md (this file) · data/manual_facts/SAPPE.json · closing-price date used: 2026-12-15 (32.40)
