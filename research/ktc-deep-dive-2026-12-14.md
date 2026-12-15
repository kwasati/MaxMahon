# KTC deep dive 2026-12-14 — "hold and keep buying this every month for 10–20 years: on the right track?"

- Written 2026-12-14 · job-03-dd-ktc (desk xd73) · refresh of `research/ktc-deep-dive-2026-10-28.md` (that book is left untouched) · **candidate, not held — no cost basis**; every yield-on-cost table uses the closing price of 2026-12-11.
- Template: `docs/deep-dive.md` · questions D1–D18 and flags T1–T6: `docs/niwes-principles.md` sections 4–5 · layout: `research/amata-deep-dive-2026-10-19.md` (layout only) plus section 0 asked for by the job.
- Starting data: fact sheet `C:\WORKSPACE\_desk\maxmahon\xd73\facts\KTC_2026-12-14.md` (FS), **close 35.20 on 2026-12-11**. Latest statements: Q3/2026 (reviewed MD&A). FY2026 is not a complete year → FY2025 (DPS 1.77) is the base everywhere.
- Owner context (F4 F7 F8): portfolio being reshaped to 4 dividend stocks + 5% cash (AMATA, BBL, TCAP + one new name), bought 1–2 times a month with uneven amounts, regardless of price, for 10–20 years. The 7–12% target is a direction: section 4 reports numbers, no verdict on reaching it. No buy / sell order (R6).
- "ours" = a number or threshold this project set, not Dr Niwes' words. `guess:` = a cause no command proved.

## Source codes (used throughout)

