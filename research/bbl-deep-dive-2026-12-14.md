# BBL deep dive — "keep holding and buying this every month for 10 more years: are we on the right track?"

- Written 2026-12-14 · job job-05-dd-bbl (desk xd73) · holding, average cost 172.10 (`config.json` holdings.costs, costs_as_of 2026-12-14)
- Template: `docs/deep-dive.md` · questions D1–D18 and flags T1–T6: `docs/niwes-principles.md` sections 4–5 · 10-section layout of `research/amata-deep-dive-2026-10-19.md` (layout only)
- Starting point: `research/bbl-deep-dive-2026-10-19.md` (OLD). Every number below was re-fetched or re-computed on 2026-12-14; numbers that could not be re-opened are marked "carried, not re-verified".
- **Closing price used: 179.00 on 2026-12-11** (fact sheet + yfinance). Latest statements: Q3/2026 and 9M/2026, published 20 Oct 2026 (banks report in October, not mid-November).
- Owner's 7–12% target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, with no conclusion on whether the target is reached. No buy / sell order (R6).
- Context (job): portfolio is being reshaped to 4 dividend stocks + 5% cash (AMATA, BBL, TCAP + one new stock), bought 1–2 times every month in uneven amounts regardless of price, for 10–20 years (F4 F7 F8).

## 0. Keep or cut

**Verdict: KEEP** (same as 2026-10-28) — with one dated watch item: the FY2026 final dividend (board ~late Feb 2027).

1. **F3 evidence: the sell rule is not triggered.** F3 = "DPS down 2 years running → open a review". DPS has not fallen for even one fiscal year: FY2025 10.00 > FY2024 8.50 (FS A1), FY2026 interim 2.00 = same as FY2025 interim (Y XD 2026-09-09). FS flags T1 / T2 / C2 / PAYOUT / LOSS all not lit (FS, 2026-12-14).
2. **Q3/2026 was better than the October preview on everything except profit.** Profit 9,489 m (−31.2% YoY, flat QoQ); NIM 2.50% in Q3 (+10 bp QoQ), NPL ratio 3.2% (3.3% in June), coverage 322.1% (306.3%), CET1 17.1% (16.9%), credit cost 1.19% (PR3, KH, ISX — section "Must answer 1").
3. **A FY2026 cut, if it comes, is year 1 of T1 only, and its cause is mostly cyclical** (rate cuts + market gains falling back to normal). But holding 10.00 needs a payout of ~48% of FY2026 EPS ≈ 20.8 — above anything BBL has paid out of reported EPS in 16 years (25–42%, FS A12). This is a flat-dividend stock at 5.6% of today's price, not a grower.

---

## Source codes (used throughout)

| code | source | data to | fetched |
|---|---|---|---|
| FS | `C:/WORKSPACE/_desk/maxmahon/xd73/facts/BBL_2026-12-14.md` — fact sheet of 2026-12-14 (close 179.00 on 2026-12-11): A1 DPS 2004–2025, A2 cuts, A3 CAGR, A4 scenarios (config 0 / 2.5 / 4.5%), A5 EPS/ROE 2010–2025 (2025 shown = normal EPS 18.60 from config), A12 payout, A10 year-end PE/PBV/yield. Printed **without `--cost`** → cost-172.10 columns here were computed with the sheet's own functions (`fact_sheet.dca_yoc`, same formulas) in `C:/WORKSPACE/_desk/maxmahon/xd73/files/bbl/calc.py` | FY2025 · close 2026-12-11 | 2026-12-14 |
| Y | yfinance (`files/bbl/bbl_yf.py` → `bbl_yf_out.json`): closes to 2026-12-14, 1-year range 155.5–204.0, XD list 2018–2026, quarterly P&L 3Q25–3Q26, annual P&L 2022–2025 (incl. line "Gain On Sale Of Security"), balance sheet 30 Sep 2026, shares 1,908.84 m, book value/share 308.39, trailing EPS 19.77, next earnings 2027-01-19, Q4/26 EPS consensus 5.16 (5.00–5.33); peers KBANK SCB KTB TTB | 3Q26 · 2026-12-14 | 2026-12-14 |
| PR3 | BBL's own 9M/2026 press release, mirror thaipr.net/en/finance_en/3770511 (published 21 Oct 2026): 9M profit, NIM 2.47%, opex −4.6%, cost/income 48.2%, ECL −13.9%, loans, NPL 3.2%, coverage 322.1%, deposits, LDR, CAR/Tier1/CET1 | 30 Sep 2026 | 2026-12-14 |
| IQ3 | infoquest.co.th/2026/666934 (21 Oct 2026) — same release in Thai + exact profit figures (Q3 9,489.15 m vs 13,789.47 m; 9M 29,980.84 m vs 38,247.13 m), 9M25 NIM 2.81% | 30 Sep 2026 | 2026-12-14 |
| KH | kaohooninternational.com/markets/592969 — Q3/2026 detail: NII 29,041 m (−5.6%), NIM 2.50% vs 2.72%, non-interest income 11,634 m (−31.2%), investment gains 829 m (−77.9%), FVTPL gains 2,575 m (−52.9%), net fees 6,761 m (+3.2%), opex 20,518 m, cost/income 50.4%, ECL 8,008 m (−17.8%), NPL 102,850 m | 3Q26 | 2026-12-14 |
| TK3 | thansettakij.com/finance/671982 (10-bank 9M compile) + thansettakij 671898 (21 Oct 2026) · English copy nationthailand 40072601: BBL 9M NII 84,785 m, non-interest income 37,025 m, opex 58,717 m, ECL 25,444 m; KBANK 9M 40,635 m, NIM 2.89%, credit cost 1.60% | 9M26 | 2026-12-14 |
| BKB | bangkokbiznews.com/finance/1257360 (21 Oct 2026) — 10 banks: 9M profit 198,968 m (−3.60%), Q3 65,824 m (−9.70%); Q3 YoY by bank; KTB NPL 2.93%, coverage 205.3% | 3Q26 | 2026-12-14 |
| ISX | InnovestX results note, innovestx.co.th/cafeinvest/en/articles/bbl-earnings-20261021-en (20–21 Oct 2026): credit cost 1.19% (−7 bp QoQ, −27 bp YoY), NIM +10 bp QoQ / −22 bp YoY, coverage 322% from 306%, cost/income 50.52%, 2026F profit −14%, **2026F DPS 10 (48% payout)**, TP 220 (mid-2027, DDM), Outperform | 3Q26 | 2026-12-14 |
| MPC | bot.or.th news-20261028 (MPC meeting 5/2569, 28 Oct 2026): policy rate held at 1.00%, unanimous; GDP 2026 2.4% / 2027 2.1%; headline inflation 2.1% / 1.3%. December 2026 meeting: no result found in search on 2026-12-14 | 28 Oct 2026 | 2026-12-14 |
| BOTQ3 | naewna.com/n/?p=170827 — BOT banking-system brief Q3/2026: system loans +4.0% YoY, large corporate +10.4%, SME −4.2% (17th straight quarter), consumer −0.5%, NPL 535.2 bn = 2.82%, Stage 2 6.68%, SME NPL 9.1% | 3Q26 | 2026-12-14 |
| PMT3 | Permata 9M/2026, search-result headlines only (bisnis.com 28 Oct 2026 page = 403): net profit ≈ IDR 2.6 tn, loans IDR 172.9 tn (+10.1% YoY), CAR 32.5%, CET1 24.5%; 9M/2025 headline IDR 2.88 tn | 9M26 | 2026-12-14 |
| VB3 | search summary (pptvhd36 275997 / 276405, thaipublica 2026/05): CLICX (KTB + AIS + OR) licensed 14 May 2026, service from June 2026; the other two licensees' launch dates not found | 2026 | 2026-12-14 |
| OLD | `research/bbl-deep-dive-2026-10-19.md` and its source table (PR21–PR25, IQ, TR, UOBKH, DBS, BOT20, BOT21, WK, DP, SH, PP, HH) — where a row below cites one of those codes it is **carried from OLD, not re-opened this round** | 1H26 | 2026-10-19 |
| KC | `research/niwes-keep-or-cut-2026-10-28.md` — verdict KEEP, watch FY2026 DPS | 2026-10-28 | — |