| code | source | data to | fetched |
|---|---|---|---|
| FS | fact sheet `_desk/maxmahon/xd73/facts/KTC_2026-12-14.md` (A1 DPS, A3 CAGR, A4 rule-based yield-on-cost, A5 EPS/ROE, A10 year-end PE/PBV/yield, A12 payout, flags) | FY2025 · close 35.20 (2026-12-11) | 2026-12-14 |
| Y | yfinance `KTC.BK` run today (`auto_adjust=False`): closes to 2026-12-11, month-ends, dividends, quarterly P&L 3Q25–3Q26 (net profit, pretax, tax, minority), quarterly balance sheet, shares 2,578,334,070, book value 17.883; peers AEONTS / KTB / KBANK / SCB at the 2026-12-11 close; AEONTS balance sheet 31 Aug 2026 | 3Q26 · 2026-12-11 | 2026-12-14 |
| M3QR | KTC MD&A Q3/2026 **reviewed** — ktc.co.th/upload/ir-financial-statement-mda/Q32026/04-MDA-TH-3Q26-Reviewed.pdf (15 pages, pypdf). Numbers identical to the unreviewed file of 20 Oct 2026 (`05-MDA-TH-3Q26-Unreviewed.pdf`, re-downloaded and number-diffed today); added: the 21 Oct 2026 KTAH share sale, the 5 Nov 2026 merger vote, 2027 targets, earnings call 17 Nov 2026 | 30 Sep 2026 (+ events to 5 Nov 2026) | 2026-12-14 |
| EC | KTC news "KTC Bets on Asset Quality to Drive Growth in 2027, Keeps NPL Below 2%", ktc.co.th/en/news/corporate/3q26-earnings-call, 17 Nov 2026 | 17 Nov 2026 | 2026-12-14 |
| NT | The Nation, nationthailand.com/business/banking-finance/40072557, 21 Oct 2026 — Q3/9M26 figures | Q3/26 | 2026-12-14 |
| KKPS | kaohooninternational.com/markets/592410, 9 Oct 2026 — Kiatnakin Phatra Securities pre-results note: Buy, TP 43.00, forecast NPL 1.83% / coverage 433% | 9 Oct 2026 | 2026-12-14 |
| BOT8 | Bank of Thailand keeps the card minimum payment at 8% to 31 Dec 2028: fintechnews.sg/142224 (24 Nov 2026) · pattayamail.com …-572979 (25 Nov 2026, credited NNT; governor's statement dated 23 Nov 2026) | 23 Nov 2026 | 2026-12-14 |
| FSP | fact sheets of the same day for AEONTS, AMATA, BBL, TCAP (`_desk/maxmahon/xd73/facts/*_2026-12-14.md`) — close and FY2025 DPS; scenarios = `config.json` `holdings.growth_scenarios` (as_of 2026-10-19) | 2026-12-11 | 2026-12-14 |
| OCT | `research/ktc-deep-dive-2026-10-28.md` and its own sources (M25 = MD&A FY2025; M2Q; F56 = Form 56-1 FY2016; PP = panphol; AB = ktc.co.th/en/about; AGM26; TRIS 26 Mar 2025; LHB 12 Jun 2025; NCB 21 Jul 2026; BOTQ 18 Aug 2026; MG12; IVX; HV). **Carried, not re-opened today** unless a row below says so — each use is marked "(OCT: code)" | as dated there | 2026-10-28 |

Not reachable / not found today: thestorythailand.com (403) · KTC statement on the FY2026 dividend or payout ratio (no hit for the word "dividend" in M3QR; EC and NT silent) · KTC guidance on the effect of the minimum-payment rule (M3QR, EC, NT, BOT8 silent) · price paid by KTAH for the WIN / KTB Leasing shares · any broker note dated after the Q3 results · household debt Q2–Q3/2026. The first web search of the round was typed in Thai and failed on a rate limit; all later searches were in English.

---

## 0. Keep or cut

**watch** — KTC is a candidate, not a holding, so there is nothing to keep or cut; the label is the status of the candidate file.

- F3 evidence (the only sell rule: DPS down 2 fiscal years in a row opens a review): **not tripped**. DPS FY2023 1.27 → FY2024 1.32 → FY2025 1.77, up 5 years in a row, 14 years paid without a gap (FS A1, flag T1 "not tripped"; Y dividend list agrees on every year 2021–2025).
- Why "watch" and not a cleaner label: the one test that decides what the base dividend is has not happened yet. FY2025's 1.77 came from payout 46% → 59%, and KTC pays once a year, so 2026 gave no interim evidence. The first data point is the FY2026 dividend (board about Feb 2027). Section "Must answer 1" gives the arithmetic.
- What changed since the October book, in one line each: (a) the 10% minimum payment is **not** coming on 1 Jan 2027 — deferred to after 31 Dec 2028 (BOT8); (b) Q3/9M figures are confirmed by the reviewed statements, unchanged; (c) part of 2026's profit growth is a lower tax rate, not business growth (9M pretax +10.0% vs net +14.3%); (d) KTC sold down KTB Leasing and WIN to a Krung Thai Bank subsidiary on 21 Oct 2026 — a third related-party deal; (e) 2027 guidance: loans +1–2%, NPL ≤ 2%.

---

## Must answer 1 — did the payout jump 46% → 59% hold in 2026, and is FY2026 DPS on track?

| item | number | source + date |
|---|---|---|
| Interim dividend paid in 2026 | **none** — the only 2026 payment is 1.77 (XD 10 Apr 2026) = the FY2025 final | Y dividend list (2026-12-14) · FS A1 |
| KTC habit | one payment per fiscal year, no interim, every year FY2012–FY2025 | FS A1 · Y · (OCT: PP) |
| Statement by the board on a payout ratio for FY2026 | **not found** — looked in M3QR (no occurrence of the word dividend), EC (17 Nov 2026), NT (21 Oct 2026) | 2026-12-14 |
| Announced policy | not less than 40% of net profit after tax and legal reserve (verbatim Thai text in `data/manual_facts/KTC.json` key `dividend_policy`) | (OCT: F56 section 7.4) |
| 9M26 profit to parent | 6,521 m = EPS 2.53 (+14.3% YoY) | M3QR · Y (2,171 + 2,225 + 2,125) · NT |
| Trailing 4 quarters (4Q25–3Q26) | 8,596 m = EPS 3.33 | Y quarterly (ours: sum) |
| FY2026 profit if Q4 lands between 2,075 m (Q4/25) and 2,125 m (Q3/26) — ours, run-rate, not guidance | 8,596–8,646 m = EPS 3.33–3.35 (+10.5% to +11.1% on 7,782 m) | Y · company target is only "> 7,782 m" (M3QR) |

So the answer to "did the jump hold": **cannot be observed yet** — no 2026 interim exists. What the EPS run-rate implies for the FY2026 dividend (arithmetic, ours):

| payout on EPS 3.33 | FY2026 DPS | vs FY2025 1.77 | yield at 35.20 |
|---|---:|---:|---:|
| 40% (policy floor) | 1.33 | −25% | 3.8% |
| 46% (FY2024 level) | 1.53 | −13% | 4.4% |
| **53.1%** (payout that just holds 1.77) | 1.77 | 0% | 5.0% |
| 55% (gives the mid-scenario year-1 figure) | 1.84 | +4% | 5.2% |
| 58.6% (FY2025 ratio repeated) | 1.95 | +10% | 5.6% |

Read: earnings are on track to cover 1.77 with room — the dividend holds at 1.77 with any payout from 53% up, so a small step back in the ratio would not show as a cut. A DPS below 1.77 next spring would mean the board went back under 53%, i.e. toward the 40–46% habit of FY2015–2024. Broker DPS forecasts for FY2026 seen in October (1.84–1.86, OCT: IVX 27 Mar 2026, HV 23 May 2026) assume 59%; no newer forecast was found. Open item: the 21 Oct 2026 loss of control of KTB Leasing and WIN lands in Q4 — any gain or loss on it is not disclosed in M3QR.

## Must answer 2 — BOT minimum payment 10% from 1 Jan 2027

| question | answer | source + date |
|---|---|---|
| Final rule | **The 10% step is deferred, not final.** The Bank of Thailand keeps the minimum monthly card repayment at **8% until 31 Dec 2028** (it was due to return to 10% after 31 Dec 2026). Stated by Governor Vitai Ratanakorn on 23 Nov 2026. Third deferral (end-2025 → end-2026 → end-2028). | BOT8: fintechnews.sg 24 Nov 2026 + pattayamail 25 Nov 2026 (two pages agree; date of the statement from the second only) |
| After 2028 | not stated — the BOT "will continue to monitor" before setting a long-term rate; 10% is not cancelled | BOT8 |
| BOT's reason | some borrowers have not regained their income; 8% preserves liquidity for about 2 million accounts | BOT8 |
| KTC guidance on the effect on loans / NPL / profit | **not found.** M3QR lists the lower minimum payment among the relief measures KTC follows and gives no number; EC (17 Nov 2026, six days before the decision) and NT do not mention it | M3QR · EC · NT, read 2026-12-14 |
| Closest KTC numbers | 2027 targets: net profit above 2026, card spending +8–10%, total loans +1–2%, personal loans +1–2%, NPL ≤ 2.0% | M3QR last page · EC 17 Nov 2026 |
| Our reading (ours) | the 2027 targets were written with the 10% step still on the calendar; the deferral removes the scheduled shrink of revolving balances for 2027–2028 and leaves it as an open item for 2029. `guess:` 8% vs 10% matters to KTC through interest-bearing balances; the size was never published | — |

Other rule changes in force (M3QR, NT 21 Oct 2026): cash-advance fee cut 3% → 2.5% from 1 Jul 2026 (one of 19 fee items in the BOT fee standard of Jun 2026 touches KTC) · Responsible Lending notice 3/2568 · SAM "debt clinic equivalent" programme from 1 Sep 2026 — KTC expects no material effect. Interest ceiling: 16% for cards (OCT: TRIS); no change found today.

## Must answer 3 — Q3/2026 and 9M/2026 vs the October book

The October book used the unreviewed MD&A of 20 Oct 2026. The reviewed MD&A (M3QR) carries the same figures — a number-by-number diff of the two PDFs today shows no changed value, only added paragraphs.

| measure | October book | today (M3QR, reviewed) | 2nd source | change |
|---|---:|---:|---|---|
| Q3 net profit to parent | 2,125 m (+8.9%) | 2,125 m (+8.9%) | Y 2,124.7 m · NT | none |
| 9M net profit to parent | 6,521 m (+14.3%) | 6,521 m (+14.3%) | Y sum 6,521.2 m · NT | none |
| Q3 / 9M pretax profit | 9M 8,176 m | Q3 2,661 m (+3.8%) · 9M 8,176 m (+10.0%) | Y 2,661.2 m | **new reading** — see below |
| Total revenue Q3 | 6,917 m | 6,917 m (+0.2%) | NT | none |
| ECL Q3 / 9M | 1,457 m (+0.9%) / 4,155 m (−8.9%) | same | NT (1.46 bn / 4.16 bn) | none |
| Bad-debt recoveries Q3 / 9M | 9M 2,815 m | 925 m (−8.8%) / 2,815 m (−6.3%) | — | Q3 split added |
| Receivables | 107,717 m (+0.8%) | same; cards 70,055 · personal loans 36,533 · lease 1,130 | NT | none |
| NPL group | 1.92% | 1.92% = 2,052 m (3Q25 1.85% = 1,960 m; 2Q26 1.86% = 1,993 m) | EC · NT | amount added |
| NPL cards / personal loans / lease | 1.21% / 2.65% / — | 1.21% (3Q25 1.15%) / 2.65% (3Q25 2.40%) / 22.02% (3Q25 19.57%) | NT | lease added |
| Coverage | 413.4% | 413.4% group (9M25 426.1%) · 438.8% company-only | EC | company-only added |
| Credit cost | 5.1% 9M (Q3 5.4%) | 5.1% 9M (9M25 5.7%) · Q3 5.4% | — | none |
| D/E | 1.32 | 1.32 (end-2025 1.51; covenant 10) | Y: liabilities 60,862 ÷ equity 45,990 = 1.32 | none |
| Cost of funds 9M | 2.62% | 2.62% (9M25 2.93%) | NT | none |
| NIM / ROE / ROA (9M, annualised) | 13.48% / 19.3% / 8.0% | same (9M25: 13.23% / 18.6% / 7.0%) | Y ROE 19.3% | none |
| Undrawn lines vs debt due in Q4/26 | 19,880 m vs 9,130 m | same | NT | none |
| Industry (BOT data 9 Oct 2026, first 8 months 2026) | not in the book | card receivables 479,142 m **+0.7%** (2025: 513,501 m, −1.9%) · cards +1.7% · card spending +3.1% · personal loans +1.9% · KTC shares 14.6% / 11.7% / 13.3% / 4.2% | NT (14.6%, 13.3%, 4.2%); EC says 14.5% at 30 Sep 2026 | new |

Two readings the October book did not have:

1. **Tax, not business, explains a third of the 2026 profit growth.** 9M pretax +10.0% but net +14.3%; Q3 pretax +3.8% but net +8.9%. Effective tax (Y quarterly tax ÷ pretax): Q3/25 25.4% · 9M25 24.7% (ours: FY2025 pretax 10,456 − group net 7,559 − Q4 tax 1,061, ÷ 9M25 pretax 7,434) · **Q4/25 35.1%** · 9M26 **20.1%** (1,642 ÷ 8,176), flat in each 2026 quarter. FY2024 was 20.3% (OCT: M25). `guess:` the 2025 excess is unrecognised tax benefit on KTB Leasing losses (minority share of loss was 113.6 m in Q4/25 alone, Y) — the audited notes were not opened.
2. **Growth is slowing inside 2026**: pretax +10.0% for 9M but +3.8% in Q3; Q3 ECL +0.9% and write-offs +14.5% (1,284 → 1,470 m) while recoveries fall 8.8%; the IT core system went live early in Q3 (M3QR) and cost-to-income is 35.3%.

## Must answer 4 — scenarios and DCA yield-on-cost next to AMATA, BBL, TCAP

Scenarios (section 4.1) are unchanged after re-checking: **bad 0% / mid 4% / good 6%** per year on FY2025 DPS 1.77. Full KTC tables are in section 4. Side by side, mid scenario, DCA rule of the fact sheet (equal money monthly for 10 years, then hold; `scripts/fact_sheet.py` `dca_yoc` imported and run today):

| stock | close 2026-12-11 | FY2025 DPS | yield today | mid growth | DCA year 10: price grows with DPS / price flat | year 15 | year 20 |
|---|---:|---:|---:|---:|---|---|---|
| **KTC** | 35.20 | 1.77 | 5.03% | 4.0% | 6.2% / 7.4% | 7.5% / 9.1% | 9.1% / 11.0% |
| AMATA | 24.50 | 1.10 | 4.49% | 5.0% | 5.8% / 7.3% | 7.4% / 9.3% | 9.4% / 11.9% |
| BBL | 179.00 | 10.00 | 5.59% | 2.5% | 6.3% / 7.2% | 7.2% / 8.1% | 8.1% / 9.2% |
| TCAP | 76.75 | 3.50 | 4.56% | 4.0% | 5.6% / 6.8% | 6.8% / 8.2% | 8.3% / 10.0% |

Source: closes and DPS = FSP (2026-12-14); mid rates for AMATA / BBL / TCAP = `config.json` `holdings.growth_scenarios` as of 2026-10-19 — jobs 04–06 of this desk are re-doing those three books today, so their mid rates may move. These are facts of arithmetic; no conclusion on the 7–12% direction.

---

## 1. One-page answer

**Answer (facts first; the decision stays with Art and the head — R6).** KTC is a consumer lender (cards 65% of receivables, personal loans 34%) whose book is flat (107.7 bn, +0.8% YoY; 2027 target +1–2%) and whose profit is growing faster than the book: 9M26 +14.3%. That growth has three sources and none is revenue (+0.2% in Q3): lower credit losses (ECL −8.9%), cheaper funding (cost of funds 2.93% → 2.62%) and a lower tax rate (24.7% → 20.1%). All three have a floor. The balance sheet is the strong part (NPL 1.92%, coverage 413%, D/E 1.32, AA rating). The dividend of 1.77 (5.03% at 35.20) rests on a one-year payout jump (46% → 59%) that 2026 has not yet tested because KTC pays once a year. On the 2026 earnings run-rate the board can hold 1.77 with a 53% payout. The regulatory overhang the October book ranked first — 10% minimum payment on 1 Jan 2027 — has been pushed to after 2028.

1. **Yield today 5.03% (C1 passes by 0.03 point).** 1.77 ÷ 35.20 · 3-year average 4.1% (FS flag AVG_YIELD_3Y; 3-year window = ours) · payout 58.6% of normal EPS 3.02.
2. **Year-5 (FY2030) DPS on an earnings-based rate: 1.77 / 2.15 / 2.37** at bad 0% / mid 4% / good 6% → 5.0% / 6.1% / 6.7% of 35.20. Holds only if payout stays near 59%; at 40–46% on FY2025 EPS the base falls to 1.21–1.39 first.
3. **History**: 14 fiscal years paid in a row (FY2012–2025), flat once (FY2020), no cut; before that three unpaid years in 2008–2011 and a loss in 2011 (OCT: PP, MG12).
4. **Lender buffers**: allowance 8,481 m = 4.1× the NPL stock of 2,052 m; undrawn lines 19.9 bn vs 9.1 bn due in Q4/26; D/E 1.32 vs AEONTS 1.96 (Y, 31 Aug 2026).
5. **What does not hold up**: "profit grows 14%" (pretax +10%, Q3 pretax +3.8%) · "EPS compounds 14%/yr" (FS A3 10-year window, base 2015 = boom era; 2022→2025 is 3.2%) · "1.77 is a floor" (policy says ≥ 40%) · "cheap at the 90th percentile of its own yield" (the old yields belonged to a PE 14–28 growth stock).

**Confidence: high on reported facts** (profit, NPL, coverage, D/E, DPS and prices each agree across two sources fetched today) · **low-to-medium on growth** (scenarios are judgement) · **open**: FY2026 payout, cause of the 2025 tax rate, price and P&L effect of the KTAH deal.

**For Art and the head to decide (not decided here):**
- Scenario set for `holdings.growth_scenarios`: proposed bad 0 / mid 4 / good 6% (unchanged).
- Normal EPS FY2025: 3.02 as reported (proposed), or about 3.3 if the 2025 tax rate is accepted as abnormal (section 2.3).
- Whether a payout-driven dividend counts as the base for C2 / T2, or whether the bad case should be read on the 40% floor (1.21).
- D17: a fourth finance name next to BBL and TCAP.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year — sources compared

| FY | FS A1 (today) | Y pay date (today) | October book (PP + AGM news) | agree |
|---|---:|---|---|---|
| 2020 | 0.88 | 0.88 (2021-04-19) | 0.88 | yes — flat year |
| 2021 | 1.00 | 1.00 (2022-04-18) | 1.00 | yes |
| 2022 | 1.15 | 1.15 (2023-04-18) | 1.15 | yes |
| 2023 | 1.27 | 1.27 (2024-04-17) | 1.27 | yes |
| 2024 | 1.32 | 1.32 (2025-04-17) | 1.32 | yes |
| 2025 | 1.77 | 1.77 (2026-04-10) | 1.77 · total 4,563,651,304 baht | yes |
| 2026 (open) | — | no payment after 2026-04-10 | — | not a full year |

FY2012–2019 (0.04 → 0.88) and the unpaid years FY2008, FY2009, FY2011: three-source table in the October book section 2.1 (FS today prints the same values for 2012–2019; PP not re-opened). FS A1 rows 2002–2007 and the FS A2 "cuts 2005–2007" remain unverified (yahoo pay-year tagging) and are not used. One payment a year, no special dividend.

### 2.2 Lender table (replaces "cash" and "debt" for a consumer lender — D4 D10 D11) · group figures

| period | net profit to parent (m) | receivables (m) | ECL (m) | credit cost | NPL | cards / PL / lease NPL | coverage | allowance (m) | D/E | cost of funds | NIM | ROE | source |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| 2023 | 7,295 | — | — | 5.2% | 2.19% | — | 400.3% | 9,763 | 2.15 | 2.64% | 13.22% | 21.8% | M3QR charts · (OCT: M25) |
| 2024 | 7,437 | 111,162 | 6,762 | 6.1% | 1.95% | 1.25% / 2.46% / — | 369.3% | 7,966 | 1.78 | 2.79% | 12.87% | 19.7% | M3QR charts · (OCT: M25) |
| 2025 | 7,782 | 111,585 | 5,906 | 5.3% | 1.79% | 1.09% / 2.55% / 17.86% | 425.0% | 8,424 | 1.51 | 2.84% | 13.07% | 18.5% | M3QR charts · (OCT: M25) |
| 9M25 | 5,705 (ours: 6,521 ÷ 1.143) | — | 4,561 (ours: 4,155 ÷ 0.911) | 5.7% | 1.85% | 1.15% / 2.40% / 19.57% | 426.1% | — | — | 2.93% | 13.23% | 18.6% | M3QR |
| **9M26** | **6,521 (+14.3%)** · Q3 2,125 | 107,717 (+0.8%) | 4,155 (−8.9%) | 5.1% (Q3 5.4%) | **1.92%** | 1.21% / 2.65% / 22.02% | **413.4%** | 8,481 | **1.32** | 2.62% | 13.48% | 19.3% | M3QR · Y · NT |

Read: credit cost of 5–6% of receivables a year is the normal cost of this book, not a one-off (D1). In 2026 the NPL ratio is drifting up in both main products while coverage is drawn down from 426% to 413%; that is the opposite direction from the profit line. From Q4/26 the lease book (1,130 m, NPL 22%) leaves the consolidated figures (section 3 D7): without it the group NPL at 30 Sep 2026 would be about 1.69% (ours: (2,052 − 249) ÷ (107,717 − 1,130)) — a mechanical drop to remember when the FY2026 number comes out.

### 2.3 EPS and normal EPS (D1)

Net profit to parent ÷ 2,578.334 m shares (Y; 10:1 split on 2018-07-13).

| FY | net profit (m) | EPS | DPS | payout | note |
|---|---:|---:|---:|---:|---|
| 2018 | 5,140 | 1.99 | 0.82 | 41% | FS A5 |
| 2019 | 5,524 | 2.14 | 0.88 | 41% | FS A5 |
| 2020 | 5,333 | 2.07 | 0.88 | 43% | COVID + ceiling cut 18% → 16% |
| 2021 | 5,879 | 2.28 | 1.00 | 44% | |
| 2022 | 7,079 | 2.75 | 1.15 | 42% | |
| 2023 | 7,295 | 2.83 | 1.27 | 45% | |
| 2024 | 7,437 | 2.88 | 1.32 | 46% | tax 20.3% |
| 2025 | 7,782 | **3.02** | 1.77 | **58.6%** | tax 27.7%; FS A5 still prints profit 7,668 (cache cell wrong, EPS right) |
| TTM to 3Q26 | 8,596 | 3.33 | — | — | Y, four quarters; tax 20.1% in 2026 |

EPS CAGR, base year stated (GM-1): 2015→2025 14.1% (= FS A3 10-year 14.2%; base = start of the 2013–2018 boom, rejected) · 2018→2025 6.1% · 2019→2025 5.9% (pre-COVID base) · 2020→2025 7.9% (= FS A3 5-year 7.7%; COVID base, rejected) · **2022→2025 3.2%**. DPS CAGR 2020→2025 15.0% is payout expansion, not growth (FS A3, A12).

**Normal EPS FY2025 = 3.02 — reported, nothing removed.** Checked and kept: ECL 5,906 m (normal cost of the book) · bad-debt recoveries 4,038 m (recurring; 2,815 m in 9M26) · KTB Leasing losses (real; about 0.2 per share by the gap between company-only and group profit, OCT: M25) · no asset sale, revaluation or equity gain in FY2025. **Not adjusted but now better evidenced**: the FY2025 tax rate of 27.7% was 2025-specific — 9M25 24.7%, Q4/25 35.1%, then 20.1% in every quarter of 2026 (Y). At a 20.1% rate FY2025 EPS would be about 3.3 (ours: 10,456 × 0.799 + 223 minority loss, ÷ 2,578.3) and the FY2025 payout about 54%. The cause is unproven (`guess:` lease-subsidiary losses without tax relief), so 3.02 goes to config and the 3.3 figure is a decision item. FY2024 normal EPS = 2.88 (reported).

### 2.4 Peers at the 2026-12-11 close (Y; PE and PBV = close ÷ trailing EPS / book value from yfinance)

| | KTC | AEONTS | KTB (parent) | KBANK | SCB |
|---|---:|---:|---:|---:|---:|
| close | 35.20 | 89.50 | 42.60 | 248.00 | 153.50 |
| PE trailing | 10.6 | 7.5 | 12.4 | 11.5 | 12.3 |
| PBV | 1.97 | 0.79 | 1.30 | 1.00 | 1.07 |
| yield on last full-year DPS | 5.0% | 6.1% (5.50, FSP) | 5.0% (2.12) | 4.8% (12.00) | 7.3% (11.28) |
| ROE (Y) | 19.3% | 10.3% | 10.8% | 8.5% | 8.7% |
| D/E (liabilities ÷ equity) | 1.32 (30 Sep 2026) | 1.96 (31 Aug 2026) | bank | bank | bank |
| market cap (m) | 90,757 | 21,928 | 595,380 | 587,593 | 516,851 |

KTC's premium is ROE, not yield. AEONTS profit fell 3,815 → 2,860 m from FY2023 to FY2025 while its dividend stayed 5.50 (FSP A5, A1).

### 2.5 Crisis years (carried from the October book, section 2.5 — OCT: PP, MG12, TRIS)

| crisis | DPS before → during | paid | back to prior level | cause |
|---|---|---|---|---|
| 2008–2011 | 0.12 (FY2007) → none FY2008, FY2009 → 0.045 FY2010 → none FY2011 → 0.04 FY2012 → 0.20 FY2013 | 3 of 4 years unpaid | 6 years | 2011 loss of 1,621 m (system cache only), Q4/2011 bad-debt charge 2,288 m, provisioning overhaul |
| 2020 COVID | 0.88 → 0.88 → 1.00 | yes, flat | no cut | EPS −3.5%; BOT cut the card ceiling 18% → 16% and the minimum payment 10% → 5% |

FS A2 today shows 2008 / 2009 / 2011 as "no data": those are unpaid years, not missing data.

---

## 3. D1–D18 one by one

| # | answer | evidence (FS section / source + date) | confidence |
|---|---|---|---|
| D1 | **Yield 5.03% ≥ 5%** (1.77 ÷ 35.20, close 2026-12-11); 3-year average 4.1%. Paid from normal profit: yes — **normal EPS FY2025 = 3.02, nothing removed**; ECL and recoveries are recurring, no one-off gain; the high 2025 tax rate (27.7% vs 20.1% in 2026) would raise normal EPS to about 3.3, not lower it (section 2.3). Payout 58.6%, no LOSS flag. The dividend rose 34% on EPS +4.6% — a payout shift, not repeatable. | FS A10, A5, A12, flags · Y quarterly tax (2026-12-14) · section 2.3 | high (facts) / medium (tax cause) |
| D2 | **Year-5 (FY2030) DPS 1.77 / 2.15 / 2.37 at bad 0% / mid 4% / good 6%** → 5.0% / 6.1% / 6.7% of 35.20. Rates are EPS-based (section 4.1). Support: 9M26 pretax +10%; card spending +4.7% vs industry +3.0–3.1% (EC, M3QR); cost of funds 2.62%; coverage 413%; 10% minimum payment deferred to after 2028 (BOT8). Obstacles: book +0.8%, target only +1–2% for 2027 (M3QR); Q3 pretax growth down to +3.8%; NPL rising in cards and personal loans; the tax and funding-cost tailwinds are one-time; 16% ceiling with a 2020 precedent of a cut; 10% step still pending for 2029. All three scenarios assume payout stays near 59%; on the 40% floor year-5 DPS is 1.21 / 1.47 / 1.62 → 3.4% / 4.2% / 4.6%. FS flag C2 not tripped (rule-based mid 8.9%). | FS A3, A4 · M3QR · EC 17 Nov 2026 · BOT8 · section 4 | medium |
| D3 | Not applicable as the C3 exception (yield ≥ 5%). For the record: DPS up 5 years in a row, but FY2025's +34% is payout-driven (A12) and does not count; EPS 2022→2025 +3.2% a year. | FS A1, A12 | high |
| D4 | **Can 1.77 hold if business falls?** On EPS 3.02 profit can fall 41.4% before payout reaches 100% (FS A5, ours); on the 2026 run-rate of 3.33 the fall can be 47%. But the policy floor is 40%, so the board can cut well before that (1.21 on FY2025 EPS). Worst year: 2011 loss, no dividend; 2020: EPS −3.5%, dividend flat. Buffers: allowance 8,481 m = 4.1× NPL 2,052 m; D/E 1.32 vs covenant 10; undrawn lines 19,880 m vs 9,130 m due in Q4/26. Stress (ours): +1 point of credit cost ≈ 1.1 bn pretax ≈ 11% of FY2025 EPS. Whether the BOT's 2020 dividend order to banks covered KTC: not found (OCT). | FS A2, A5, A12 · M3QR · `data/manual_facts/KTC.json` · section 2.5 | high |
| D5 | Revenue up 13 of 15 years, 4 in a row to FY2025 (stumble 2021, COVID and ceiling cut — temporary) · EPS up 5 years (stumble 2020) · DPS up 5 years (flat 2020). 2026 so far: revenue +0.2% in Q3, receivables +0.8%, profit +14.3% from cost lines and tax. | FS A5, A1 · M3QR | high |
| D6 | Registered 1996, listed 28 Oct 2002 (OCT: F56, AB; in `manual_facts`) — 30 years old, 24 listed · 14 fiscal years paid in a row · market cap 90,757 m at the 2026-12-11 close (≥ 5 bn, ours) · TRIS AA (KKPS 9 Oct 2026). | FS A1 · Y · `manual_facts` | high |
| D7 | **Policy**: not less than 40% of net profit after tax and legal reserve, AGM resolution of 25 Mar 2003 (verbatim in `manual_facts` `dividend_policy`; OCT: F56 7.4). **Paid**: 40–46% FY2012–2024, 58.6% FY2025 (FS A12; the 2014 cell of 11% is a cache error). No statement on FY2026. **Control**: Krung Thai Bank 49.29% (OCT: AB). **Deals with the parent group**: (1) 2021 — bought 75.05% of KTB Leasing from KTB; lending stopped Aug 2023, lease NPL now 22% (M3QR; purchase detail OCT, from a search summary). (2) 25 Aug 2026 — bought collection partner WIN Performance. (3) **21 Oct 2026 — sold 5 m WIN shares and 25.05 m KTB Leasing shares to Krungthai Allianz Holding (KTAH), a KTB subsidiary; each side now holds 50%, both companies become associates of KTC; on 5 Nov 2026 their shareholders approved a merger** (M3QR, EC). Price and gain or loss: not found. Reading (person's call): generous in cash for one year, but group structure decisions run through the parent; three related-party deals in five years. Enforcement search on KTC / KTB / third holder: nothing found in October, not repeated today. | M3QR · EC · FS A12 · `manual_facts` | medium |
| D8 | **a. Industry declining?** It shrank in 2025 and is flat-to-up in 2026: system card receivables 513,501 m at end-2025 (−1.9%), first 8 months 2026 479,142 m (+0.7% YoY); cards +1.7%; card spending +3.1%; personal loans 871,351 m (+1.9%) — BOT data of 9 Oct 2026 in M3QR. KTC's own book +0.8%. Macro in the same MD&A: BOT GDP forecast 2.4% (2026) and 2.1% (2027); households cautious. Household debt and credit-bureau figures: only the October readings (NCB May 2026: NPL 9.75% of tracked debt, pre-NPL 4.3% rising) — not refreshed. **b. What disrupts it**: BOT pricing rules — ceiling 16% since 2020 (happened), minimum payment 8% with the 10% step deferred a third time (pending, BOT8), cash-advance fee cut 3% → 2.5% from 1 Jul 2026 (happened, M3QR) · debt-relief programmes that move card debt into low-rate term loans (happening; KTC says not material) · virtual banks and BNPL (early; OCT) · a further ceiling cut (not announced). | M3QR · BOT8 · NT · (OCT: NCB, TRIS) | medium |
| D9 | **Not number one.** KTC holds 14.6% of system card receivables, 13.3% of spending, 11.7% of cards, 4.2% of personal loans (first 8 months 2026, M3QR; EC gives 14.5% at 30 Sep 2026). Ranking from LH Bank research of 12 Jun 2025: KBANK 20.6%, Krungsri group 19.8%, KTC 16.3%, CardX 14.7% (OCT: LHB; metric not named). Edge on the numbers we have: card NPL 1.21%, coverage 413%, AA funding, ROE 19%. Loses on scale and on deposit funding. | M3QR · EC · (OCT: LHB) | medium |
| D10 | Lender substitute for cash: coverage 413.4% (company-only 438.8%), allowance 8,481 m, D/E 1.32, borrowings 53,133 m (Y total debt 53,133 m), cost of funds 2.62%, undrawn lines 19,880 m vs 9,130 m due, equity 46.0 bn (Y, 30 Sep 2026). The FY2025 dividend (4.56 bn) was about 10% of equity. Ample. | M3QR · Y · NT | high |
| D11 | D/E 1.32, down every year from 2.30 (2021) — the book is flat and profit is retained. Peer: AEONTS 1.96 at 31 Aug 2026 (Y: liabilities 56,659 m ÷ equity 28,938 m). KTC is lower. FS prints no A6 for the bank profile. | M3QR · Y | high |
| D12 | Section 2.5: 2008–2011 three unpaid years and a loss, 6 years to recover; 2020 flat, no cut. | section 2.5 (OCT) · FS A2 | medium (2011 loss amount cache-only) |
| D13 | No hidden asset: receivables and cash are nearly all of the balance sheet. After 21 Oct 2026 KTC holds 50% of the merged WIN / KTB Leasing as an associate — small and loss-making on the lease side, not a hidden value. Excess allowance over NPL ≈ 6.4 bn is a buffer, not an asset for sale. Market pays 1.97× book for a 19% ROE. | Y · M3QR | medium |
| D14 | FS label "cheap vs itself": yield 5.0% at the 90th percentile of its own 10 year-end yields (1.5–6.7%) — but 2016–2022 were growth-stock years (PE 14–29), so the label measures a de-rating. PE 11.7 on FY2025 EPS, 10.6 on trailing EPS — not below 10 (P3 line, weak evidence). PBV 1.97. 52 weeks to 2026-12-11: closes 24.80 (13 Jan 2026) – 40.50 (20 Jul 2026) → 13% below the high, 42% above the low. Broker targets seen: 43.00 (KKPS, 9 Oct 2026, Buy); October's range 31–40. "Another 20–30% down" (ours): 28.2 / 24.6 → 6.3% / 7.2% on 1.77. Whether the price is "appropriate" is a person's call; the owner buys regardless of price (F4). | FS A10 · Y · KKPS | high |
| D15 | Belief table in section 5A (5 beliefs, each with sourced counter-evidence and a falsifier tied to a T flag). | section 5A | — |
| D16 | Flag table in section 6; every flag names its belief, every belief has a flag. | section 6 | — |
| D17 | Art's call. Facts: the plan is AMATA + BBL + TCAP + one new name. KTC would make finance 3 of 4 names, all under BOT household-credit policy (BBL as a bank, TCAP through ttb, KTC directly). In 2020 the same shock hit them differently: banks were ordered to limit dividends, KTC held flat. Side-by-side numbers: "Must answer 4". | `roadmap/agreed-portfolio-framework.md` F7 F8 · section 8 | — |
| D18 | n/a — AMATA only. | — | — |

---

## 4. Dividend vs cost — facts only (7–12% is a direction; no verdict)

Computed today with the fact sheet's own functions (`dca_yoc`, same rule as FS A4). Base DPS FY2025 = 1.77 · price 35.20 (close 2026-12-11) · no holding cost.

### 4.1 Three earnings-based scenarios (ours — not Niwes' words, not a forecast)

| scenario | growth / yr | why | what must be true |
|---|---:|---|---|
| bad | 0.0% | book +0.8%, 2027 target +1–2%; Q3 pretax growth already down to +3.8%; the 2026 gains (ECL −8.9%, funding cost, tax 24.7% → 20.1%) are one-time steps; NPL drifting up; a ceiling cut or the 10% step in 2029 would offset later growth | DPS held at 1.77. **Below bad** (section 4.4): payout back to 40–46% |
| mid | 4.0% | EPS CAGR 2022→2025 3.2% (base 2022 = normal year, ROE 24%); 9M26 pretax +10%; loans +1–2% plus spending +5–10% and operating leverage; company targets profit growth in 2027 (M3QR) | payout near 59%; credit cost 5–5.5%; no ceiling cut |
| good | 6.0% | EPS CAGR 2018→2025 6.1% and 2019→2025 5.9% (through COVID and the 2020 ceiling cut); self-funded capacity ROE 19% × (1 − 0.59) ≈ 7.8% | book growth returns to 4–5%; NPL ≤ 2%; minimum payment stays 8% |

Rejected bases: 10-year 14.1% (base 2015, boom era) · 5-year 7.7–7.9% (base 2020, COVID) · FS rule-based 7.7 / 8.9 / 10.0% (built from those two windows). Note for year 1: FY2026 EPS is running about +10–11% (ours), above every scenario — a one-year step from tax and cost lines, which is why it is not used as a rate.

### 4.2 Lump at today's price and at three lower levels (levels = ours, same as the October ladder)

| scenario | year | DPS | @35.20 | @29.50 | @27.00 | @24.50 |
|---|---:|---:|---:|---:|---:|---:|
| bad 0% | 5 / 10 / 15 / 20 | 1.770 | 5.0% | 6.0% | 6.6% | 7.2% |
| mid 4% | 5 | 2.153 | 6.1% | 7.3% | 8.0% | 8.8% |
| mid 4% | 10 | 2.620 | 7.4% | 8.9% | 9.7% | 10.7% |
| mid 4% | 15 | 3.188 | 9.1% | 10.8% | 11.8% | 13.0% |
| mid 4% | 20 | 3.878 | 11.0% | 13.1% | 14.4% | 15.8% |
| good 6% | 5 | 2.369 | 6.7% | 8.0% | 8.8% | 9.7% |
| good 6% | 10 | 3.170 | 9.0% | 10.7% | 11.7% | 12.9% |
| good 6% | 15 | 4.242 | 12.1% | 14.4% | 15.7% | 17.3% |
| good 6% | 20 | 5.677 | 16.1% | 19.2% | 21.0% | 23.2% |

Growth needed from 1.77 at cost 35.20 (FS A4 and ours for year 20): 7% of cost in year 5 = 6.8%/yr · year 10 = 3.4% · year 15 = 2.2% · year 20 = 1.7% — 12% of cost in year 10 = 9.1%/yr · year 15 = 6.0% · year 20 = 4.4%.

### 4.3 DCA — equal money every month for 10 years, then hold · dividend of year N ÷ all money put in

| scenario | growth | year 5: grows / flat | **year 10**: grows / flat | **year 15**: grows / flat | **year 20**: grows / flat | average buy yield needed for 7% / 12% in year 10 |
|---|---:|---|---|---|---|---|
| bad | 0.0% | 5.0% / 5.0% | 5.0% / 5.0% | 5.0% / 5.0% | 5.0% / 5.0% | 7.00% / 12.00% |
| mid | 4.0% | 5.6% / 6.1% | 6.2% / 7.4% | 7.5% / 9.1% | 9.1% / 11.0% | 4.73% / 8.11% |
| good | 6.0% | 5.9% / 6.7% | 6.8% / 9.0% | 9.2% / 12.1% | 12.3% / 16.1% | 3.91% / 6.70% |

"grows" = purchase price rises with the dividend (yield at purchase stays 5.03%); "flat" = every purchase at 35.20. The owner buys uneven amounts 1–2 times a month; the table assumes equal monthly amounts, so real results sit between the two columns depending on prices paid. Next to AMATA, BBL, TCAP: "Must answer 4".

### 4.4 The case below "bad" — payout goes back to the FY2015–2024 range (ours; not a config scenario)

| payout | on FY2025 EPS 3.02 | on run-rate EPS 3.33 | year 10 at mid 4% (from the 3.02 column) |
|---|---:|---:|---:|
| 40% (policy floor) | 1.21 (3.4%) | 1.33 (3.8%) | 1.79 (5.1%) |
| 45% | 1.36 (3.9%) | 1.50 (4.3%) | 2.01 (5.7%) |
| 46% | 1.39 (3.9%) | 1.53 (4.4%) | 2.06 (5.8%) |

One board decision moves the year-10 figure by more than the gap between bad and mid.

### 4.5 Numbers still unknown that would move the answer
- FY2026 dividend and the payout ratio behind it (board about Feb 2027; results about the third week of Jan 2027).
- Cause of the 2025 tax rate (audited notes not opened).
- Gain or loss and ongoing equity-method result of the 50% WIN / KTB Leasing associate from Q4/26.
- Any KTC number for what the 10% minimum payment would cost.

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (odds = ours, `guess:`)

| # | cause | chance over 10 y | damage to DPS | temporary / permanent | evidence |
|---|---|---|---|---|---|
| 1 | Board returns payout toward 40–46% | medium — ten years of habit vs one year at 59%, no stated change | −13% to −32% in a year (section 4.4); masked in FY2026 by higher EPS (53% holds 1.77) | policy, reversible | FS A12 · `manual_facts` |
| 2 | Credit cycle: NPL above 2.5%, credit cost back to 6–7% | medium-high — NPL up YoY in cards (1.15 → 1.21%) and personal loans (2.40 → 2.65%), Q3 write-offs +14.5% | −10% to −20% EPS for 1–2 years; coverage absorbs first | temporary | M3QR |
| 3 | Industry stays flat for years | high — 2025 −1.9%, 8M26 +0.7%, KTC targets +1–2% | EPS flat → the bad scenario | structural, slow | M3QR |
| 4 | BOT pricing: 10% minimum payment (now 2029 at the earliest) or a ceiling cut below 16% | lower for 2027–2028 than in October (BOT8); medium over 10 years | −5% to −10% EPS per step (ours; size never published) | permanent while the rule stands | BOT8 · (OCT: TRIS) |
| 5 | One-time tailwinds end: tax back above 20%, funding cost stops falling | medium | growth drops to the book-growth rate | — | Y · M3QR |
| 6 | More deals inside the Krung Thai group that do not favour minority holders | medium — three in five years | small each time; KTB Leasing cost about 0.2 per share a year | case by case | M3QR · EC |
| 7 | Funding shock | low — AA, 19.9 bn undrawn | +1 point on 53 bn ≈ −0.5 bn pretax ≈ −5% EPS | temporary | M3QR |
| 8 | A 2008–2011-type cleanup with skipped dividends | low — coverage 413% | −100% for 1–3 years | temporary but long | section 2.5 |

### 5A. D15 — what we want to believe, the strongest counter-evidence, what proves it wrong

| # | belief (1 sentence) | strongest counter-evidence + source + date | falsifier → flag (section 6) |
|---|---|---|---|
| B1 | "1.77 is the new floor — KTC has moved to a 59% payout for good." | Policy promises only ≥ 40% (`manual_facts`; OCT: F56); payout was 40–46% for FY2012–2024 (FS A12, 2026-12-14); no board statement in M3QR / EC / NT (read 2026-12-14); EPS +4.6% vs DPS +34% in FY2025 | T1: FY2026 DPS < 1.77 · T3-payout: DPS falls while EPS rises |
| B2 | "Profit is growing 14% — KTC is a growth lender again." | 9M26 pretax +10.0%, Q3 pretax +3.8%; the rest is tax rate 24.7% → 20.1% (M3QR + Y, 2026-12-14); revenue +0.2% in Q3; loans +0.8%, 2027 target +1–2% (M3QR, EC 17 Nov 2026); EPS 2022→2025 only 3.2% a year | T3-EPS: pretax profit growth below 2% for 2 fiscal years · T2: year-10 mid-case yield below 7% |
| B3 | "NPL under 2% and coverage 413% make the dividend crisis-proof." | Three unpaid years 2008–2011 (OCT: PP, MG12); NPL up YoY in both main products and coverage down 426% → 413% (M3QR); KKPS expected 1.83% and 433% on 9 Oct 2026 and the result was worse; from Q4/26 the ratio improves mechanically by about 0.2 point when the lease book leaves (ours) | T4-lender: coverage < 300% or allowance / NPL < 2.5× · T5: group NPL > 2.5% on a like-for-like basis, or credit cost > 7% |
| B4 | "The minimum-payment deferral means the regulatory risk is gone." | Deferred three times, never cancelled; the BOT will "monitor" and then set a long-term rate (BOT8, 24–25 Nov 2026); the ceiling was cut 18% → 16% in 2020 (OCT: TRIS); a fee cut took effect 1 Jul 2026 (M3QR) | T5: a ceiling cut, or a minimum-payment step costing more than 5% of card interest income in a year |
| B5 | "A 49% state-bank parent makes KTC safe for minority holders." | KTB Leasing bought from the parent in 2021, closed to new lending 2023, lease NPL 22%; on 21 Oct 2026 half of it and of WIN went to another KTB subsidiary at an undisclosed price (M3QR, EC) | T3-payout as in B1 · a new related-party deal (person check each quarter) |

---

## 6. "Wrong-track" flags T1–T6 for a consumer lender (thresholds = ours; Art decides)

| flag | measure | value today (source) | opens a review | points to "permanent" | watches |
|---|---|---|---|---|---|
| T1 | fiscal-year DPS below the prior year | FY2025 1.77, +34% — not tripped (FS) | down 2 fiscal years in a row (F3), or one year below 1.32 (the pre-jump level) | down 3 years, or a skipped year | B1, B5 |
| T2 | year-10 yield on 35.20, mid scenario | 7.4% lump / 6.2% DCA "grows" on mid 4% (FS rule-based mid 8.9% → 11.8%) | mid projection below 7% ⇔ latest DPS below 1.665 (2.464 ÷ 1.04^10) | — | B2 |
| T3 | why the dividend moved: EPS / payout / tax | EPS FY2025 3.02; TTM 3.33; payout 58.6%; tax 20.1% in 2026 | **T3-payout**: DPS down while EPS up · **T3-EPS**: pretax profit growth < 2% for 2 fiscal years | normal EPS down 3 years not caused by provisions | B1, B2, B5 |
| T4 (lender) | reserves and funding instead of cash flow | coverage 413.4%, allowance 4.1× NPL, D/E 1.32, undrawn 19,880 m vs 9,130 m due (M3QR) | coverage < 300%, or allowance / NPL < 2.5×, or D/E > 3.0, or undrawn lines below debt due in 12 months | coverage < 150% or a rights issue | B3 |
| T5 | industry and regulation | system card receivables +0.7% (8M26) after −1.9% (2025); minimum payment 8% to 31 Dec 2028; ceiling 16%; KTC NPL 1.92% | ceiling cut or minimum-payment step costing > 5% of card interest income · industry receivables down 3 years in a row · KTC NPL > 2.5% like-for-like or credit cost > 7% | industry down 5 years with KTC's share flat · ceiling ≤ 12% | B3, B4 |
| T6 (lender) | D/E and trend vs peer | KTC 1.32 (30 Sep 2026) vs AEONTS 1.96 (31 Aug 2026) (Y) | D/E rising 3 years and above AEONTS | D/E > 5 with coverage < 200% | B3 |

FS flags today: T1 not tripped · T2 not tripped (rule-based) · C2 not tripped · PAYOUT 59% · LOSS none in 10 years · T4 / T6 not computed for the bank profile (replaced above). Next data: FY2026 results about the third week of January 2027 · dividend board about February 2027 · BOT long-term minimum-payment rate before end-2028.

---

## 7. Is today's price cheap or expensive (facts for a buyer who buys regardless of price — not an order)

- Close 35.20 on 2026-12-11 (FS, Y). Month-end closes 2026 (Y, real): Jan 28.75 · Feb 33.25 · Mar 29.75 · Apr 29.25 · May 30.00 · Jun 33.25 · Jul 38.25 · Aug 37.25 · Sep 34.50 · Oct 34.75 · Nov 35.20. End-2025: 26.25.
- Own history (FS A10 year-end): PE 14–29 and yield 1.5–2.9% in 2016–2022; 2023 PE 15.3; 2024 17.4; 2025 8.7 (yield 6.7%); today 11.7 on FY2025 EPS. FS PBV rows 2016–2017 (0.36 / 0.41) are a cache artefact.
- Peers: section 2.4 — highest ROE and PBV, mid-pack PE and yield.

| level (ours) | price | yield on 1.77 | PE on 3.02 | PE on TTM 3.33 | PBV on 17.88 |
|---|---:|---:|---:|---:|---:|
| today | 35.20 | 5.0% | 11.7 | 10.6 | 1.97 |
| 1 | ≤ 29.50 | 6.0% | 9.8 | 8.8 | 1.65 |
| 2 | ≤ 27.00 | 6.6% | 8.9 | 8.1 | 1.51 |
| 3 | ≤ 24.50 | 7.2% | 8.1 | 7.3 | 1.37 |

Levels 1–3 are where the stock traded between Oct 2025 and May 2026 (month-ends 26.25–30.00; 52-week low close 24.80). They matter only to the 5% cash kept for bargains (F5 guards apply); monthly buying continues regardless (F4). If the FY2026 dividend differs from 1.77 the yield column moves with it.

## 8. Weight in the portfolio (facts only — no weight proposed)

- KTC is not in the plan and has no weight. For any weight W: a payout step back to 45% removes about W × 23% of the portfolio's dividend income if all four names yield about the same; a 2008–2011-type skip removes W × 100% for those years (arithmetic, ours).
- With KTC as the fourth name, three of four holdings are BOT-regulated lenders. Their dividend shocks have differed: 2020 hit bank dividends by order and KTC through pricing rules.
- Yield and DCA figures against the other three: "Must answer 4".

## 9. What the system should prepare next time (done by hand this round)

- Quarterly tax rate and pretax growth from yfinance — would have exposed the tax effect in October.
- A stored URL pattern for KTC MD&A: reviewed file = `04-MDA-TH-<q>Q<yy>-Reviewed.pdf`, unreviewed = `05-MDA-TH-<q>Q<yy>-Unreviewed.pdf` under `/upload/ir-financial-statement-mda/Q<q><yyyy>/`.
- FS A4 / DCA prints years 5–10–15; this job needed year 20 (computed with `dca_yoc`).
- Cache cells still wrong in FS: A5 2014 EPS 2.44 (should be 0.68) · A5 2025 net profit 7,668 (7,782) · A10 PBV 2016–2017 · A1 rows 2002–2007.
- Still manual: BOT rule announcements, peer D/E for T6, household-debt and credit-bureau series.

## 10. Where the 2026-10-28 book is wrong or has been replaced

| # | October book | now | type |
|---|---|---|---|
| 1 | "minimum payment scheduled 10% from 1 Jan 2027" (D2, D8, B4, risk #2, T5) | 8% kept to 31 Dec 2028; 10% deferred a third time (BOT8, 23–25 Nov 2026) | superseded |
| 2 | "profit growth comes from lower credit losses and cheaper funding" | also from the tax rate: pretax +10.0% vs net +14.3% for 9M; 24.7% → 20.1% (M3QR, Y) | incomplete |
| 3 | "27.7% tax rate unexplained; if a one-off, normal EPS ≈ 3.3" | 2026 runs at 20.1% in every quarter and Q4/25 alone was 35.1% — the 2025 rate was 2025-specific; cause still unproven | better evidenced |
| 4 | "industry card receivables −3.7% in 11M25" | full-year 2025 −1.9% (513,501 m); 8M26 +0.7% (BOT data 9 Oct 2026 in M3QR) | updated |
| 5 | WIN purchase "small and operational" | followed on 21 Oct 2026 by the sale of half of WIN and of KTB Leasing to KTAH and a merger vote on 5 Nov 2026; both leave consolidation | updated |
| 6 | T6 peer line "AEONTS not fetched" | AEONTS D/E 1.96 at 31 Aug 2026 vs KTC 1.32 | filled |
| 7 | prices: 35.00 (2026-10-27), market cap 90,242 m, 52-week high 40.50 / low 24.80 | 35.20 (2026-12-11), 90,757 m; same 52-week closing range | updated |
| 8 | year-5 yields 5.1% / 6.2% / 6.8% of 35.00 | 5.0% / 6.1% / 6.7% of 35.20; scenarios unchanged | updated |
| 9 | Q3/26 figures from the unreviewed MD&A | reviewed MD&A — every figure unchanged | confirmed |

---

## ค่าที่ต้องจดลง config

Not written to `config.json` by this job — the head writes it, then re-runs `fact_sheet.py KTC --refresh`.

```json
{
  "normal_eps": {
    "KTC": {
      "2025": 3.02,
      "2024": 2.88,
      "_source": "research/ktc-deep-dive-2026-12-14.md section 2.3 - FY2025: reported EPS 3.02 (net profit to parent 7,782 m / 2,578.334 m shares); nothing removed: ECL 5,906 m and bad-debt recoveries 4,038 m are recurring, KTB Leasing losses are real, no asset sale / revaluation / equity gain. Effective tax 27.7% in FY2025 vs 20.1% in each quarter of 2026 (yfinance quarterly, 2026-12-14): at 20.1% EPS would be about 3.3 - not applied, cause unproven. FY2024: reported EPS kept. Cache cell 2014 EPS 2.44 is wrong (0.68)",
      "_as_of": "2026-12-14"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "KTC": {
        "bad": 0.0,
        "mid": 0.04,
        "good": 0.06,
        "source": "research/ktc-deep-dive-2026-12-14.md section 4.1 - earnings-based on EPS = net profit / 2,578.334 m shares: 2022->2025 CAGR 3.2%, 2018->2025 6.1%, 2019->2025 5.9%; rejected bases: 2015 (boom era, 10-y 14.1%) and 2020 (COVID, 5-y 7.7%). bad = flat EPS (loans +0.8%, 2027 target +1-2%, Q3/26 pretax +3.8%, 2026 gains from ECL / funding cost / tax are one-time); mid = recent CAGR + 9M26 pretax +10% + company target of profit growth in 2027; good = post-2018 CAGR, within ROE 19% x (1-0.59). All assume payout stays near 59%; at 40-46% DPS falls to 1.21-1.39 first (section 4.4). BOT minimum payment stays 8% to 31 Dec 2028",
        "as_of": "2026-12-14"
      }
    }
  }
}
```

`special_dividends`: none for KTC — one regular payment per fiscal year.

---

## acceptance (checked line by line)

- D1–D18 each answered with an FS section or an external source + date → section 3.
- D1 gives normal EPS FY2025 = 3.02 with what was removed (nothing) and why, plus the tax-rate alternative → section 3 D1, section 2.3.
- D2 gives year-5 DPS 1.77 / 2.15 / 2.37 from earnings-based rates plus obstacles → section 3 D2, section 4.1.
- D15 has 5 beliefs, each with sourced counter-evidence and a falsifier tied to a T flag → section 5A; D16 mapping → section 6.
- Each "Must answer" item has its own heading with numbers + source + date, or the words "not found" and where it was looked for → "Must answer 1–4".
- DCA 10 / 15 / 20-year table, price grows / price flat, bad / mid / good → section 4.3; side by side with AMATA, BBL, TCAP → "Must answer 4".
- Config JSON block present and parsed as JSON after writing.
- Section 0 "Keep or cut" = watch, names the F3 evidence.
- Closing-price date used: 2026-12-11 (35.20).
- Open: FY2026 payout (no data exists yet) · KTC's own estimate of the minimum-payment effect (not found) · cause of the 2025 tax rate · terms of the KTAH deal · sources marked OCT were carried from the October book and not re-opened today.