Unreachable on 2026-12-14: bangkokbank.com (HTTP 403 on the news page, the IR page and the dividend-policy page) · bisnis.com (403) · aio.panphol.com/stock/BBL/dividend returned a page with no readable rows (so the third dividend source this round is OLD's PP table, unchanged). Consequence: dividend-policy wording is still not verbatim; holder list not refreshed.

---

## 1. One-page answer

**Facts first; the decision stays with Art and the head (R6).** BBL at 179.00 pays 5.6% on the last full year's dividend, is covered by more capital and reserves than in October, and trades at 0.58× book. Its profit is down a fifth this year. "Right track" for monthly buying over 10–20 years rests on the dividend **holding** near 10 baht, not on it growing.

1. **Yield today passes C1.** 10.00 ÷ 179.00 = 5.6% (FS A10); 3-year average yield 4.7% (FS flag AVG_YIELD_3Y; 3-year window = ours). FY2025 profit included 12,473 m of FVTPL + investment gains (Y) — normal EPS FY2025 = **18.7** (was 18.6 in OLD; section 2.3). Payout on normal EPS 53%.
2. **Q3/2026 (published 20 Oct 2026):** profit 9,489 m, −31.2% YoY, flat QoQ; 9M 29,981 m, −21.6% (IQ3, Y). Three quarters of the Q3 revenue decline came from market gains falling (non-interest income −5,276 m), one quarter from net interest income (−1,709 m) (KH, our arithmetic). NIM 2.50% in the quarter, up 10 bp QoQ (KH, ISX).
3. **Balance sheet is stronger than in October's book:** NPL 3.2% / 102,850 m (June: 3.3% / 105,261 m), coverage 322.1%, CET1 17.1%, CAR 21.5%, credit cost 1.19% in Q3 (PR3, KH, ISX).
4. **FY2026 dividend:** interim 2.00 paid (XD 9 Sep 2026). One broker expects the full year held at 10.00 = 48% payout (ISX 21 Oct 2026); FY2026 EPS ≈ 20.7–20.9 (ISX −14%; Y consensus). BBL has not paid more than 42% of reported EPS in the 16-year A12 window, so a cut to 8.5–9.5 is possible (`guess:` — payout 41–45% × 20.8). A cut would be T1 year 1 (first decline since FY2020).
5. **Year-5 dividend on earnings-based rates: 10.00 / 11.31 / 12.46 baht (bad 0% / mid 2.5% / good 4.5%)** = 5.6% / 6.3% / 7.0% of today's price. DCA table 10 / 15 / 20 years in section 4.
6. **What the strict numbers say against the story:** stripping all FVTPL + investment gains each year, normal EPS ran 23.5 (2023) → 23.3 (2024) → 18.7 (2025), and 9M/2026 on the same rule is 12.6 (≈16.8 annualised). Core earnings have been falling since 2024; reported profit hid it in 2025.

**Confidence: medium-high on reported figures** (profit, NIM, NPL, coverage, capital, dividends agree across the bank's press release, yfinance and at least one news compile). **Medium on normal EPS** (the gains line comes from yfinance, cross-checked against two broker/news breakdowns for 9M25 and Q3/26, but the bank's own table was not opened). **Low on FY2026 DPS** (one broker estimate + our payout arithmetic).

**Items for Art and the head (not decided here):**
- Confirm KEEP, and that a one-year FY2026 cut = hold per F3 (KC item 3).
- Whether `normal_eps` moves from 18.6 to 18.7 and gains the same-rule values for 2022–2024 (config block at the end). Growth scenarios stay 0 / 2.5 / 4.5%.
- T3's first trigger leg ("normal EPS down 2 fiscal years") is already met on the strict rule; the second leg (NIM < 2.3% for four quarters) is not. Whether to keep the two-leg design (section 6).
- BBL's weight in the new 4-stock plan — not stated in the job; section 8 gives arithmetic per weight.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year — sources compared

| FY | FS A1 (set.or.th 2021+, yahoo before) | Y XD list (fetched 2026-12-14) | OLD PP table (2026-10-19) | agree? |
|---|---:|---|---|---|
| 2018 | 6.50 | 2.00 (2018-09-12) + 4.50 (2019-04-23) | 2.00 + 4.50 | yes |
| 2019 | 7.00 | 2.00 (2019-09-04) + 5.00 (2020-04-21) | 2.00 + 5.00 | yes |
| 2020 | 2.50 | 2.50 (2021-04-21), no interim | 2.50, no interim (BOT order) | yes |
| 2021 | 3.50 | 1.00 (2021-09-08) + 2.50 (2022-04-21) | 1.00 + 2.50 | yes |
| 2022 | 4.50 | 1.50 (2022-09-07) + 3.00 (2023-04-21) | 1.50 + 3.00 | yes |
| 2023 | 7.00 | 2.00 (2023-09-06) + 5.00 (2024-04-23) | 2.00 + 5.00 | yes |
| 2024 | 8.50 | 2.00 (2024-09-04) + 6.50 (2025-04-23) | 2.00 + 6.50 | yes |
| 2025 | 10.00 | 2.00 (2025-09-10) + 8.00 (2026-04-22) | 2.00 + 8.00 | yes |
| 2026 (open) | 2 (not counted) | 2.00 (2026-09-09) | 2.00 interim | yes — open year, not counted |

No XD after 2026-09-09 (Y, 2026-12-14). No special dividend identified (OLD: every panphol row 2015–2026 is a regular dividend; not re-opened). Before 2004: carried from OLD — FY1996 6.00, FY1997 interim 2.00 only, no rows FY1998–2003.

### 2.2 Bank table (replaces "cash" and "debt" — D4 D10 D11)

| period | net profit (m) | NIM | ECL (m) | credit cost (ours = ECL ÷ average loans, annualised) | NPL ratio | NPL (m) | coverage | CET1 | Tier 1 | CAR | loans (m) | source |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FY2021 | 26,507 | 2.10% | 34,134 | — | 3.2% | — | 225.8% | 15.2% | 16.0% | 19.6% | 2,588,339 | OLD PR21 |
| FY2022 | 29,306 | 2.42% | 32,647 | 1.24% | 3.1% | — | 260.8% | 14.9% | 15.7% | 19.1% | 2,682,691 | OLD PR22 |
| FY2023 | 41,636 | 3.02% | 33,666 | 1.26% | 2.7% | — | 314.7% | 15.4% | 16.1% | 19.6% | ≈2,670,000 | OLD PR23 |
| FY2024 | 45,211 | 3.06% | 34,838 | 1.30% | 2.7% | — | 334.3% | 16.2% | 17.0% | 20.4% | 2,693,301 | OLD PR24 |
| FY2025 | 46,007 | 2.75% | 36,147 | 1.36% | 3.0% | ≈94,660 (implied by OLD TR "+11.2% YTD") | 324.1% | 17.2% | 17.2% | 21.8% | 2,608,286 | OLD PR25 · Y |
| 1H2026 | 20,492 | 2.46% | 17,435 | 1.32% | 3.3% | 105,261 | 306.3% | 16.9% | 16.9% | 21.4% | 2,678,467 | OLD IQ, TR · Y |
| **Q3/2026** | **9,489** | **2.50%** | **8,008** | **1.19%** (= ISX 1.19%) | **3.2%** | **102,850** | **322.1%** | **17.1%** | **17.1%** | **21.5%** | **2,692,861** | PR3 · KH · ISX · Y |
| **9M/2026** | **29,981** | **2.47%** | **25,444** | **1.28%** | — | — | — | — | — | — | (+3.2% YTD) | PR3 · IQ3 · TK3 |

Checks: Q3 pre-tax = NII 29,041 + non-interest income 11,634 − opex 20,518 − ECL 8,008 = 12,149 (KH) vs yfinance 12,148 · 9M pre-tax = 84,785 + 37,025 − 58,717 − 25,444 = 37,649 (TK3) vs yfinance 37,649 · 9M cost/income 58,717 ÷ 121,810 = 48.2% = PR3 · 9M ECL 25,444 − 1H 17,435 = 8,009 = KH Q3. Deposits 3,221,930 m (+0.8% YTD), loan-to-deposit 83.6% (PR3). Credit-cost column: FY2022–2024 use year-end loans of the two years; OLD's 1.52% (FY2025) and 1.48% (1H26) from a DBS search summary do not reproduce with ECL ÷ loans and are dropped (section 10 #1).

### 2.3 Where profit came from — basis for normal EPS

| line (m baht, Y annual) | 2022 | 2023 | 2024 | 2025 | 9M/2026 |
|---|---:|---:|---:|---:|---:|
| FVTPL + investment gains (Y "Gain On Sale Of Security") | −3,740 | −3,903 | 833 | **12,473** | 7,398 (Q1 3,813 · Q2 181 · Q3 3,404) |
| pre-tax profit | 37,229 | 52,046 | 56,567 | 55,988 | 37,649 |
| tax ÷ pre-tax | 20.1% | 19.2% | 19.4% | 17.2% | 19.5% |
| net profit | 29,306 | 41,636 | 45,211 | 46,007 | 29,981 |
| reported EPS (÷ 1,908.84 m shares) | 15.35 | 21.81 | 23.69 | 24.10 | 15.71 |
| **normal EPS = reported − gains × (1 − tax) ÷ shares** | **16.9** | **23.5** | **23.3** | **18.7** | **12.6** (≈16.8 annualised) |

Cross-checks of the gains line: 9M/2025 on Y = 12,473 − Q4/25 (−7,169) = 19,642 m vs UOB Kay Hian's 9.63 bn FVTPL + 10.0 bn investment gains = 19.63 bn (OLD UOBKH, 22 Oct 2025) · Q3/2026 on Y 3,404 m vs 829 + 2,575 = 3,404 m (KH). Two sources agree for both periods.

What was removed and why: **all** FVTPL and investment gains or losses, after tax — they follow the market (−3.7 bn to +12.5 bn in four years, average +1.4 bn) and do not repeat. Kept: ECL (36,147 m in 2025 — a normal cost for a bank, D1), Permata (recurring). Softer variant (strip only the excess over 2024's 833 m): 19.05. OLD's 18.6 used "non-interest income excess over 2024" (12,709 m) — re-computed here from the same Y lines: 18.59. Proposed value **18.7**; the 0.1 difference changes nothing in the tables.

Run-rate checks: trailing-12-month EPS 19.77 (Y; Q4/25 7,759 + 9M/26 29,981 = 37,740 m), in which net gains are only 229 m (−7,169 + 7,398) · FY2026 EPS ≈ 20.7 (ISX: −14%) to 20.9 (Y: 9M 15.71 + Q4 consensus 5.16).

### 2.4 Big-bank peers — closes of 2026-12-11; ratios = Y snapshot fetched 2026-12-14

| | BBL | KBANK | SCB (SCBX) | KTB | TTB |
|---|---:|---:|---:|---:|---:|
| close 2026-12-11 | 179.00 | 248.00 | 153.50 | 42.60 | 2.58 |
| PBV (Y) | **0.58** | 1.00 | 1.07 | 1.31 | 0.98 |
| PE trailing (Y) | **9.1** | 11.4 | 12.3 | 12.5 | 10.8 |
| dividend yield (Y, trailing 12 m) | 5.59% | 4.84% | 7.35% | 4.98% | 6.28% |
| ROE (Y, TTM) | **6.5%** | 8.5% | 8.7% | 10.8% | 9.1% |
| payout (Y) | 51% | 56% | 90% | 74% | 62% |
| Q3/2026 profit (m, Y) | 9,489 | 12,720 | 10,677 | 12,582 | 5,457 |
| Q3 YoY (BKB) | −31% | −2.21% | −11.44% | −13.94% | +3% |
| 9M/2026 profit (m) | 29,981 (−21.6%) | 40,635 (+3.43%; 39,311 ex one-off, TK3) | 31,989 (Y sum) | 37,145 (Y sum) | 16,139 (Y sum; +4.81% BKB) |
| NIM 9M | 2.47% | 2.89% (TK3) | not found | not found | not found |
| NPL ratio Sep 2026 | 3.2% | 3.18% (search summary 2026-12-14, page not opened — DC-3) | not found | 2.93% (BKB) | 2.88% (TK3 headline) |
| coverage | 322.1% | not found | not found | 205.3% (BKB) | 159% (search summary) |

Read: still the cheapest on book and earnings, lowest ROE, largest profit fall of the big four this year, highest coverage. The discount has a reason (D13 D14).

### 2.5 Crisis years (FS A2 · OLD table 2.5 for the causes)

| crisis | DPS before → during | cut | back to prior level | cause |
|---|---|---:|---|---|
| 1997–98 | 6.00 (FY1996) → 2.00 (FY1997) → none ≈FY1998–2003 | −67% then −100% | 6.00 again in FY2011 (FS A1) | systemic crisis + recapitalisation (OLD, not re-verified) |
| 2008–09 | 3.00 → 3.00 → 4.00 | 0% | no cut | FS A2 |
| 2020 | 7.00 → 2.50 | −64% | 3 years (7.00 in FY2023) | BOT letter 19 Jun 2020 suspending interim dividends; FY2020 payout capped ≤50% of profit (OLD BOT20 / BOT21); EPS −52% (FS A5) |

---

## Must answer 1 — Q3/2026 and 9M profit, NIM, credit cost, CET1 vs October

"October" = what OLD (2026-10-19) had: 1H/2026 actuals + the broker preview for Q3.

| item | October book | Q3 / 9M 2026 actual | source + date |
|---|---|---|---|
| Q3 net profit | preview 9,800 m (−29% YoY) | **9,489 m, −31.2% YoY, −0.1% QoQ** (Q2 9,498 m) | IQ3 21 Oct 2026 · Y |
| 9M net profit | 1H 20,492 m (−16.2%) | **29,981 m, −21.6%** (9M/25 38,247 m) | IQ3 · PR3 · Y |
| NIM | 1H 2.46%; preview Q3 2.4% | **Q3 2.50%** (Q3/25 2.72%; +10 bp QoQ) · **9M 2.47%** (9M/25 2.81%) | KH · ISX · PR3 · IQ3 |
| net interest income | 1H −12.4% YoY | Q3 29,041 m, −5.6% YoY, +5% QoQ · 9M 84,785 m | KH · ISX · TK3 |
| non-interest income | — | Q3 11,634 m, −31.2% YoY (investment gains 829 m −77.9%, FVTPL 2,575 m −52.9%, net fees 6,761 m +3.2%) · 9M 37,025 m | KH · TK3 |
| ECL | 1H 17,435 m | Q3 8,008 m (−17.8% YoY) · 9M 25,444 m (−13.9%) | KH · PR3 · TK3 |
| credit cost | 1H "1.48%" (DBS summary — dropped) / ours 1.32% | **Q3 1.19%** (−7 bp QoQ, −27 bp YoY) · 9M ours 1.28% | ISX 21 Oct 2026 · ours |
| CET1 / Tier 1 / CAR | 16.9% / 16.9% / 21.4% (Jun) | **17.1% / 17.1% / 21.5%** (Sep) — end-2025 was 17.2 / 17.2 / 21.8 | PR3 · IQ3 |
| NPL ratio / amount | 3.3% / 105,261 m; preview 3.5% | **3.2% / 102,850 m** (−2.3% QoQ; ≈ +8.7% vs end-2025) | PR3 · KH |
| coverage | 306.3%; preview 303% | **322.1%** | PR3 · KH · ISX |
| loans | 2,678,467 m (+2.7% YTD) | 2,692,861 m (+3.2% YTD, +0.5% QoQ) — large corporate + international | PR3 · ISX |
| cost / income | — | Q3 50.4% (43.4% a year ago) · 9M 48.2% | KH · PR3 |

Read: profit came in 3% below the preview, but NIM, NPL and coverage all came in better than the preview. The NPL stock fell for the first time this year. The profit drop is now driven more by market gains normalising than by interest income.

## Must answer 2 — expected FY2026 DPS, and would a cut be the first T1 year?

| fact | number | source + date |
|---|---|---|
| FY2026 interim | 2.00, XD 9 Sep 2026 (same as FY2025 interim) | Y XD list · OLD PP |
| FY2026 final | not announced — board ~late Feb 2027 (pattern of prior years; FY2026 results due 2027-01-19, Y) | Y calendar |
| broker estimate of FY2026 DPS | **10.00 (48% payout), "sustain"** | ISX 21 Oct 2026 |
| second broker estimate after Q3 | **not found** — searched "BBL 3Q26 broker note DPS 2026F" and the Thai equivalent on 2026-12-14; older notes (InnovestX Apr / Jul 2026) also said 10.00 | search 2026-12-14 |
| FY2026 EPS | ≈20.7 (ISX: profit −14%) · ≈20.9 (Y: 9M 15.71 + Q4 consensus 5.16) | ISX · Y |
| payout needed to hold 10.00 | 48% of 20.8 · A12 history on reported EPS: 35–42% in 2010–2019 and 2025 (41.5% on 24.10), 25–36% in 2020–2024 | ours · FS A12 |
| DPS if payout stays in its old band | 41.5% × 20.8 = 8.6 · 45% × 20.8 = 9.4 (`guess:` — the board has not said) | ours |

**T1 answer:** yes — any FY2026 DPS below 10.00 is the first down-year since FY2020 and therefore year 1 of T1. T1 opens a review only at 2 years in a row (FY2026 and FY2027), and F3 uses the same count. A cut to 8.95 or less would also put the yield under 5% of today's price (8.95 ÷ 179).

**Cause — temporary or permanent?** Facts:
- Rates: policy rate 1.00%, held unanimously on 28 Oct 2026; the MPC raised its GDP view to 2.4% (2026) / 2.1% (2027) and flagged inflation risk, i.e. no signal of further cuts (MPC). NIM history moves with the rate cycle: 2.10% (2021) → 3.06% (2024) → 2.47% (9M/26) (table 2.2). Q3 NIM rose 10 bp QoQ and NII rose 5% QoQ (ISX) — the first up-quarter this year.
- Market gains: 12,473 m in 2025 vs 7,398 m in 9M/26 (Y) — this part of the fall is a return to normal, not damage.
- Credit: ECL down 13.9% in 9M, NPL stock down QoQ, coverage up (PR3, KH).
- What would make it permanent: NIM stuck ≤2.5% for years with a 1.00% policy rate (the rate has now been 1.00% since Feb 2026 — OLD MPC), SME loans shrinking for 17 quarters (BOTQ3), ROE 6.5% (Y).

Reading (ours): the **cause is cyclical** — no evidence in Q3 of a broken franchise — but "temporary" here can mean several years of a flat or slightly lower dividend. Under F3 / Niwes section 4 that is "evaluate, do nothing if temporary", not a sell signal.

## Must answer 3 — updated earnings-based scenarios + DCA

See section 4 (scenario table 4.1, lump 4.2, DCA 10 / 15 / 20-year table 4.3).

---

## 3. D1–D18 one by one

| # | answer | evidence (FS section / source + date) | type | confidence |
|---|---|---|---|---|
| D1 | **Yield 5.6% ≥ 5% — passes C1.** 10.00 ÷ 179.00 (close 2026-12-11); 3-year average yield 4.7% (below 5%; 3-year window = ours). Paid from normal profit? Partly: FY2025 EPS 24.10 includes 12,473 m of FVTPL + investment gains. **Normal EPS FY2025 = 18.7** — removed: all FVTPL + investment gains after tax (12,473 × (1 − 17.2%) = 10,329 m = 5.41/share), because they follow the market and swung −3.7 bn to +12.5 bn in 4 years; kept: ECL 36,147 m (normal bank cost) and Permata. Payout on normal EPS 53%. No loss year. | FS A10 A5 A12 · section 2.3 (Y annual, cross-checked UOBKH 22 Oct 2025 and KH Oct 2026) | number + person | medium |
| D2 | **Year-5 (FY2030) DPS 10.00 / 11.31 / 12.46 at 0% / 2.5% / 4.5%** = 5.6% / 6.3% / 7.0% of 179.00; on cost 172.10: 5.8% / 6.6% / 7.2%. Rates are earnings-based: normal-EPS CAGR 2015→2025 0.4% (17.90 → 18.7), 2010→2025 2.5% (12.96 → 18.7); reported 10 y 3.0%, 15 y 4.2%; to FY2026F 20.8: 10 y (base 2016) 2.2%, 15 y (base 2011) 2.5%. All base years are normal years; the 5-y rate 15.6% (base 2020, BOT-cut year) is rejected. Why it can hold: NIM turned up in Q3, loans +3.2% YTD from corporates and overseas, coverage 322%, CET1 17.1%. Obstacles: payout must rise to ~48% just to hold 10.00 in FY2026; strict normal EPS has fallen since 2023; rate at 1.00%; SME / consumer loans shrinking system-wide; ROE 6.5%. C2 flag: not lit (mid 6.3%). | FS A3 A4 · section 4 · PR3 · ISX · MPC · BOTQ3 | number + person | medium |
| D3 | Not needed as a C3 exception (yield ≥5%). DPS up 5 years running (FS A1), but 2021–23 = recovery from the BOT cut and 2024–25 came with payout 32% → 41.5% of reported EPS — payout-driven, not counted as growth. | FS A1 A12 | number | high |
| D4 | Profit can fall 46% from normal EPS 18.7 (58% from reported 24.10; 52% from FY2026F 20.8) before a 10.00 dividend hits 100% payout (FS A5 prints 46.2% on 18.60; our number, not Niwes'). Worst EPS year 2020 −52% and DPS still 2.50 — cut by BOT order (BOT20 / BOT21), not by inability; one cut ≥10% in 22 years, recovered in 3 (FS A2). Capital today CET1 17.1% / CAR 21.5% / coverage 322% vs 15.2% / 19.6% / 226% at end-2021 (table 2.2, `manual_facts`). The binding constraints are the board's payout habit and a regulator order, not solvency. | FS A2 A5 A12 · table 2.2 · OLD BOT20 BOT21 | number + person | high |
| D5 | Revenue up 11 of 15 years; streak to the latest year 0 (FS A5; bank revenue follows the rate cycle). EPS: FS shows a 2025 stumble because A5 now prints normal EPS 18.60; reported EPS rose 5 years (base 2020 abnormal). DPS up 5 years; flat at 6.50 for 2012–2018. Stumbles: 2016, 2020 (COVID + BOT), 2026 in progress (9M −21.6%). 2026 cause = rate cuts + gains normalising → cyclical (Must answer 2). | FS A1 A5 · IQ3 · section 2.3 | number + person | high |
| D6 | Founded 1944, listed 1975 (OLD WK — carried into `manual_facts`); paid every year 2004–2025 = 22 years (FS A1), with ~6 dividend-less years after 1997 (OLD). Market cap 341,683 m (179.00 × 1,908.84 m shares, Y); total assets 4.73 tn (Y, 30 Sep 2026). Passes "old and large". | FS A1 · Y · OLD WK | number | high |
| D7 | Policy: no % stated — pays when profitable, weighing long-term shareholder return and capital adequacy (OLD DP; **wording not verbatim, bangkokbank.com 403 again on 2026-12-14**). Actual: 35–42% of reported EPS in normal years, 2.00 interim in every normal year (FS A12, Y). Interim FY2026 held at 2.00 while 1H profit fell 16% — consistent with "steady, never generous". No new SEC case involving BBL's large holders found (search 2026-12-14; the only hits were Bangkok Life 2017 and a branch employee). Holder list not refreshed (panphol unreadable) — OLD: Thai NVDR 23.38%, City Realty 4.70% (Apr 2026). | OLD DP SH · FS A12 · search 2026-12-14 | person | medium |
| D8 | **a. Industry declining?** No — growing slowly and unevenly: system loans +4.0% YoY in Q3/2026 (Q2 +2.0%, OLD BOTQ) on large corporates +10.4%; SME −4.2% (17th quarter), consumer −0.5%; system NPL 2.82% flat; Stage 2 down to 6.68% (BOTQ3). 10 listed banks' 9M profit 198,968 m, −3.60%; Q3 −9.70% (BKB). Policy rate 1.00% (MPC 28 Oct 2026); GDP 2.4% / 2.1%. **b. Disruptors:** (1) long low rates — happening; (2) virtual banks — now live: CLICX in service since June 2026 (VB3), aimed at mass retail / small SMEs where BBL is small; (3) corporates moving to the bond market — slow; (4) another BOT dividend order — happened in 2020. | BOTQ3 · BKB · MPC · VB3 | person | medium |
| D9 | Not number one in every line. Strength: large-corporate and international lending — exactly the two segments that grew in 2026 (PR3; BOTQ3 large corporate +10.4%) — plus Permata 89.12% (OLD WK). Weak in retail / digital and lowest ROE of the big four (table 2.4). Market-share figure: not found (not searched again this round). | PR3 · BOTQ3 · table 2.4 | person | medium |
| D10 | Bank substitute for "cash": CET1 17.1%, CAR 21.5%, coverage 322.1%, credit cost 1.2–1.4% a year since 2022 and 1.19% in Q3 (table 2.2 → `manual_facts`). Ample; stronger than June. | table 2.2 · PR3 · ISX | number + person | high |
| D11 | Bank substitute for "debt": NPL 3.2% vs KTB 2.93%, TTB 2.88%, KBANK 3.18% (the last from a search summary) — highest of those found, but the stock fell 2.3% in Q3 and coverage is 322% vs KTB 205%. FS prints no A6 for banks. | table 2.4 · KH · BKB | number | medium |
| D12 | Table 2.5: 2008–09 no cut; 2020 −64% by order, 3 years to recover; 1997 suspended ~6 years. | FS A2 · OLD | number | high |
| D13 | On paper yes, unpriced for years: book value 308.39/share vs price 179.00 = 0.58× (Y); Permata 89.12% — 9M/2026 profit ≈ IDR 2.6 tn, about 10% below 9M/2025's 2.88 tn headline (PMT3, search-level; our comparison), CET1 24.5%; excess capital ≈ 9 points of CET1 over the ~8% floor (floor from OLD, not re-verified). Nothing unlocked: no buyback, no special dividend. Permata's THB value not re-computed (exchange rate not fetched). | Y · PMT3 · OLD | number + person | low–medium |
| D14 | Cheap vs its own history on yield: 5.6% is at the 80th percentile of its 10 year-end yields 2.1–5.9% (FS A10 label "cheap vs itself"; rule = ours). PE 9.6 on normal EPS (FS), 9.1 trailing (Y) — under the "PE < 10" line (weak evidence, S2 summary). PBV 0.58, own range 0.47–0.96, above 60% of past year-ends (FS). 1-year range 155.5–204.0 (Y). Broker TP 220 (ISX, mid-2027). "Another 20–30% down" (ours) = 143.2 / 125.3 → 7.0% / 8.0% on 10.00. Whether that is "appropriate price" in Niwes' sense is a person's call. | FS A10 · Y · ISX | number + person | high |
| D15 | Belief table — section 5A (4 beliefs, each with dated counter-evidence and a T-flag falsifier). | section 5A | person | — |
| D16 | Flag table — section 6; every flag names its belief, every belief has a flag. | section 6 | number + person | — |
| D17 | Art's call. Facts: BBL is already held; in the new 4-stock plan BBL and TCAP (whose engine is ttb) are both banks → 2 of 4 names share the rate cycle and any BOT dividend order. KBANK was flagged on 2026-10-28 as the comparison (9M profit +3.4% vs BBL −21.6%; KBANK yield 4.84% vs 5.59%, PBV 1.00 vs 0.58 — table 2.4). Art does not apply "5 stocks 5 industries" (2026-10-19). | KC · table 2.4 · section 8 | person | — |
| D18 | n/a — AMATA only. | — | — | — |

---

## 4. Dividend vs cost — facts only (the 7–12% direction is not judged here)

Base DPS = FY2025 10.00 · price 179.00 (close 2026-12-11) · cost of the lump 172.10. Computed with the fact sheet's own `dca_yoc` and the A4 formula (`files/bbl/calc.py`, 2026-12-14); the price-179.00 columns match FS A4 line for line.

### 4.1 Earnings-based growth scenarios (ours — not Niwes' words, not a forecast) — unchanged from October after re-check

| scenario | DPS growth / yr | basis (base year stated) | what must be true |
|---|---:|---|---|
| bad | 0.0% | normal EPS 2015 → 2025: 17.90 → 18.7 = +0.4%/yr (base 2015 normal); strict normal EPS falling since 2023; FY2026 profit −14% (ISX) | DPS held at 10.00 by lifting payout to ~48–55%; no BOT order |
| mid | 2.5% | normal EPS 2010 → 2025: 12.96 → 18.7 = +2.5%/yr (base 2010 normal); reported EPS 2011 → FY2026F 20.8 = +2.5%/yr; system loans +4.0% (BOTQ3) | earnings grow again from 2027; payout ≥ 48% of EPS kept |
| good | 4.5% | reported EPS 2010 → 2025: 12.96 → 24.10 = +4.2%/yr (end year 2025 inflated by gains — upper bound) + payout room to 55% | rates turn up, gains recur, Permata loan growth ~10% continues |

Below the bad case (not a growth rate, shown for honesty): if FY2026 DPS is reset to 8.50–9.50 and then stays flat, yield on 179.00 = 4.7–5.3%, on 172.10 = 4.9–5.5%.

### 4.2 Lump already held, cost 172.10 — DPS of year N ÷ cost

| scenario | growth | year | DPS | @172.10 (held) | @179.00 (today) | @143.20 (−20%) | @107.40 (−40%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bad | 0.0% | 5 / 10 / 15 / 20 | 10.00 | 5.8% | 5.6% | 7.0% | 9.3% |
| mid | 2.5% | 5 | 11.31 | 6.6% | 6.3% | 7.9% | 10.5% |
| mid | 2.5% | 10 | 12.80 | 7.4% | 7.2% | 8.9% | 11.9% |
| mid | 2.5% | 15 | 14.48 | 8.4% | 8.1% | 10.1% | 13.5% |
| mid | 2.5% | 20 | 16.39 | 9.5% | 9.2% | 11.4% | 15.3% |
| good | 4.5% | 5 | 12.46 | 7.2% | 7.0% | 8.7% | 11.6% |
| good | 4.5% | 10 | 15.53 | 9.0% | 8.7% | 10.8% | 14.5% |
| good | 4.5% | 15 | 19.35 | 11.2% | 10.8% | 13.5% | 18.0% |
| good | 4.5% | 20 | 24.12 | 14.0% | 13.5% | 16.8% | 22.5% |

Growth needed from 10.00 for the lump at 172.10 (arithmetic): to 7% of cost — 3.8%/yr by year 5, 1.9% by year 10, 1.2% by year 15, 0.9% by year 20 · to 12% of cost — 15.6% / 7.5% / 5.0% / 3.7%.

### 4.3 DCA — new money bought every month from today's price · dividend of year N ÷ all money put in by then

"grows" = buy price rises at the same rate as the dividend (yield at purchase stays 5.6%) · "flat" = every purchase at 179.00. The sheet's rule assumes equal monthly amounts; uneven amounts or 1–2 buys a month change the result only through the average price paid.

**(a) Fact-sheet rule: buy for 10 years, then hold**

| scenario | growth | year 10: grows / flat | year 15: grows / flat | year 20: grows / flat |
|---|---:|---|---|---|
| bad | 0.0% | 5.6% / 5.6% | 5.6% / 5.6% | 5.6% / 5.6% |
| mid | 2.5% | 6.3% / 7.2% | 7.2% / 8.1% | 8.1% / 9.2% |
| good | 4.5% | 7.0% / 8.7% | 8.8% / 10.8% | 10.9% / 13.5% |

(year 5, still buying: bad 5.6 / 5.6 · mid 6.0 / 6.3 · good 6.3 / 7.0)

**(b) Owner's plan F4: keep buying every month the whole way (10, 15 or 20 years of buying)**

| scenario | growth | after 10 years: grows / flat | after 15 years: grows / flat | after 20 years: grows / flat |
|---|---:|---|---|---|
| bad | 0.0% | 5.6% / 5.6% | 5.6% / 5.6% | 5.6% / 5.6% |
| mid | 2.5% | 6.3% / 7.2% | 6.8% / 8.1% | 7.2% / 9.2% |
| good | 4.5% | 7.0% / 8.7% | 7.9% / 10.8% | 9.0% / 13.5% |

Read (fact): when the price rises with the dividend, buying for longer keeps pulling the average cost up, so 20 years of buying yields less on money invested than 10 years of buying then holding (mid: 7.2% vs 8.1%). In the bad case every path is 5.6%. The "flat price" column is the ceiling; the "grows" column is the floor for a given growth rate.

### 4.4 Numbers still unknown that would move the answer
- FY2026 final dividend (board ~late Feb 2027) — decides whether T1 year 1 starts and resets the base of every table above.
- FY2026 results (2027-01-19, Y): Q4 NIM and whether Q3's +10 bp held.
- December 2026 MPC decision — not found on 2026-12-14.
- The bank's own FVTPL / investment-gain table (IR site 403) — would confirm normal EPS 18.7 vs 19.05.

---

## 5. What breaks it — ordered by chance × damage to the dividend (all odds = `guess:`)

| # | cause | chance (10 y) | damage to DPS | temporary / permanent | evidence |
|---|---|---|---|---|---|
| 1 | Policy rate stays ≤1.0% for years → NIM ~2.5%, profit flat | high — rate 1.00% all of 2026 since February, held 28 Oct 2026 | DPS flat, or −5 to −15% once if the board keeps payout ≤45% | cyclical, length unknown | MPC · table 2.2 |
| 2 | Board keeps payout at 40–45% despite 17% CET1 | high — 16-year habit | FY2026 DPS 8.6–9.4 instead of 10.00; "good" scenario never happens | cultural | FS A12 · Must answer 2 |
| 3 | NPL turns up again (SME, households) → ECL above 1.5% of loans | medium — SME NPL 9.1% system-wide, but BBL's stock fell in Q3 | profit −20 to −40% in the year; coverage 322% absorbs first | 1–3 years | BOTQ3 · KH |
| 4 | BOT orders dividend limits again in a system shock | medium-low — done 2020–21 | −50 to −70% for a year, 2–3 years back | temporary, but trips T1 without business failure | OLD BOT20 BOT21 |
| 5 | Permata / Indonesia shock | medium | ≤~15% of profit (OLD estimate) → DPS −5 to −10% | temporary | PMT3 (9M profit ≈ −10% YoY) |
| 6 | Virtual banks + digital rivals raise deposit costs | low for 5 years, rising | NIM −0.1 to −0.3 pt | permanent, slow | VB3 (CLICX live June 2026) |
| 7 | 1997-type crisis with recapitalisation | low — CET1 17.1% | −100% for years + dilution | permanent per old share | table 2.5 |

Summary: what removes the dividend permanently (6, 7) is slow or unlikely; what stalls or dips it (1, 2, 3) is likely and partly under way. The main risk to a 10–20-year buying plan is "no growth", not failure.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | belief (1 sentence) | strongest counter-evidence + source + date | falsifier → flag in section 6 |
|---|---|---|---|
| B1 | "The 2026 profit fall is only the rate cycle; earnings snap back when rates rise." | Stripping market gains, normal EPS already fell 23.5 → 23.3 → 18.7 in 2023–2025 — the 2024 slip came before the policy rate reached today's level (it was cut to 1.25% only on 17 Dec 2025, bot.or.th MPC 6/2568 via search 2026-12-14) — and 9M/2026 is 12.6 (≈16.8 annualised) (section 2.3, Y 2026-12-14); rate held at 1.00% with no cut or hike signalled (MPC 28 Oct 2026) | **T3**: normal EPS down again in FY2026 and FY2027 **and** NIM < 2.3% four straight quarters → treat as permanent |
| B2 | "BBL will hold 10.00 for FY2026 because its capital is so strong." | Holding 10.00 needs ~48% payout; the highest payout in FS A12 (2010–2025, reported EPS) is 42%; policy states no % (OLD DP); in 2020 CET1 ≈17% did not prevent a 64% cut (OLD BOT20) | **T1**: FY2026 DPS < 10.00 = year 1; FY2027 also lower = review · **T4-bank**: payout > 70% of normal EPS or CET1 < 14% |
| B3 | "PBV 0.58 is half price; the market will re-rate it." | PBV has been 0.47–0.96 at ten year-ends and is higher today than in 60% of them (FS A10); ROE 6.5% TTM is the lowest of the big four (Y 2026-12-14); no buyback or special dividend in 2015–2026 (OLD PP) | **T2**: lump yield on cost in year 10, mid case, < 7% ⇔ latest full-year DPS < 9.41 · payout still ≤45% at FY2027 = "good" scenario dead |
| B4 | "Asset quality has turned — NPL is falling and coverage is 322%." | One quarter only: NPL stock is still ≈8.7% above end-2025 and the ratio 3.2% vs 3.0% (KH, PR3); system SME NPL 9.1%, SME loans shrinking 17 quarters (BOTQ3, Q3/2026); 9M ECL was cut 13.9% while NPL was higher than a year-end ago — lower provisions supported profit | **T5**: BBL NPL > 4.5% or coverage < 200% · **T6-bank**: NPL ratio > 1.0 pt above big-bank peers for 3 years |

"Niwes holds banks" is not used as a reason to hold: no 2025–26 Niwes statement on banks was found (niwes-principles section 0 #5).

---

## 6. "Wrong-track" flags T1–T6 for a bank (thresholds = ours, for Art to confirm; each flag → the D15 belief it watches)

| flag | bank measure | value today (source) | opens a review | points to "permanent" | watches | where to read |
|---|---|---|---|---|---|---|
| T1 | DPS of a fiscal year below the prior year | FY2025 10.00 (+18%) — not lit (FS) · FY2026 interim 2.00 unchanged; final unknown | down 2 fiscal years (FY2026 + FY2027) — F3 | down 3 years, or < 7.00 (FY2019 level) without a BOT order | B2 | set.or.th / yfinance XD, Feb–Mar and Aug–Sep |
| T2 | lump yield on cost 172.10 in year 10, mid case | 7.4% — not lit (FS prints 7.2% on 179.00) | < 7% ⇔ latest DPS × 1.025^10 < 12.05 ⇔ latest DPS < 9.41 | — | B3 | recompute after each final dividend (FS A4) |
| C2 | year-5 DPS, mid case, ÷ today's price | 6.3% — not lit (FS) | < 5% ⇔ DPS × 1.025^5 < 8.95 | — | B2 B3 | FS |
| T3 | why earnings fell: normal EPS / NIM | normal EPS 23.5 → 23.3 → 18.7 (2023–25) — **first leg met on the strict rule**; NIM Q3 2.50%, 9M 2.47% — second leg not met | normal EPS down 2 fiscal years **and** NIM < 2.3% four straight quarters | profit down 3 years with neither NPL nor rates as the cause | B1 | quarterly press release (thaipr mirror) + yfinance gains line |
| T4 (bank) | capital instead of cash flow | CET1 17.1%, CAR 21.5%; payout 53% of normal EPS | CET1 < 14%, or payout > 70% of normal EPS two years, or a BOT dividend order | CET1 < 11% or a capital raise | B2 | quarterly release · BOT circulars |
| T5 | industry / asset quality | BBL NPL 3.2%, coverage 322%; system NPL 2.82%; rate 1.00% | BBL NPL > 4.5% or coverage < 200% · rate ≤ 0.5% for 2 years | NPL > 6% with coverage < 150% | B4 | BOT quarterly brief · MPC |
| T6 (bank) | NPL vs peers | 3.2% vs KTB 2.93 / TTB 2.88 / KBANK 3.18 | gap > 1.0 pt above peers 3 years | gap > 2 pt and coverage below peers | B4 | half-year bank compiles |

FS flags on 2026-12-14: T1, T2, C2, PAYOUT (54%), LOSS all not lit; T4 / T6 not computed for banks by the sheet (replaced above). Next data: FY2026 results 2027-01-19 (Y) · final dividend ~late Feb 2027 · XD ~Apr 2027.

---

## 7. Is today's price cheap or expensive (facts for a monthly buyer — not an order)

- Close 179.00 on 2026-12-11 (FS, Y); 186.00 on 2026-10-15 in OLD → −3.8%. One-year range 155.5–204.0 (Y) → 12% below the high, 15% above the low. Month-end closes 2026: Jan 158.0 · Mar 166.5 · Jun 179.5 · Jul 191.5 · Sep 184.5 · Nov 183.0 (Y, actual closes, not dividend-adjusted).
- Own history (FS A10, year-end closes): yield 5.6% at the 80th percentile of 2.1–5.9% → label "cheap vs itself" (rule = ours); PE 9.6 on normal EPS; PBV 0.58 (0.47–0.96).
- Peers (2.4): lowest PBV and PE, lowest ROE — the discount matches the fundamentals.
- Broker: ISX TP 220, Outperform (21 Oct 2026). No second post-Q3 target found.
- "Another 20–30% down" (ours): 143.2 / 125.3 → yield on 10.00 = 7.0% / 8.0%. Cash for panic buying is a portfolio matter (F5), not decided here.

## 8. Weight in the portfolio — what a bank-wide cut would cost

- BBL's weight in the new 4-stock + 5% cash plan is not stated in this job (old plan: 22.5%). Arithmetic for any weight w, assuming all holdings yield about the same: a 2020-size cut (−64%) on BBL removes ≈ 0.64 × w of the portfolio's dividend for that year — 14% at w = 22.5%, 16% at w = 25%.
- A 2020-type BOT order hits every bank at once; TCAP's income is mostly ttb, so 2 of the 4 names would be cut together (D17). In 2020 BBL recovered its dividend in 3 years (FS A2).
- No proposal to change the weight — Art's decision.

## 9. What the system should prepare next time (done by hand this round)

- The yfinance annual / quarterly line "Gain On Sale Of Security" equals the bank's FVTPL + investment gains (matched in 9M/25 and Q3/26) → normal EPS for a bank can be computed by script: reported − gains × (1 − tax) ÷ shares.
- yfinance "Net Interest Income" for BBL is **not** the bank's reported NII (Q3/26: 32,223 m vs 29,041 m) — do not use it for NIM or NII trends; pre-tax and net profit do match.
- The bank's quarterly press release is reliably mirrored on thaipr.net (EN) within a day; bangkokbank.com itself returns 403 to scripts.
- The 2026-12-14 fact sheet was printed without `--cost`; A4 therefore has no 172.10 column (computed here).
- `manual_facts/BBL.json` now carries the Q3 and 9M/2026 rows and flat "latest" keys.

## 10. Where the 2026-10-19 book was wrong or has been replaced

| # | OLD section | said | now (source) | type |
|---|---|---|---|---|
| 1 | 2.2 credit cost FY2025 "1.52%" and 1H26 "1.48%" (DBS search summary) | — | do not reproduce: ECL ÷ average loans = 1.36% and 1.32%; ISX's Q3 1.19% reproduces exactly with ECL ÷ average loans → DBS figures dropped from the table and from `manual_facts` | unverifiable → replaced |
| 2 | 2.3 used yfinance "Net Interest Income" as NII (2025: 134,331 m) and derived non-interest income as revenue − NII | — | that line overstates bank-reported NII (Q3/26: 32,223 vs 29,041 m, KH); the levels in OLD 2.3 are therefore not the bank's NII / non-NII. The year-on-year difference (12,709 m) is still close to the gains line (12,473 m) | wrong label |
| 3 | normal EPS FY2025 18.6 | excess non-interest income over 2024 | 18.7 on the gains line, cross-checked with two sources; same rule now gives 2022–2024 as well (16.9 / 23.5 / 23.3) | refined |
| 4 | 2.2 Q3 preview row (profit 9,800 m, NIM 2.4%, NPL 3.5%, coverage 303%) | estimate | actual 9,489 m, 2.50%, 3.2%, 322.1% (PR3, KH) | replaced by actuals |
| 5 | D8 "virtual banks not verified live" | — | CLICX in service since June 2026 (VB3, search-level) | updated |
| 6 | D8 GDP 2026 1.5% / 2027 2.0% (MPC Apr 2026) | — | 2.4% / 2.1% (MPC 28 Oct 2026) | updated |
| 7 | D8 system loans +2.0% (Q2/26) | — | +4.0% (Q3/26, BOTQ3) | updated |
| 8 | 2.4 peer table (closes 2026-10-19) | — | closes 2026-12-11, Q3 profits (table 2.4) | updated |
| 9 | T3 "value today" | normal EPS 18.6, 1H EPS −16% | on the same strip rule normal EPS has fallen two fiscal years already (2024, 2025) — first leg met | new finding |
| 10 | D13 Permata "+4.5% profit in 1H26" | — | 9M/2026 ≈ IDR 2.6 tn vs 2.88 tn headline a year earlier ≈ −10% (PMT3, search-level, our comparison) | updated, low confidence |
| 11 | FS A5 row 2025 | — | the sheet prints 18.60 (normal EPS from config) in the EPS column next to net profit 46,007 m; reported EPS is 24.10 — a reader can mistake it for a profit drop | note for the head |

---

## ค่าที่ต้องจดลง config

The head writes this into `config.json` (this job did not touch it). After writing, re-run `fact_sheet.py BBL --refresh --cost BBL=172.10` so A3 / A4 / A12 pick the values up.

```json
{
  "normal_eps": {
    "BBL": {
      "2025": 18.7,
      "2024": 23.3,
      "2023": 23.5,
      "2022": 16.9,
      "_source": "research/bbl-deep-dive-2026-12-14.md section 2.3 — rule for every year: reported EPS minus (FVTPL + investment gains, yfinance annual line 'Gain On Sale Of Security') x (1 - tax/pre-tax) / 1,908.84 m shares. FY2025: 24.10 - 12,473 m x (1-0.172) / 1,908.84 = 18.69 (gains cross-checked: 9M25 19,642 m vs UOB Kay Hian 19.63 bn; Q3/26 3,404 m vs Kaohoon 829+2,575). FY2024: 23.69 - 833 m x 0.806 = 23.33. FY2023: 21.81 + 3,903 m loss x 0.808 = 23.46. FY2022: 15.35 + 3,740 m loss x 0.799 = 16.92. ECL kept as normal bank cost; Permata kept. Softer FY2025 variant (strip only excess over 2024) 19.05; the 2026-10-19 value was 18.6",
      "_as_of": "2026-12-14"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "BBL": {
        "bad": 0.0,
        "mid": 0.025,
        "good": 0.045,
        "source": "research/bbl-deep-dive-2026-12-14.md section 4.1 — earnings-based, unchanged after re-check with Q3/2026: bad = normal-EPS CAGR 2015-2025 0.4% (17.90 -> 18.7), dividend held flat while payout rises; mid = normal-EPS CAGR 2010-2025 2.5% (12.96 -> 18.7) and reported EPS 2011 -> FY2026F 20.8 2.5%; good = reported-EPS CAGR 2010-2025 4.2% plus payout room to 55%. 5-y rate rejected (base 2020 = BOT-cut year)",
        "as_of": "2026-12-14"
      }
    }
  }
}
```

`special_dividends`: none for BBL.

---

## acceptance (checked line by line)

- every D1–D18 answered with a fact-sheet section or external source + date → section 3, 18 rows, evidence column with FS section codes and dated source codes; D1 gives normal EPS FY2025 18.7 with what was removed (all FVTPL + investment gains after tax, 5.41/share) and why; D2 gives year-5 DPS 10.00 / 11.31 / 12.46 from earnings-based rates plus obstacles; D15 = section 5A, 4 beliefs each with dated counter-evidence and a T-flag falsifier.
- every "Must answer" item has its own heading with numbers + source + date → "Must answer 1" (table), "Must answer 2" (table + T1 answer + cause), "Must answer 3" → section 4. Not found items are stated: second post-Q3 broker DPS estimate, December MPC result, peers' NIM / coverage.
- DCA 10 / 15 / 20-year table, price grows with DPS / price flat, bad / mid / good → section 4.3 (a) and (b); config JSON block above parses as JSON (checked by script).
- section `## 0. Keep or cut` exists: verdict KEEP, names the F3 evidence (DPS not down in any fiscal year; T1 not lit).
- files written and closing-price date → job result; closing price 179.00 of 2026-12-11.
