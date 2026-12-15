# AMATA deep dive 2026-12-14 — "hold and keep buying this every month for 10–20 more years: still on the right track?"

- Created 2026-12-14 · job job-04-dd-amata (desk xd73) · Niwes dividend stock, main holding · average cost 26.30 (config.json `holdings.costs`)
- Reference price **24.50 baht = close of 2026-12-11** (fact sheet FS and yahoo Y agree; 2026-12-14 was still trading when this was written and is not used)
- Latest statements: **Q3/2026 (30 Sep 2026)**, published mid-Nov 2026 · latest complete fiscal year: FY2025 · FY2026 is not finished and is never compared with full years
- Starts from research/amata-deep-dive-2026-10-19.md (layout and question list); every number below was re-fetched or re-checked on 2026-12-14 unless the line says "carried from 2026-10-19, not re-opened" (section 10 lists what changed)
- Owner's plan (F4 F7 F8, roadmap/agreed-portfolio-framework.md): 4 dividend stocks + 5% cash, buying 1–2 times every month with uneven amounts regardless of price, for 10–20 years · the owner's 7–12% target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether it is reached · no buy / sell order (R6)
- Every Niwes reference = docs/niwes-principles.md (codes C/Q/P/F/H/X · T1–T6 · D1–D18). Niwes never spoke about AMATA or industrial estates; every judgement on AMATA here is ours, standing on his general rules only
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · "not found" written where no source gave the figure

## 0. Keep or cut

**Verdict: WATCH (unchanged from 2026-10-28) — the sell rule F3 is not triggered, so there is no ground to cut; the forward order book is too weak to upgrade to "keep".**

1. **F3 evidence (DPS down 2 years in a row + permanent cause): not met on either leg.** Full-year DPS rose five years running, FY2021–FY2025 (0.40 → 0.60 → 0.65 → 0.80 → 1.10; FS A1, IR, Y); the 2026 interim is 0.60 against 0.35 a year earlier (IR, Y); 9M/2026 EPS is 3.69 against 2.74 for all of FY2025 (IRH, Y). T1 clear, T4 and T6 clear on full-year data (FS).
2. **Why not "keep": new land sales fell for a second year.** Presale 2024 3,019 rai → 2025 1,234 rai → 9M/2026 605 rai = 22% of the 2,800-rai target (PRQ3, KS, KGI, PI); brokers now expect about 1,000 rai for the year (KS, KGI). Backlog 22.3 bn (Sep 2025) → 18.4 bn total / 16.4 bn Thailand (Sep 2026). Today's record profit is the transfer of 2024's sales at a record margin plus 478 million of disposal gains.
3. **What decides it next:** (a) Q4/2026 presale — whether the data-centre deals delayed by the new Thai data-centre rules are signed (results late Feb / early Mar 2027); (b) the FY2026 final dividend; (c) FY2027, which will be measured against a peak FY2026 — a lower FY2027 DPS would be the first down-year, to be judged temporary (cycle) or permanent (demand gone) under F3. The monthly DCA is governed by F4/F5 and is not stopped by a WATCH.

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/xd73/files/amata/AMATA_fs_cost2630_2026-12-14.md/AMATA_2026-12-14.md` (`fact_sheet.py AMATA --refresh --cost AMATA=26.30`) — A1–A12, flags · same content without cost column: `_desk/maxmahon/xd73/facts/AMATA_2026-12-14.md` | FY2025 · price close 2026-12-11 | 2026-12-14 |
| DCA | `_desk/maxmahon/xd73/files/amata/dca.py` — calls `fact_sheet.dca_yoc` (the fact sheet's own formula) to add year 20 and the "buy through the whole horizon" variant; years 5/10/15 reproduce FS A4 exactly | FY2025 base | 2026-12-14 |
| Y | yahoo via yfinance (`_desk/maxmahon/xd73/files/amata/probe.py` → `probe_out.txt`) — AMATA quarterly income / balance sheet / cash flow to Q3/2026, annual 2022–2025, closes to 2026-12-11, dividends; WHA, ROJNA, AMATAV | Q3/2026 (30 Sep 2026) | 2026-12-14 |
| IRH | investor.amata.com/en/financial-info/financial-highlights — revenue / net profit / EPS FY2022–FY2025 + 9M2026 | 9M2026 | 2026-12-14 |
| IR | investor.amata.com/en/shareholder-info/dividend-information — policy + payment rows 2024–2026 (re-fetched); rows before 2024 carried from the 2026-10-19 fetch | XD 26 Aug 2026 | 2026-12-14 |
| OR | 56-1 One Report 2025 (English) https://amata.listedcompany.com/misc/one-report/20260327-amata-one-report2025-en.pdf — re-downloaded; pages 6, 7, 155, 156, 230 re-read with pypdf (`orgrep.py`); other pages carried from 2026-10-19 | FY2025 | 2026-12-14 |
| PRQ3 | Company press release on Q3/2026, 2026-11-24, thaipr.net/en/manufacturing_en/3781741 — segment revenue and margins, one-offs, transfers, 9M presale by estate, backlog, land bank, cash | Q3 / 9M 2026 | 2026-12-14 |
| HV16 | hoonvision.com/hoonset/amata-21/ (2026-11-16) and mitihoon.com/2026/11/16/696816/ — SET filing summary Q3 / 9M 2026 | Q3 / 9M 2026 | 2026-12-14 |
| KRS | Krungsri Securities via hoonvision.com/hoonset/amata-22/ (2026-11-17) — normalized profit Q3 / 9M, FY2026 normalized forecast, backlog | Q3/2026 | 2026-12-14 |
| KGI | KGI Securities via hoonvision.com/hoonset/amata-25/ (2026-11-25) — 9M presale / transfers, customer mix, pipeline, forecasts 2026–27 | Q3/2026 | 2026-12-14 |
| KS | Kasikorn Securities via hoonvision.com/hoonset/amata-30/ (2026-12-11) — presale split, target, data-centre pipeline, backlog, Laos | Q3/2026 | 2026-12-14 |
| PI | Pi Securities note 2026-10-28 (PDF, api.prod.pi.financial/cms/assets/b5b16902-…; text via pypdf → `pi_note.txt`) — pre-results preview: Q3 presale 228 rai, pipeline, Vietnam backlog change, FY2026–27 forecasts incl. DPS, shareholders 27 Aug 2026, first trade date | pre-Q3 | 2026-12-14 |
| PFS | propfirmscan.com/news/amata-core-profit-forecast-cut-26-as-land-sales-lag (2026-10-28) — unnamed broker preview: Q3 presale split, core EPS 2026–28, yields | pre-Q3 | 2026-12-14 |
| AV | Amata VN press release 2026-11-19, thaipr.net/en/manufacturing_en/3780323 — AMATAV Q3 / 9M 2026 | Q3 / 9M 2026 | 2026-12-14 |
| IVX | InnovestX 2Q26 preview 2026-07-23 (innovestx.co.th/cafeinvest/th/articles/amata-hc-20260723) — 1H presale 378 rai, backlog 18.4 bn split, target split | Q2/2026 | 2026-12-14 |
| WS | Web-search result summaries only (pages not opened): BOI 9M/2026 (boi.go.th PR 191/2569, 2026-10-27; kaohooninternational.com/economics/593255) · Colliers Q3/2026 industrial-estate report · IEAT fiscal-2026 sales (nationthailand.com/business/economy/40074571) · data-centre rules (Bangkok Post "IEAT jittery over land sales after new data centre rules"; nationthailand.com/news/policy/40073331; lexbangkok.com) · Thailand–US trade (grantthornton.co.th tax-and-legal-update-12-2026; ebc.com) · InnovestX 1Q26 preview 2026-04-29 · UOB Kay Hian sector note | Q3/2026 | 2026-12-14 |
| OLD | research/amata-deep-dive-2026-10-19.md — used only where a line says "carried": pre-2021 EPS/DPS history (OR, DK, DK17, SC, PP), industry series 2022–2025 (KF, KR), hidden-asset figures (OR notes) | FY2025 | 2026-10-19 |

Not reached / not found this round: the Q3/2026 financial statements and MD&A as primary documents (no direct link found; SET API is blocked — figures taken from the company press release, the IR highlights page and yfinance, which agree) · segment note by country · company deck for 9M/2026 · SEC enforcement search not re-run (last search-level check 2026-10-19).

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% direction is not judged):**

1. **Profit is at a record, and it is mostly normal profit.** 9M/2026 attributable profit 4,239 million (+101%), EPS 3.69 (IRH, Y, PRQ3). Normalized 9M profit 3,680–3,890 million = EPS 3.20–3.38 after removing 478 million of subsidiary-disposal gains (KRS 3,680; Y "normalized income" 3,749; ours 3,891 keeping FX in). That alone exceeds FY2025 normal EPS 2.73.
2. **The driver is margin and price, not volume.** Transfers 9M 851 rai (−24%); land revenue 6,940 million (+19.7%); land gross margin 63.5% against 49.8% (PRQ3); average price 8.4 million baht per rai, +50% (KGI).
3. **New sales are weak for the second year.** Presale Q3 228 rai; 9M 605 rai (−39%) = 22% of the 2,800-rai target; brokers expect about 1,000 rai for 2026 (KS, KGI), below 2025's 1,234. Stated causes: new Thai data-centre rules (166 projects paused 4 Sep 2026, framework approved by cabinet 10 Nov 2026 — WS), China's outbound-investment controls, US politics (KS, KGI, PI).
4. **Backlog has stopped growing.** 22.3 bn (30 Sep 2025) → 18.4 bn (30 Jun 2026) → 18.43 bn total, 16.43 bn Thailand (Q3/2026, PRQ3); brokers quote 16.4 bn to be transferred Q4/2026–2028 (KRS, KS, KGI). At the 9M/2026 run-rate of land revenue that is 21–24 months.
5. **Cash: Q3 positive, nine months still negative after land spending.** OCF 9M 4,165 million; capex 5,406 → OCF − capex −1,241 (1H was −2,428; Q3 +1,187); dividends paid 1,552; net debt +2,405 since December (Y). Interest-bearing debt / parent equity 0.91 against WHA 1.36, ROJNA 0.74 (Y).
6. **Dividend:** interim 2026 0.60 (XD 26 Aug, paid 10 Sep 2026). FY2026 DPS is not announced; `guess:` 1.48–1.84 if the board pays its 40% floor (1.48 = 40% of the 9M EPS alone). FY2025 DPS 1.10 ÷ 24.50 = **4.5%** — still under Niwes's 5% (C1); on TTM payments (0.75 + 0.60) 5.5%.
7. **Price fell 24% since the last book** (32.25 on 2026-10-15 → 24.50 on 2026-12-11) while reported profit rose. Because of that, the C2 test now passes in the mid case (year-5 DPS 1.40 = 5.7% of 24.50); T2 on the 26.30 cost is unchanged at 6.8% (FS).
8. **Scenarios stay 0 / 5 / 9%** (earnings-based, FY2025 normal base). Since October the near term moved up (2026 normal EPS about 4.2–4.4 `guess:`) and the 2028+ order book moved down; the two do not justify a change before the full-year presale is known (section 4.1).

**Decisions left to Art + head:** (a) confirm 0 / 5 / 9% again or wait for FY2026; (b) how to read FY2027: it will be compared with a peak FY2026, so a lower DPS in FY2027 would be "down one year" by the F3 counter while normal EPS may still sit above FY2025 (section 2.9); (c) the T3 line "presale < 1,500 rai/yr → review" is now hit for the second year — this book is that review; the "permanent" marker (< 1,000 rai two years running) is not met because 2025 was 1,234.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year (FS A1 = set.or.th + yahoo, 2026-12-14 · IR rows 2024–2026 re-fetched 2026-12-14 · older IR / panphol rows carried from 2026-10-19)

Method: interim (XD Aug–Dec of year N) + final (XD Apr–May of N+1) = FY N. yahoo values before 2021 are adjusted ×0.9919 (0.4464 = 0.45).

| FY | DPS | YoY | Agreement | EPS attributable | Payout |
|---|---:|---:|---|---:|---:|
| 2008 | 0.30 | −45% | FS 0.2976 · IR (carried) | — | — |
| 2009 | 0.10 | −67% | FS 0.0992 · IR (carried) | — | — |
| 2010 | 0.30 | +200% | FS 0.2976 · IR (carried) | — | — |
| 2011 | 0.40 | +33% | FS 0.3968 · IR (carried) | 0.87 (carried, derived) | 46% |
| 2012 | 0.55 | +38% | FS 0.5456 · IR / PP (carried) | 1.35 (carried) | 41% |
| 2013 | 0.50 | −9% | FS 0.4960 · PP (carried) | 1.42 | 35% |
| 2014 | 0.70 | +40% | FS 0.6943 · PP (carried) | 2.08 | 34% |
| 2015 | 0.46 | −34% | FS 0.4562 · IR / PP (carried) | 1.14 (derived, D18) | 40% |
| 2016 | 0.45 | −2% | FS 0.4464 · PP (carried) | 1.12 | 40% |
| 2017 | 0.53 | +18% | FS 0.5257 · IR / PP (carried) | 1.32 | 40% |
| 2018 | 0.40 | −25% | FS 0.3967 · IR / PP (carried) | 0.96 | 42% |
| 2019 | 0.45 | +13% | FS 0.4464 · IR / PP (carried) | 1.63 | 28% |
| 2020 | 0.30 | −33% | FS 0.2992 · PP (carried; IR omits the interim) | 1.02 | 29% |
| 2021 | 0.40 | +33% | FS 0.4000 set.or.th · OR p.6 paid 344.99 M = 0.30 × 1,150 M (final) | 1.22 (OR p.6) | 33% |
| 2022 | 0.60 | +50% | FS · OR p.6 575.00 M | 2.04 (OR p.6, IRH) | 29% |
| 2023 | 0.65 | +8% | FS · OR 747.49 M · Y 0.40 + 0.25 | 1.64 (OR, IRH) | 40% |
| 2024 | 0.80 | +23% | FS · IR 0.25 (XD 26 Aug 24) + 0.55 (XD 27 Feb 25 per IR; yahoo ex-date 13 May 25) · OR 747.43 M | 2.15 (OR, IRH) | 37% |
| 2025 | **1.10** | +38% | FS · IR 0.35 (XD 26 Aug 25) + 0.75 (XD 5 May 26, paid 26 May 26) · Y · OR 1,034.92 M | 2.74 (OR, IRH) | 40% |
| 2026 interim | 0.60 | interim +71% vs 0.35 | IR: XD 26 Aug 2026, paid 10 Sep 2026, period 1 Jan–30 Jun 2026 · Y 0.60 · FS "FY2026 = 0.6 (incomplete)" | 9M 3.69 (IRH, PRQ3) | — |

Paid without a gap 25 years (2001–2025), up 5 years in a row to FY2025, 8 cuts of which 6 were ≥10%; back-to-back cuts twice: FY2008–09 and FY2015–16 (FS A1 / A2). Dividend CAGR (FS A3): 5y 29.7% (base FY2020 = COVID trough, not usable) · 10y 9.2% (base FY2015 trough) · 15y 9.1% (base FY2010 post-crisis) · 20y 2.7% (base FY2005, a normal year). The forward rates in section 4 are earnings-based, not these.

### 2.2 Revenue, profit, cash (million baht)

Net profit = attributable to owners of the parent. 2021–2025 from OR p.6–7 and IRH (re-read today); 2011–2020 carried from the 2026-10-19 book (company decks + cache, see D18). Note: FS A5 prints a different "net profit" for 2021 / 2022 / 2024 (1,962 / 3,163 / 2,483) — those cache values are above the attributable figures in OR and IRH (1,402 / 2,341 / 2,467) and are not used here.

| Period | Revenue | Net profit attrib. | EPS | OCF | capex | OCF − capex | Dividend paid | Notes · source |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2014 | 7,406 | 2,224 | 2.08 | 2,867 | 1,577 | 1,290 | ~747 | previous peak (FS A5; carried) |
| 2015 | 5,170 | 1,216 | 1.14 derived | 1,160 | 2,388 | −1,229 | ~491 | cache EPS 0.47 is a data error (D18) |
| 2018 | 4,354 | 1,018 | 0.96 | 1,871 | 3,017 | −1,146 | ~427 | DPS −25% |
| 2019 | 5,914 | 1,742 | 1.63 | 2,400 | 3,308 | −909 | ~480 | |
| 2020 | 4,202 | 1,103 | 1.02 | 1,137 | 3,766 | −2,629 | ~345 | DPS −33% |
| 2021 | 5,097 (5,842 total, OR p.7) | 1,402 | 1.22 | 2,395 | 1,410 | 986 | 345 | OR p.6–7 |
| 2022 | 6,502 (8,138 total, IRH) | 2,341 | 2.04 | 3,057 | 515 | 2,542 | 575 | Y · includes one-off gains ≈1.16 bn (broker note, carried — snippet level) |
| 2023 | 9,517 (9,785 total) | 1,885 | 1.64 | 8,609 | 1,481 | 7,129 | 747 | Y · IRH |
| 2024 | 14,724 (14,987 total) | 2,467 | 2.15 | 10,167 | 642 | 9,525 | 747 | Y · IRH |
| 2025 | 14,281 (14,524 total) | 3,149 | 2.74 | 8,735 | 903 | 7,832 | 1,035 | Y · IRH · OR p.6 · one-offs: +113 tax, −215 VN cost (OR p.155–156) |
| Q1/2026 | 3,945 | 1,379 | 1.20 | 1,574 | 213 | 1,361 | 0 | Y |
| Q2/2026 | 3,627 | 1,584 | 1.38 | 996 | 4,786 | −3,789 | 862 | Y · gain 366 (Long Thanh 2) |
| Q3/2026 | 3,648 (3,815 total, HV16) | 1,277 | 1.11 | 1,595 | 408 | 1,187 | 690 | Y · PRQ3 · gain 112 (Amata Township Long Thanh) + FX gain 23 |
| **9M/2026** | 11,219 (11,878 total, IRH) | **4,239** | **3.69** | 4,165 | 5,406 | **−1,241** | 1,552 | Y sums · IRH 4,238.85 / 3.69 · PRQ3 OCF 4.17 bn |
| 9M/2025 | 10,110 total (PRQ3) | 2,108 (PRQ3: 2.11 bn) | 1.83 | 6,471 (= 4,165 ÷ (1 − 35.6%), PRQ3) | — | — | — | comparison base |

Reading: 2015–2020 the group spent more on land than it generated for six years and cut the dividend in 2015, 2018 and 2020. 2023–2025 cash was abundant because customers prepaid. 2026 is a land-buying year again (Thai land bank 18,131 rai at 30 Sep 2025 → 21,043 rai at 30 Sep 2026, PRQ3) — nine months are negative after capex, although Q1 and Q3 were each positive. The Q2 cash-flow lines in yahoo move 2.7 bn between "purchase of PPE" and "purchase of investment properties" in opposite directions; the sum of all investing cash flow for 9M is −4,140 million (Y), so OCF + investing ≈ +25 million against 1,552 million of dividends — the dividend and part of the land were financed by new debt (issued 6,907, repaid 3,244; Y).

### 2.3 Recurring income vs land sales (PRQ3, HV16; FY from OR p.155)

| | FY2024 | FY2025 | 9M/2026 | Q3/2026 |
|---|---:|---:|---:|---:|
| Real estate (land) sales | 9,004 | 8,703 | 6,940 (+19.7%) | 2,248 (−23.3%) |
| Utilities | 4,779 | 4,545 | 3,485 (+3.7%) | 1,131 (+4.8%) |
| Rental | 940 | 1,034 | 794 (+2.7%) | 270 (−1.1%) |
| Recurring share of the three | 39% | 39% | 38% | 38% |
| Gross margin land / utilities / rental | 38.2% / 16.9% / 77.0% | 54.4% / 18.2% / 77.9% | 63.5% / 19.2% / 77.1% | 67.7% / 19.7% / 77.2% |
| Share of profit, associates + JV | — | — | 578 (−16.3%) | 189 (−13.9%) |

Recurring gross profit 9M/2026 ≈ 3,485 × 19.2% + 794 × 77.1% ≈ 1,281 million, against SG&A 1,237 + interest 351 + dividends paid 1,552 = 3,140 million (Y). **Recurring gross profit still does not cover opex + interest + dividend** — the dividend needs land transfers every year. Utilities grew again after falling 4.9% in 2025; Vietnam utility revenue in dong 1.46 → 1.50 trillion (PRQ3).

### 2.4 Debt vs peers (Y, balance sheets 30 Sep 2026)

| | AMATA 31 Dec 2025 | AMATA 30 Jun 2026 | AMATA 30 Sep 2026 | WHA 30 Sep 2026 | ROJNA 30 Sep 2026 |
|---|---:|---:|---:|---:|---:|
| Interest-bearing debt (incl. leases) | 20,401 | 23,285 | **24,406** | 52,351 | 15,682 |
| Net debt | 16,872 | 20,021 | 19,277 | 48,512 | 13,144 |
| Parent equity | 23,531 | 25,874 | 26,688 | 38,382 | 21,211 |
| Interest-bearing debt / parent equity | 0.87 | 0.90 | **0.91** | **1.36** | **0.74** |
| ÷ total equity incl. minorities (33,727) | 0.67 | 0.71 | 0.72 | — | — |
| Cash | 2,307 | 1,926 | 3,756 (+1,688 short-term investments) | 3,345 | 2,428 |
| Current debt | 5,636 | 8,216 | 8,720 | 18,584 | 3,151 |
| Total liabilities / parent equity | 1.67 | 1.61 | 1.59 | — | — |

FS A6: no ⛔ row; 2025 identity 39,233 + 23,531 + 6,891 minorities = 69,654 = total assets (Y). TRIS A- Stable (OR, carried). KGI quotes "net gearing 0.3x" — a different definition we could not reproduce (ours: net debt ÷ total equity = 0.57). Three definitions circulate; the peer comparison above uses one definition for all three companies.

### 2.5 Crisis years — paid? cut how much? recovered when? (FS A2, 2026-12-14)

| Episode | DPS before → low | Cut | Back to the old level | EPS path (carried) |
|---|---|---:|---|---|
| 2006 | 0.65 → 0.45 | −31% | 8 years | — |
| 2008–09 global crisis | 0.55 (2007) → 0.30 → 0.10 | −45%, then −67% | 0.55 again in FY2012 | — |
| 2011 flood | 0.30 → 0.40 | no cut | — | 0.87 |
| 2015 FDI slump | 0.70 → 0.46 → 0.45 | −34%, then −2% | 0.80 in FY2024 (9 years) | 2.08 → 1.14 |
| 2018 | 0.53 → 0.40 | −25% | 4 years | 1.32 → 0.96 |
| 2020 COVID | 0.45 → 0.30 | −33% | 2 years | 1.63 → 1.02 |
| 2023 EPS −20% | 0.60 → 0.65 | no cut (payout 29% → 40%) | — | 2.04 → 1.64 |
| 2025 presale −59% | 0.80 → 1.10 | no cut | — | 2.15 → 2.74 |
| 2026 presale −39% (9M) | interim 0.35 → 0.60 | no cut so far | — | 9M 1.83 → 3.69 |

Two consecutive cuts happened twice (FY2008–09, FY2015–16 — the second leg in 2016 was −2%); the company kept paying and recovered both times.

### 2.6 Must answer (1) — Q3/2026 presale, backlog, 9M profit and FCF against the October numbers

| Item | In the October book / 2026-10-28 verdict | Now (Q3 / 9M 2026) | Change | Source + date |
|---|---|---|---|---|
| Land presale (new sale agreements) | 1H/2026 377–378 rai = 13% of the 2,800 target | **Q3 228 rai** (Thailand 167, Vietnam 61) · **9M 605 rai** (Thailand 527, Vietnam 78; by estate: Amata City Rayong 324, Chonburi 129, Thai-Chinese Rayong 75, Vietnam 78) = 22% of 2,800 · −39% YoY | weak; Q3 below Q2 (271) | PI 2026-10-28, PFS 2026-10-28 (Q3 split) · PRQ3 2026-11-24 (9M by estate) · KS 2026-12-11 (527 / 78) · KGI 2026-11-25 (−40%) |
| Presale by year | 2024 3,019 · 2025 1,234 | 2026 expected ≈1,000 (KS, KGI) · company "at least 900" unofficially (KS) · Q4 expected ≈300 (KGI) | second weak year | OR p.6 (2025 by estate: Chonburi 683, Rayong 282, Thai-Chinese 117) · KS · KGI |
| 2026 target | 2,800 rai | KS: official 2,800 kept at the results briefing, unofficial floor 900 · KGI: "cut to about 900 from 2,500" — **the two brokers disagree on whether the official target changed** | — | KS 2026-12-11 · KGI 2026-11-25 |
| Land transfers | 1H 594 rai | Q3 258 rai (Thailand 197, Vietnam 61) · 9M 851 rai (Thailand 773, Vietnam 78) vs 1,127 in 9M/2025 (−24%) | — | HV16 2026-11-16 · PRQ3 |
| Backlog | 22,307 M (30 Sep 2025) → ≈18,400 M (30 Jun 2026: Thailand 16,900 + Vietnam 1,500) | **18.43 bn total, of which Thailand 16.43 bn** (press release, no date printed — read as 30 Sep 2026; Vietnam ≈2.0 bn by subtraction) · brokers: 16.4 bn at end-Q3, peak 25 bn in Q2/2025 | flat vs June in total; Thailand −0.5 bn | PRQ3 · KS · KGI · KRS · IVX 2026-07-23 |
| Backlog note | — | Pi (pre-results): a Vietnam commercial plot was handed back, removing >1,800 M from backlog and adding 18 ha of sellable land worth ≈1,500 M — does not reconcile with the Vietnam ≈2.0 bn above; **not reconciled** | — | PI 2026-10-28 |
| Net profit | 1H 2,962 M, EPS 2.58 | Q3 1,277 M (+12.2%) · **9M 4,239 M (+101.1%), EPS 3.69** | 9M already 135% of FY2025 | IRH · PRQ3 · Y |
| Normalized profit | 1H ≈2,541 M (Pi) | Q3 1,140 M (−1% YoY) · 9M 3,680 M (+64%) (KRS) · Y normalized 9M 3,749 M · ours 3,891 M (reported − 478 × 72.84%, FX left in) | — | KRS 2026-11-17 · Y |
| One-offs 9M | 366 M gain (Q2) | 478 M disposal gains (366 Long Thanh 2 + 112 Amata Township Long Thanh) · net FX gain 78 M (loss 143 M a year ago) | — | PRQ3 |
| OCF − capex | 1H −2,428 M | Q3 +1,187 M · **9M −1,241 M** · OCF 9M 4,165 M (−35.6%) | improved, still negative | Y · PRQ3 |
| Net debt | 20,021 M (30 Jun) | 19,277 M (30 Sep) · +2,405 M since 31 Dec 2025 | — | Y |
| Thai land bank | 18,131 rai, 1,965 ready (30 Sep 2025) | 21,043 rai: 2,128 ready for sale, 18,100 awaiting development, 815 commercial | +2,912 rai in a year | PRQ3 |
| Price | 28.75 (close 2026-10-27) | 24.50 (close 2026-12-11) | −15% | FS · Y |

Trap found again: the English press release says "land pre-sales moderated to 258 rai (197 Thailand, 61 Vietnam) from 677" — the Thai filing summary (HV16) and three brokers give 258 rai as **transfers**; presale for Q3 was 228 rai. Same mix-up as the 594 / 378 pair in the earlier books.

### 2.7 Must answer (2a) — land sales to data centres

| Question | Answer | Source + date |
|---|---|---|
| Rai sold to data centres in 2026, company figure | **Not found** — looked in: Q3 press release (mentions "AI-related industries" only), SET filing summaries, KS / KGI / KRS / PI notes, web search | PRQ3 · searches 2026-12-14 |
| Share of customers | 9M/2026 customer mix by sector: electronics and electrical 65% · **data centre 20%** · steel and materials 8% · automotive 7%; over 77% of customers from China. The note does not say whether the base is presale or transfers. `guess:` if the base is the 605-rai presale, 20% ≈ 120 rai | KGI 2026-11-25 |
| Q1/2026 | presale 106 rai, including two data-centre clients at Amata City Chonburi | WS (InnovestX 2026-04-29, summary only) |
| Earlier named buyers | Q4/2025: NTT Global Data Centers BKK5 and THA Asset Co 1 | WS (summary only, not opened) |
| Pipeline | Late Oct: 800–900 rai expected to sign, of which 200–300 rai data centres, delayed while "waiting for clarity on government policy" (PI). Dec: "over 1,000 rai of potential data-centre land under negotiation", no US investors in the high-potential group, bookings expected in Q4/2026 (KS). KGI: 800–900 rai under negotiation in Thailand | PI 2026-10-28 · KS 2026-12-11 · KGI 2026-11-25 |
| Why delayed | Thai data-centre committee paused 166 projects on 4 Sep 2026; cabinet approved a tiered framework on 10 Nov 2026 (≥20 MW must sit inside industrial estates; permits / BOI approval before 14 Aug 2026 are grandfathered); IEAT said the rules could weigh on next year's land sales | WS (Bangkok Post, The Nation, law-firm notes — summaries only) |

Reading (`person`): the rule that large data centres must be inside industrial estates is a demand channel for AMATA in the long run and a signing delay now; neither effect is in the numbers yet. The 2026 presale shortfall is concentrated in exactly this group.

### 2.8 Must answer (2b) — profit split by country (Thailand / Vietnam)

**Company-published profit by country: not found** (looked in: Q3 press release, IR highlights, broker notes, web search; the segment note of the Q3 statements was not reachable). What can be derived from two published sources:

| 9M/2026 | Total | Thailand (+ others) | Vietnam | Vietnam share | Source |
|---|---:|---:|---:|---:|---|
| Net profit attributable to AMATA | 4,239 | ≈3,825 | ≈414 = AMATAV attributable 568.71 × 72.84% | **≈10%** | AV 2026-11-19 (568.71 M, EPS 0.534) · Y AMATAV quarterly sum 568.7 ✓ · stake 72.84% (OR p.47, carried) — derived, ours |
| of which disposal gains | 478 (AMATA's figure) | 0 | 482 at AMATAV level (both disposals are Vietnamese subsidiaries) | 100% | PRQ3 · AV |
| Attributable profit excluding the gains | ≈3,891 | ≈3,825 | `guess:` ≈65 = (568.71 − 482) × 72.84%, if the whole gain is attributable to AMATAV owners | ≈2% | derived |
| Land transfers (rai) | 851 | 773 | 78 (12.49 ha) | 9% | PRQ3 · AV |
| Land presale (rai) | 605 | 527 | 78 | 13% | KS · PRQ3 |
| Backlog (bn) | 18.43 | 16.43 | ≈2.0 by subtraction | 11% | PRQ3 |
| AMATAV revenue | 3,016 (+12%) of group 11,878 | — | utilities 1,856 · land 592 | 25% of group revenue | AV |

Reading: Vietnam is about a quarter of revenue (mostly low-margin utilities) and about a tenth of 9M/2026 profit, and nearly all of that tenth is the two one-time disposals. The recurring profit engine is Thai land. Laos: no sales yet; first sales planned for January 2027, delayed (KS). KGI expects a further ≈350 million gain from selling Amata City Long Thanh JSC 1 in late 2026 or 2027; KS says ≈320 million and that it may fall in Q4/2026 — both would again be one-offs.

### 2.9 Must answer (3) — interim 2026 DPS and expected FY2026 DPS

| Item | Figure | Source + date |
|---|---|---|
| Interim 2026 | **0.60 baht** · XD 26 Aug 2026 · paid 10 Sep 2026 · period 1 Jan–30 Jun 2026 (0.35 a year earlier, +71%) = 23% of 1H EPS 2.58 | IR 2026-12-14 · Y |
| Announced final / FY2026 total | **not announced** — the board normally proposes the final with the FY results (late Feb / early Mar) | IR (nothing newer than the interim listed) |
| Policy | not less than 40% of consolidated net profit after tax and reserves (board 28 Feb 2024); actual DPS/EPS 40% / 37% / 40% in FY2023–25 | IR · section 2.1 |
| `guess:` floor arithmetic | 40% × 9M EPS 3.69 = **1.48** even if Q4 earned nothing | ours |
| `guess:` if Q4/2026 ≈ Q4/2025 (1,041 M; KRS expects Q4 normalized "flat YoY") | FY EPS ≈4.59 → 40% = **1.84** · 37% = 1.70 | Y · KRS · ours |
| `guess:` if FY profit just over 5 bn (KS: "could exceed 5 bn, a record") | EPS ≈4.35 → 40% = 1.74 | KS · ours |
| Broker figures | Pi 1.27 for 2026E and 1.31 for 2027E — written before the results on EPS 3.17, already overtaken by the 9M EPS · PFS yield 2026E 5.8% at 28.75 ≈1.67, 2027E 4.8% ≈1.38 · KS "about 6%", KGI "about 5.4%" (year and price base not stated) | PI · PFS · KS · KGI |
| Range used in this book | FY2026 DPS `guess:` **1.48–1.84** → final 0.88–1.24 on top of the 0.60 · = 6.0–7.5% of 24.50 · 5.6–7.0% of the 26.30 cost | ours |

Two consequences (`person`): (1) T1 for FY2026 is almost certainly "up" (it would take a final below 0.50 to fall under 1.10). (2) FY2026 will be a **peak base** — record margin, 478 million of gains, 2024's sales being transferred. Brokers already show lower 2027 figures (Pi DPS 1.31; PFS core EPS 3.79 → 3.48 → 3.36 for 2026–28). A lower FY2027 dividend would therefore count as "down one year" on the F3 counter without saying anything about permanence; it should be read against normal EPS (FY2025 2.73), not against FY2026. FY2026 is not used as a growth base anywhere in this book.

---

## 3. D1–D18 one by one

Labels: `number` / `person` / `number+person` · confidence high = 2+ sources agree.

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **No: 4.5%** (FY2025 DPS 1.10 ÷ 24.50) · 3-year average DPS 0.85 → 3.5% · TTM payments 1.35 → 5.5% · **Paid from normal profit: yes.** FY2025 reported EPS 2.74 (3,148.66 M ÷ 1,150 M shares) → **normal EPS FY2025 = 2.73**. Removed: (+) 113 M income tax on a related-party sale of subsidiary shares, called "a non-recurring item" by the company — the gain itself is not in consolidated profit, so the tax is added back (OR p.156) · (−) 215 M one-time cut in Vietnam land development cost after the government took over a six-lane road — a cost reversal that will not repeat; taken after 20% tax and the 72.84% parent share ≈ −125 M (our estimate) (OR p.155) · left in: FX loss 131 M (OR p.230) — a USD-funded group has FX every year · result 3,137 M ÷ 1,150 = 2.727 · payout on normal EPS 40% · no loss year in 10 years (FS LOSS flag) · jump years in A5: 2022 (reported 2.04 incl. ≈1.16 bn one-offs → normal ≈1.02, broker note carried, snippet level) and 2015 (data error, D18) | FS A10, A12 · OR p.6, 155, 156, 230 re-read 2026-12-14 · IRH | number+person | high |
| D2 year-5 dividend ≥5% of today's price? | **Mid case: yes at today's price — 1.40 baht = 5.7% of 24.50** (the C2 flag turned from ⛔ at 32.25 to ✅ only because the price fell 24%; the dividend path is unchanged). Earnings-based rates 0 / 5 / 9% on the FY2025 base, payout held at the 40% floor → FY2030 DPS **1.10 / 1.40 / 1.69** = 4.5% / 5.7% / 6.9% of 24.50 and 4.2% / 5.3% / 6.4% of the 26.30 cost · growth needed for 5% of 24.50 in year 5: 2.2%/yr · for 5% of 26.30: 3.6%/yr · Confidence rests on: land bank 21,043 rai in the EEC (PRQ3), land price +50% and margin 63.5% (KGI, PRQ3), 9M normal EPS 3.2–3.4 already above the base, large data centres now required to locate inside estates (WS) · **Obstacles:** presale down two years (1,234 → ≈1,000), backlog flat-to-down, only 2,128 rai ready for sale, data-centre approvals paused, China ODI controls, US tariff 12.5% and the trade agreement still unsigned (WS), nine-month cash negative after land purchases | FS A4 + flags · DCA · PRQ3 · KS · KGI | number+person | medium |
| D3 (yield under 5%) rising dividends? can profit carry it to 5% in 5 years? | DPS up 5 years running, interim 2026 up again · part of the rise is payout widening, which cannot repeat: FY2022 payout 29.4% → FY2025 40.1%; of the 0.50 increase (0.60 → 1.10), 0.21–0.28 came from EPS growth and 0.22–0.29 from the payout move (range = which factor is applied first) · profit needs only 2.2%/yr from the FY2025 base to reach 5% of 24.50 — below the mid case and below the peak-to-peak history of 2.5% | FS A1, A12 · ours | number+person | medium |
| D4 if business dips, can the dividend hold? | EPS can fall **59.7%** before payout hits 100% (FS A5 tail) · worst real EPS drops: 2015 −45%, 2020 −37%, 2018 −28% — all inside that room, **yet the dividend was cut each time**: the board pays a ratio, it does not defend a level · year-end 2025 cash covers 2.2 years of the FY2025 dividend at zero profit (FS) · recurring gross profit 1,281 M (9M) < opex + interest + dividend 3,140 M (section 2.3) · a fall from the FY2026 peak to the FY2025 level would itself be a −35 to −40% EPS move | FS A5, A2 · Y · PRQ3 | number+person | high |
| D5 revenue / profit / dividend streaks, where they broke, why | Revenue: up 10 of 15 years, broke in 2025 (−3%, volume) and total revenue Q3/2026 −12.1% · reported EPS: up 2024, 2025 and 9M/2026; last break 2023 (−20%: fewer Chonburi transfers) — FS prints "3 years, break 2022" because it now uses the normal-EPS entries for 2022–25 · dividend up 5 years · breaks 2015 / 2018 / 2020 were FDI and transfer troughs lasting 2–9 years · all temporary so far, none structural | FS A5, A1 · IRH · PRQ3 | number+person | high |
| D6 how old, how big | Founded 6 Mar 1989 (OR p.4, 38 — carried) · listed SET 1997; first trade date 14 Jul 1997 (PI key statistics — second source) → 37 years old, 29 listed · dividends 25 years without a gap (FS A1) · market cap 28,175 M at 24.50 (1,150 M shares, Y) vs WHA 65,168 M (4.36) and ROJNA 11,113 M (5.50) · written to manual_facts | OR · PI · FS · Y | number | high |
| D7 does management look after shareholders? | Policy: "not less than 40 percent of net profits … consolidated … after deducting taxes and … reserves" (board 28 Feb 2024; full text in manual_facts) · paid vs policy: DPS/EPS 2019–22 = 28 / 29 / 33 / 29% under the older wording, 2023–25 = 40 / 37 / 40% · dividend raised in 2023 and 2025 while sales fell; interim 2026 raised 71% · founder Vikrom Kromadit holds 26.23% (27 Aug 2026, PI) and is Chairman and Acting CEO (OR p.12, 14 — carried; no change found) · related-party sale of subsidiary shares in 2025: gain kept out of consolidated profit, tax of 113 M in it (OR p.156) · 2026: two Vietnamese subsidiaries sold for 478 M of gains and a third sale flagged (PRQ3, KGI, KS) — counterparties not checked this round · SEC enforcement search not re-run (last: 2026-10-19, search level, nothing found) · deals that hurt minorities: none found in the sources opened | IR 2026-12-14 · PI · OR · PRQ3 | person | medium |
| D8a is the industry declining? (industry numbers) | **Cyclical, not declining; 2026 industry volume is up while AMATA's own sales are down.** Serviced industrial land sold / leased: 2022 ≈4,456 rai · 2023 8,867 · 2024 12,340 record (Knight Frank basis, carried) · 2025 6,531 rai, −18% (IEAT basis, Krungsri Research, carried) · IEAT fiscal 2026: 1,172.8 ha ≈7,330 rai, +8.1% from 1,084.5 ha (WS, The Nation) · Colliers Q3/2026: 2,509 rai sold / leased in the quarter, +67.3% YoY (WS) · listed developers' transfers 1H/2026 1,081 rai vs 1,614, −33% (WS, UOB Kay Hian) · BOI applications 9M/2026 1.71 trillion baht, +28%; foreign 1.55 trillion, +62%; digital 1.17 trillion in 139 projects (WS, BOI PR 191/2569, 2026-10-27) · AMATA: presale 9M −39%, total revenue Q3 −12% — it is losing share of new sales this year (605 rai in 9 months against one quarter of 2,509 rai for the market; bases differ) | OLD (KF, KR) · WS 2026-12-14 · PRQ3 | person | medium (2026 figures are search summaries, not opened pages) |
| D8b what disrupts it easily, already happening? | Data-centre regulation: 166 projects paused 4 Sep 2026, framework 10 Nov 2026 — **happening**, delays signings; long-run it pushes ≥20 MW projects into estates · China outbound-investment controls: >77% of AMATA's customers are Chinese (KGI) — **happening**, single-country dependence · US tariff: the 19% rate is gone; 12.5% Section 301 duty since 24 Jul 2026; joint statement of "substantial conclusion" 17 Nov 2026, agreement not signed, final rate open (WS) — **happening**, unresolved · power and gas: MEA delaying new data-centre connections (WS); higher gas cost at the power associates, share of profit −16% (PRQ3) — happening · flood: utility-fee discounts to customers in Q4/2026 (PI) — one-off · competing FDI destinations, OECD minimum tax, scarce large EEC plots — carried from the October book, no new data | KS · KGI · PI · PRQ3 · WS | person | medium |
| D9 market leader? why can't rivals catch up? | No. 2 in Thailand by market value (WHA 2.3× AMATA) · share of national sales 2025 ≈19% (1,234 ÷ 6,531, bases differ — carried) and clearly lower in 2026 · moat = 21,043 rai of Thai land bank in Chonburi / Rayong bought over decades (PRQ3), land margin 63–68%, utilities sold to its own estates, 72.84% of a listed Vietnam platform · not a Niwes Q2 monopoly; WHA competes for the same data-centre and electronics buyers | PRQ3 · Y · OLD | person | medium |
| D10 cash ample? | **Adequate, not ample.** Cash 3,756 + short-term investments 1,688 = 5,444 M against current debt 8,720 M (30 Sep 2026, Y) · OCF − capex 2023–25 = 24,486 M against dividends 2,529 M = 9.7× · **9M/2026 −1,241 M** against 1,552 M of dividends; OCF + all investing ≈ +25 M; net new borrowing 3,663 M (Y) · FS T4 clear (it reads full years: 2024 9,228 vs 747; 2025 7,690 vs 1,035) | Y · FS A7 | number | high |
| D11 low debt vs industry? | Interest-bearing debt / parent equity 0.91 (Q3/2026), up from 0.87 at year-end, vs WHA 1.36 and ROJNA 0.74 (Y) · total liabilities / equity 1.19 → 1.56 → 1.68 → 1.67 (2022–25, FS A6) — T6 not flagged, no ⛔ row · between its two peers, drifting up while it buys land | Y · FS A6 | number | high |
| D12 crises 2008 / 2020: paid? cut? recovered? | Paid every year · 2008–09 cut 45% then 67%, back to the 2007 level in FY2012 · 2020 cut 33%, back in 2 years · 2011 flood no cut · section 2.5 | FS A2 | number | high |
| D13 hidden assets? | Investment properties: book 7,110 M vs fair value 12,666 M at 31 Dec 2025 (OR notes, carried — not re-opened) → ≈5.6 bn pre-tax ≈4.8 baht/share · raw land 18,100 rai carried at cost inside inventory 23,833 M (Y, 30 Sep 2026) while AMATA's own selling price for developed land is 8.4 M/rai (KGI) — the gap is large but development cost, timing and tax are unknown: `guess:` sizeable, not quantified · AMATAV: 72.84% is worth 1,553 M in the market (2.00 × 1,065.9 M shares, 2026-12-11) vs its share of AMATAV equity 4,537 M (Y) — the market prices the Vietnam arm at 0.34× book, the opposite of hidden value | OR · Y · KGI | number+person | low |
| D14 is today's price reasonable? | PE on FY2025 EPS 9.0 (FS; under 10 — P3, weak evidence) · PE on TTM EPS 4.59 = 5.3 (FS SETSMART 5.3; ours Q4/25 1,041 + 9M 4,239) — flattered by peak transfers and 478 M of gains; on normalized TTM ≈4.1 → 6.0 · PBV 1.06 on BVPS 23.21 (30 Sep 2026) / 1.24 on FY2025 BVPS (FS) — lower third of its own 0.84–2.23 range · yield 4.5%, FS label **"cheap vs itself"** (90th percentile of its own year-end yields 2016–25, range 1.8–6.6%) — that history is 1.8–2.8% in 2017–24, so "cheap vs itself" is not the same as passing the 5% rule · 52-week intraday 14.70–34.50 → 49% of the range · a further 20–30% drop = 17.2–19.6 baht (FY2025 yield 5.6–6.4%) · Niwes's 6–8% for property stocks (P6) is not met on FY2025 DPS; it would be met on the guessed FY2026 DPS (6.0–7.5%) for one year | FS A10 · Y | number+person | high |
| D15 what do we want to believe? | Table in section 5A (5 beliefs, each with counter-evidence + falsifier tied to a T flag) | — | person | — |
| D16 "wrong-track" flags for this stock | Section 6: T1–T6 for an industrial-estate developer, each mapped to a D15 belief · today: T1 ✅ · **T2 ⛔ (6.8% < 7% at 5% growth on the 26.30 cost — our threshold, the owner's direction)** · C2 ✅ (5.7%) · **T3 review trigger hit (presale < 1,500 rai, second year)** · T4 ✅ on full years, 9M negative · T5 watch · T6 ✅ | FS flags · section 6 | number+person | — |
| D17 good enough to add? what concentration grows? | Already the main holding (35% in the old F1 frame; the new 4-stock weights are not set in the job brief) · it is the only cyclical-property name next to two banks (BBL, TCAP) and one stock still to be chosen · its record is a dividend cut of 25–35% about once every 4–5 years, repaid within 2–9 years (section 2.5) · Art does not use the 5-stock / 5-industry rule (2026-10-19) — reported as fact, no weight proposed | section 8 | person | — |
| D18 (AMATA) lumpy land revenue; is the FY2015 EPS −77% real? | **Data error, not a real −77%** — still in the cache today: FS A5 prints FY2015 EPS 0.47, "worst EPS year 2015 (−77.2%)" and a 10-year EPS CAGR of 19.1% · 0.47 × 1,067 M shares = 505 M, but the same cache row gives net profit 1,216 M (= 1.14/share); the cache EPS is also inconsistent in 2011 (0.45 with profit 932 M) · real FY2015 drop = −45% in profit on revenue −30% · the primary FY2015 statement was not reached in October and was not retried — label "derived" · consequence: the 19.1% window is not used; corrected windows are in section 4.1 · lumpy revenue: land = 62% of 9M/2026 revenue of the three segments; D5 / D8 / D12 answered with that in mind | FS A3, A5 (2026-12-14) · OLD | number+person | high (that it is an error) · medium (exact value) |

---

## 4. Dividend vs cost — facts only (the 7–12% direction is not judged)

### 4.1 Must answer (4a) — earnings-based growth scenarios, re-checked (ours, not Niwes; for Art to confirm → `holdings.growth_scenarios`)

Rule (docs/deep-dive.md): forward growth = normal EPS growth, payout held at the 40% policy floor; dividend growth from payout widening does not count; abnormal base years are not used.

| Window (reported attributable EPS, section 2.1) | Base → FY2025 | CAGR | Is the base year normal? |
|---|---|---:|---|
| FY2014 → FY2025 (11 y) | 2.08 → 2.74 | **2.5%** | peak of the previous cycle — peak to (near-)peak |
| FY2015 → FY2025 (10 y) | 1.14 → 2.74 | 9.2% | trough (revenue −30%) — flatters |
| FY2016 → FY2025 (9 y) | 1.12 → 2.74 | 10.4% | trough |
| FY2019 → FY2025 (6 y) | 1.63 → 2.74 | 9.0% | normal year |
| FY2021 → FY2025 (4 y) | 1.22 → 2.74 | 22.4% | COVID-trough base — not usable |
| FS as printed, 10 y / 5 y | 0.47 → 2.73 / — | 19.1% / 21.8% | **data error** (D18) / COVID base — not used |
| Normal EPS FY2023 → FY2025 (2 y) | 1.59 → 2.73 | 31% | two-year window inside an up-cycle — not usable |
| FY2025 → 9M/2026 | 2.74 → 3.69 in nine months | — | FY2026 incomplete and a peak (478 M gains, margin 63.5%) — **not a base** |

What changed since October, and why the rates stay:

| Evidence since 2026-10-19 | Direction |
|---|---|
| 9M/2026 normal EPS 3.20–3.38; FY2026 normal `guess:` 4.2–4.4 — far above the 2.73 base; land price +50%, margin 63.5% | up (near term) |
| Broker core EPS path after the peak: 3.79 (2026E) → 3.48 (2027E) → 3.36 (2028E) (PFS) — falling, but every year above 2.73 | up vs base, down vs peak |
| Presale 2026 ≈1,000 rai after 1,234 in 2025 — two years below the 1,500-rai level the old mid case assumed ("≈2,000 rai/yr average") | down (2028 onward) |
| Backlog 22.3 → 18.4 bn; land bank +2,912 rai financed with debt | down / neutral |

| Case | EPS growth | Why this number | What has to be true |
|---|---:|---|---|
| Bad | **0%** | Peak-to-peak history is 2.5%; presale stays near 1,000 rai, the backlog is used up by 2028, margins normalize → normal EPS returns to about the FY2025 level and the dividend stays at 1.10 | presale ≤1,200 rai/yr for years, data-centre demand goes elsewhere, land margin back toward 45–50% |
| Mid | **5%** | Between 2.5% (peak-to-peak) and 9–10% (trough-based); today's price and margin level holds in part, volume recovers to ≈1,500–2,000 rai | data-centre and electronics deals delayed in 2026 are signed in 2027, raw land is developed on time, debt/equity stays under 1.0 |
| Good | **9%** | Trough-based history 9–10%, under our 10% ceiling; price gains stick, Laos and Vietnam add volume | presale ≥2,500 rai/yr for several years, no tariff or regulatory shock |

`person`: with presale this low the mid case now leans on price and margin rather than on volume; if FY2026 presale ends under 1,000 rai and Q4 brings no data-centre signing, the honest next step is mid 3–4%, not a higher good case. That decision belongs to the next book, with the full-year numbers.

### 4.2 Lump held — cost 26.30 (FS A4; yield = DPS of that year ÷ cost; year 20 from DCA script)

| Case | g | Year 5 (FY2030) DPS | @26.30 cost | @24.50 today | @19.60 (−20%) | Year 10 DPS | @26.30 | @24.50 | Year 15 DPS | @26.30 | Year 20 DPS | @26.30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad | 0% | 1.100 | 4.2% | 4.5% | 5.6% | 1.100 | 4.2% | 4.5% | 1.100 | 4.2% | 1.100 | 4.2% |
| Mid | 5% | 1.404 | 5.3% | 5.7% | 7.2% | 1.792 | 6.8% | 7.3% | 2.287 | 8.7% | 2.919 | 11.1% |
| Good | 9% | 1.692 | 6.4% | 6.9% | 8.6% | 2.604 | 9.9% | 10.6% | 4.007 | 15.2% | 6.165 | 23.4% |

Growth needed for the dividend to equal 7% / 12% of cost (FS): at 26.30 — year 5: 10.8% / 23.5% · year 10: 5.3% / 11.1% · year 15: 3.5% / 7.3% · at 24.50 — year 10: 4.5% / 10.3% · year 15: 3.0% / 6.8%. Per 1,000 shares: FY2025 dividend 1,100 baht; mid case year 10 1,792 baht; cost 26,300 baht.

### 4.3 Must answer (4b) — monthly DCA, 10 / 15 / 20 years (base DPS 1.10, first purchase price 24.50 = yield 4.49%)

Yield = dividend received in year N ÷ all money put in up to then. Equal money every month (the owner's amounts are uneven — the equal-money rule is the fact sheet's fixed convention, not a forecast). Two price paths: (a) price grows with DPS → every purchase is made at today's 4.5% yield; (b) price flat at 24.50 → later purchases are made at higher yields.

**A. Buy for 10 years, then hold (fact-sheet convention; years 10 and 15 = FS A4, year 20 = same formula)**

| Case | g | Year 10: price grows with DPS / price flat | Year 15 | Year 20 |
|---|---:|---|---|---|
| Bad | 0% | 4.5% / 4.5% | 4.5% / 4.5% | 4.5% / 4.5% |
| Mid | 5% | 5.8% / 7.3% | 7.4% / 9.3% | 9.4% / 11.9% |
| Good | 9% | 7.1% / 10.6% | 11.0% / 16.4% | 16.9% / 25.2% |

**B. Keep buying every month through the whole horizon (the owner's "10–20 years" plan, F4)**

| Case | g | Year 10: price grows with DPS / price flat | Year 15 | Year 20 |
|---|---:|---|---|---|
| Bad | 0% | 4.5% / 4.5% | 4.5% / 4.5% | 4.5% / 4.5% |
| Mid | 5% | 5.8% / 7.3% | 6.6% / 9.3% | 7.6% / 11.9% |
| Good | 9% | 7.1% / 10.6% | 9.2% / 16.4% | 12.0% / 25.2% |

Year 5 for reference (FS): bad 4.5% / 4.5% · mid 5.1% / 5.7% · good 5.6% / 6.9%. Average purchase yield needed for the year-10 dividend to equal 7% / 12% of the money invested (FS): bad 7.00% / 12.00% · mid 4.30% / 7.37% · good 2.96% / 5.07% — today's purchase yield is 4.49%.

How to read it: under "price flat" all money earns the same DPS on a 24.50 cost, so the figure equals the lump at 24.50. Under "price grows with DPS" the average cost rises every year, which is why table B grows more slowly than table A. The real path will lie between the two columns, and AMATA's price has ranged 14.70–34.50 inside the last 52 weeks alone.

### 4.4 Numbers still unknown that would move the answer
- FY2026 presale and year-end backlog (late Feb / early Mar 2027) — decides whether 2028 is a "bad" or a "mid" year
- FY2026 final dividend and the payout ratio the board applies to a peak year (40% of everything, or lower with the "may vary" clause)
- Whether the Long Thanh JSC 1 disposal (≈320–350 M) lands in Q4/2026
- Rai actually sold to data centres, and the Q3 segment note by country — not found this round
- FY2015 primary EPS (annual report 2015 never reached)

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (all odds = `guess:`; "temporary" = dividend back within ≤3 years as AMATA has done; "permanent" = X1)

| # | Cause | 5-yr odds | Damage to DPS | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | Transfer cliff 2028: presale 1,234 rai (2025) and ≈1,000 rai (2026) feed 2027–28 transfers; backlog 16.4–18.4 bn covers Q4/2026–2028 (KRS) | guess: high (55%) | DPS down 20–40% from the FY2026 peak for 1–2 years (as 2015 / 2018 / 2020) | temporary if presale recovers in 2027 | PRQ3 · KS · KGI |
| 2 | Data-centre regulation and power: approvals paused Sep 2026, framework Nov 2026, grid connections delayed; the 2026 shortfall sits in this customer group | guess: 40% that signings slip beyond 2027 | lengthens #1 from 1 year to 2–3 | temporary; could flip to a tailwind (≥20 MW must be in estates) | WS · PI · KS |
| 3 | China concentration: >77% of customers Chinese; outbound-investment controls already cited as a reason for delay | guess: 30% | presale stays ≈1,000 rai for years → bad case | risk of permanent | KGI · KS |
| 4 | Land-buying cycle squeezes cash: land bank +2,912 rai in a year, OCF − capex 9M −1,241 M, net debt +2.4 bn, current debt 8.7 bn | guess: 35% | board holds or trims the payout ratio under the "may vary" clause | temporary | Y · PRQ3 |
| 5 | US tariff outcome worse than peers (12.5% now, agreement unsigned) and FDI wait-and-see | guess: 25% | turns #1 into a longer trough | risk of permanent if structural | WS |
| 6 | Power and utilities: gas cost at associates (share of profit −16%), flood discounts in Q4/2026, Vietnam utility volumes | guess: 30% | recurring floor erodes 5–10% | temporary | PRQ3 · PI |
| 7 | Governance / key person: founder is Chairman and Acting CEO; related-party sale in 2025; three Vietnamese subsidiaries sold or for sale in 2026–27 | guess: 15% | price more than dividend | — | OR · PRQ3 · KGI |
| 8 | New raw land bought at today's prices earns lower margins than the 63–68% on old land | guess: slow, 10–15 y | margin drift down | permanent, gradual | PRQ3 |

Normal cycle vs wrong track (D18 restated): normal = DPS cut 25–35% for one year with EPS still positive, backlog above 12 months of land revenue, recurring revenue still growing → Niwes "temporary, do nothing" (H2) · wrong track = DPS down two years running or >50%, presale <1,000 rai two years running, recurring revenue falling, net debt rising at the same time → X1 / F3 review. A lower FY2027 dividend caused by #1 alone would be the normal cycle.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "The record 2026 profit (9M EPS 3.69) shows the business has moved to a higher level for good" | It is 2024's sales being transferred: presale 3,019 (2024) → 1,234 (2025) → 605 in 9M/2026, −39% (PRQ3 2026-11-24; KS 2026-12-11); 478 M of the profit is disposal gains (PRQ3); brokers' core EPS falls 3.79 → 3.48 → 3.36 in 2026–28 (PFS 2026-10-28) | FY2026 presale <1,000 rai **and** FY2027 presale <1,000 rai → normal EPS falls two years (**T3** permanent marker) · backlog <12 months of land revenue (**T5**) |
| B2 | "Data centres will fill the gap — over 1,000 rai is under negotiation" | The same pipeline was 800–900 rai "expected to sign" in October and did not sign in Q3 (PI 2026-10-28); 166 data-centre projects paused 4 Sep 2026 and IEAT itself warned of weaker land sales next year (WS, Bangkok Post); data centres were only 20% of the 9M customer mix (KGI 2026-11-25); >77% of customers are Chinese | No data-centre signing in Q4/2026 results **and** FY2027 presale <1,500 rai (**T3**) · national industrial land sales <6,000 rai two years (**T5**) |
| B3 | "Management protects the dividend (interim +71%, policy ≥40%)" | The 40% floor dates only from 28 Feb 2024 and carries a "may vary" clause (IR 2026-12-14); payout was 28–33% in 2019–22; six cuts ≥10% in 2006–2020, twice back-to-back (FS A2); the interim 0.60 is only 23% of 1H EPS | Full-year DPS down two years running (**T1** / F3) · payout <40% in a year when EPS rose · year-10 yield on the 26.30 cost <7% in the mid case (**T2**, ⛔ today at 6.8%) |
| B4 | "21,043 rai of land bank secures a decade of growth" | Only 2,128 rai are ready for sale; 18,100 rai are raw (PRQ3 2026-11-24); the land was bought with debt — net debt +2.4 bn in nine months, OCF − capex −1,241 M, dividends financed by borrowing in 2026 (Y 2026-12-14) | OCF − capex < dividends for two full years with net debt rising (**T4**) · interest-bearing debt / parent equity >1.2 and above the peer median (**T6**) |
| B5 | "At 24.50 the stock is cheap — PE 5, yield about to exceed 6%" | PE 5.3 and the guessed 6.0–7.5% yield both rest on the peak FY2026; on FY2025 normal EPS the PE is 9.0 and the yield 4.5%, under Niwes's 5% (FS A10 2026-12-14); the market cut the price 24% in two months while profit rose | FY2027 DPS falls back below 1.225 (= 5% of 24.50) → the C2 reading at today's price fails (**C2 / T2**) |

---

## 6. "Wrong-track" flags T1–T6 for an industrial-estate developer (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today (2026-12-14) | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS down how many years (= F3 counter) | Full-year DPS vs prior year (never interim vs full year) | IR / FS A1 after the final (Feb–Mar) | FY2025 1.10 up (5th year) · interim 2026 0.60 up → **✅** (FS) | FY down 1 year >25% | down 2 years running (FY2008–09, FY2015–16) with T3 / T4 / T5 pointing the same way | B3 |
| T2 yield on cost, year 10, mid case | DPS FY2035 ÷ 26.30 | FS flags | **6.8% < 7% → ⛔** (FS; our threshold = the owner's direction, not a cut-off) | <7% in the mid case | <5% even in the good case (today 9.9%) | B3, B5 |
| C2 year-5 yield on today's price | DPS FY2030 ÷ 24.50, mid case | FS flags | **5.7% → ✅** (was 4.4% ⛔ at 32.25) | <5% in the mid case | <5% in the good case | B1, B5 |
| T3 why would the dividend fall | (a) normal EPS (b) payout (c) recurring revenue YoY (d) presale rai/yr | press release, One Report, broker notes | normal EPS 2.73 (2025), 9M/2026 3.2–3.4 · payout 40% · recurring 9M +3.5% · **presale 1,234 (2025), 605 in 9M/2026, ≈1,000 expected → review trigger hit for the 2nd year** | normal EPS down 1 year >30% · recurring <0 · presale <1,500 rai/yr | normal EPS down 2 years · presale <1,000 rai 2 years · recurring down 2 years · payout >80% to hold DPS | B1, B2 |
| T4 paid from real cash | dividends vs OCF − capex (full year) and net debt | Y cash flow · FS A7 | 2025: 7,690 vs 1,035 ✅ (FS) · **9M/2026: −1,241 vs 1,552 paid; net debt +2,405** | OCF − capex < dividends for a full year with net debt up | 2 years running (the 2018–20 pattern) | B4 |
| T5 industry | national land sales (Knight Frank / IEAT / Colliers), BOI applications, backlog in months of land revenue | annual / quarterly reports, BOI | IEAT fiscal 2026 +8.1% · Colliers Q3/2026 +67% YoY · BOI 9M +28% (WS) · backlog 16.4–18.4 bn = 21–24 months of 9M-annualized land revenue (9,253 M) | national sales <6,000 rai · backlog <12 months | 2 years of falling national sales, or AMATA's share falling while the market grows for 2 years | B1, B2 |
| T6 debt vs peers | interest-bearing debt / parent equity vs WHA, ROJNA | Y quarterly | 0.91 vs WHA 1.36, ROJNA 0.74 → ✅ (FS T6 also clear) | >1.2 and rising 2 quarters | >1.5 together with T4 | B4 |

Combination rule (niwes-principles section 4; F3): T1 or T2 triggered **and** T3 / T4 / T5 pointing to permanent → open an "adjust portfolio" review · triggered but T3–T5 say temporary → hold ("do nothing", H2) · no auto-sell. Today: T1 clear; T2 on by the cost-yield arithmetic only; T3 at "review" level, not at "permanent"; T4 / T5 / T6 not pointing to permanent → **no F3 case**. Every belief has a flag and every flag a belief (B1 ← T3 T5 C2 · B2 ← T3 T5 · B3 ← T1 T2 · B4 ← T4 T6 · B5 ← C2 T2).

Next dates: FY2026 results, full-year presale, backlog and the final dividend (late Feb / early Mar 2027, date not verified) · Q1/2027 presale (mid-May 2027) · industry totals for 2026 from Krungsri Research / Knight Frank (Q1–Q2 2027).

---

## 7. Is today's price cheap or expensive (context for the cash pocket F5 — not a quality judgement, not an order)

All history = actual year-end closes, not dividend-adjusted (FS A10).

| Measure | Today 24.50 (close 2026-12-11) | Own history | Reading |
|---|---:|---|---|
| PE on FY2025 EPS (normal 2.73) | 9.0 | year-end PE 2016–25: 10.2 · 17.0 · 21.3 · 12.2 · 16.0 · 17.2 · 20.9 · 16.8 · 13.6 · 6.1 (FS A10; 2022–25 on normal EPS) | second-lowest in 10 years; under 10 (P3, weak evidence) |
| PE on TTM EPS 4.59 / normalized ≈4.1 | 5.3 / 6.0 | — | on peak earnings |
| PBV | 1.06 (BVPS 23.21, 30 Sep 2026, Y) · 1.24 on FY2025 BVPS (FS) | 0.84–2.23 | above only 10% of past year-ends (FS) |
| Yield on FY2025 DPS | 4.5% | 1.8–2.8% in 2017–24 · 3.9% 2016 · 6.6% 2025 | FS label "cheap vs itself" (90th percentile) — still under the 5% rule |
| Yield on TTM payments 1.35 | 5.5% | — | includes an interim that reflects a peak half-year |
| Yield on FY2026 DPS `guess:` 1.48–1.84 | 6.0–7.5% | — | one peak year; brokers' 2027 DPS 1.31–1.38 = 5.3–5.6% |
| 52-week position | 14.70–34.50 (intraday) → 49% | close 32.25 on 2026-10-15, 28.75 on 2026-10-27 | −24% in two months; cause not established — `guess:` the presale miss and the data-centre pause |
| Peers (Y, 2026-12-11) | PE TTM 5.3 · PBV 1.06 · yield 5.5% TTM | WHA PE 15.3 · PBV 1.73 · yield 4.8% · ROJNA PE 3.6 · PBV 0.53 · yield 9.1% | cheaper than WHA, dearer than ROJNA |
| Broker targets (not Niwes) | — | KS 31.50 (2026-12-11) · KGI 38 · Krungsri Securities 38 for 2027 · Pi 36 · unnamed 34 (PFS) | all "buy"; targets were cut while the price fell |

A further 20–30% drop = 17.2–19.6 baht: PBV ≈0.74–0.84, FY2025 yield 5.6–6.4%. The monthly DCA continues under F4 regardless of price.

---

## 8. Concentration — the main holding in a 4-stock plan

Figures per 1,000 shares (the share count is not in config.json): cost 26,300 · market value 24,500 (−7% below cost) · FY2025 dividend 1,100 · `guess:` FY2026 dividend 1,480–1,840.

| If AMATA … | Effect per 1,000 shares | Happened before? |
|---|---|---|
| price −58% (as within 2025) | 24,500 → ≈10,300 | yes — 2025, and −80% in 2008 (carried) |
| DPS −33% from FY2025 (as 2020) | 1,100 → 737 a year | yes — 2015 / 2018 / 2020 |
| DPS falls from a 1.48–1.84 peak back to 1.10 | −26% to −40% in one year, with normal EPS unchanged | this is the 2027–28 base case of cause #1 |
| DPS −82% over two years (as 2008–09) | 1,100 → ≈200 for 1–2 years | once |

With four stocks instead of seven and two of the other three being banks, AMATA is the plan's only link to the industrial / FDI cycle. Its record: a dividend cut of 25–35% roughly every 4–5 years, repaid within 2–9 years. The weight therefore carries timing risk on the largest position, not business-failure risk (TRIS A-, 21,043 rai of land, 25 years of unbroken dividends). Written for Art to weigh — no weight proposed (R6).

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | FY2015 EPS 0.47 still in `yearly_metrics` | FS A3 / A5 2026-12-14 | recompute EPS = attributable profit ÷ shares, or drop `eps_10y_cagr` when EPS × shares ≠ net profit ±10% | still prints "19.1%" and "worst year −77.2%" |
| 2 | FS A5 net profit 2021 / 2022 / 2024 = 1,962 / 3,163 / 2,483 | OR p.6–7, IRH: 1,402 / 2,341 / 2,467 | check which cache field feeds the column (looks like profit including minorities in some years) | the column mixes two definitions |
| 3 | FS A5 "EPS streak 3 years, break 2022" | A5 uses normal EPS for 2022–25 and reported EPS before | say which series the streak uses | reported EPS broke in 2023, not 2022 |
| 4 | Presale / transfers / backlog / land ready for sale | PRQ3, KS, KGI, OR p.6 | manual yearly fields (done in manual_facts) | company English release labels transfers as "pre-sales" (258 rai) — presale Q3 = 228 |
| 5 | Year-to-date cash flow for T4 | Y quarterly | print the YTD line next to the annual one (9M/2026 −1,241 vs 1,552 dividends) | annual T4 is clear while the current year is negative |
| 6 | DCA table year 20 and "buy through the horizon" | `dca.py` (this job) | add year 20 and `buy_years = horizon` to A4 now that the plan is 10–20 years | FS stops at year 15 with buying ending in year 10 |
| 7 | `fact_sheet.py --out` | this job | — | `--out` is treated as a directory: the sheet lands at `<out>/AMATA_2026-12-14.md` |
| 8 | Peer debt ratio | Y | A6 could print WHA / ROJNA next to AMATA | three D/E definitions in circulation (0.57 / 0.72 / 0.91 / broker "0.3x") |

---

## 10. What changed against the 2026-10-19 book

| # | 2026-10-19 book | This book | Type |
|---|---|---|---|
| 1 | Price 32.25 (2026-10-15); yield 3.4%; PE 11.8; PBV 1.43 | 24.50 (2026-12-11); yield 4.5%; PE 9.0; PBV 1.06 | new data |
| 2 | C2 ⛔ (year-5 DPS 4.4% of price) | C2 ✅ (5.7%) — only because the price fell; DPS path unchanged | new data |
| 3 | Cost 26.40 | 26.30 (config.json today); T2 still 6.8% | new data |
| 4 | Presale 1H 377–378 rai = 13% of target | 9M 605 rai = 22%; Q3 228; full year ≈1,000 expected | new data |
| 5 | Backlog 18.4 bn (Jun 2026) | 18.43 bn total / 16.43 bn Thailand (Q3); brokers 16.4 bn | new data |
| 6 | 1H EPS 2.58; "FY2026 DPS ≈1.7–1.8 (guess)" | 9M EPS 3.69; FY2026 DPS `guess:` 1.48–1.84 with the arithmetic shown | updated |
| 7 | OCF − capex 1H −2,428 M | 9M −1,241 M (Q3 +1,187) | new data |
| 8 | Debt / parent equity 0.90; WHA 1.41; ROJNA ≈0.80 | 0.91; 1.36; 0.74 (all from Y balance sheets 30 Sep 2026) | new data |
| 9 | Land bank 18,131 rai, 1,965 ready (Sep 2025) | 21,043 rai, 2,128 ready (Sep 2026) | new data |
| 10 | D3: of the 0.50 DPS increase "about 0.29 from EPS growth and 0.21 from the payout move" | order-dependent: 0.21–0.28 from EPS, 0.22–0.29 from payout — the old line gave one ordering as if it were the only one | corrected |
| 11 | US tariff "19% framework" | 19% no longer applies; 12.5% Section 301 duty since 24 Jul 2026; joint statement 17 Nov 2026, agreement unsigned (WS) | replaced |
| 12 | Data centres: "a few 300–800 rai deals decide the year" | 2026: deals did not sign; 166 projects paused; customer mix 20% data centre; rai sold to data centres still not found | updated, still open |
| 13 | Profit by country: open in the queue | not published in any source reached; derived Vietnam ≈10% of 9M profit, almost all disposal gains | partly answered |
| 14 | Scenarios 0 / 5 / 9% | unchanged, with the reasons for and against in 4.1 | re-checked |
| 15 | DCA table years 5 / 10 / 15, buying 10 years | years 10 / 15 / 20, both "buy 10 years then hold" and "buy through the horizon" | extended |
| 16 | Normal EPS FY2025 2.73 | unchanged; OR p.155–156 and p.230 re-read today | re-checked |

Carried without re-opening the primary page (marked "carried" where used): EPS before 2021, IR / panphol dividend rows before 2024, Knight Frank and Krungsri Research industry series 2022–2025, investment-property fair value, TRIS rating, chairman / CEO, FY2022 ordinary profit (broker snippet).

---

## ค่าที่ต้องจดลง config

Head writes these into config.json (`normal_eps` and `holdings.growth_scenarios`); this job did not edit config.json. Values are unchanged from the 2026-10-19 entry — only `_source` / `source` and the dates move to this book. FY2026 is not entered (year not finished; 9M normalized EPS 3.20–3.38 is in section 2.6).

```json
{
  "normal_eps": {
    "AMATA": {
      "2025": 2.73,
      "2024": 2.11,
      "2023": 1.59,
      "2022": 1.02,
      "_source": "research/amata-deep-dive-2026-12-14.md section 3 D1 + section 2.2: FY2025 reported 2.74 (3,148.66 M / 1,150 M sh; One Report 2025 p.6-7, IR financial highlights 2026-12-14) + 113 M non-recurring income tax (One Report p.156) - 215 M one-time Vietnam land-cost reversal after 20% tax and 72.84% parent share = -125 M (p.155, our estimate) -> 3,137 M = 2.727; FX loss 131 M left in (p.230) · FY2024 2,467.12 M - 44.2 M investment-property gain x0.8 = 2.11 and FY2023 1,884.76 M - 72.2 M gain x0.8 = 1.59 (carried from the 2026-10-19 book, reported figures re-checked against IR highlights 2026-12-14) · FY2022 ordinary profit 1,177 M = 1.02 per broker note quoted by mitihoon 2023-03-01 (snippet level; reported 2.04; head may exclude)",
      "_as_of": "2026-12-14"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "AMATA": {
        "bad": 0.0,
        "mid": 0.05,
        "good": 0.09,
        "source": "research/amata-deep-dive-2026-12-14.md section 4.1 — earnings-based on the FY2025 normal base: peak-to-peak FY2014-25 EPS CAGR 2.5%, trough-based FY2015/16-25 9.2-10.4%, FY2019-25 9.0%; payout held at the 40% policy floor; 10% ceiling; re-checked after Q3/2026 (9M normal EPS 3.2-3.4 above base, presale 9M 605 rai below the old mid assumption) — unchanged pending FY2026 presale",
        "as_of": "2026-12-14"
      }
    }
  }
}
```

`special_dividends`: none identified for AMATA (IR table shows only ordinary cash dividends, interim and final).

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows, each with a source column whose codes are dated in the source table
- D1 normal EPS FY2025 with what was removed and why: 2.73 — +113 M non-recurring tax, −215 M Vietnam cost reversal (after tax and parent share), FX left in; One Report pages re-read 2026-12-14
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: 1.10 / 1.40 / 1.69 (FY2030) at 0 / 5 / 9%; obstacles listed in D2 and section 5
- D15 ≥2 beliefs with sourced counter-evidence and a falsifier tied to a T flag: 5 beliefs in 5A
- Must answer (1): section 2.6 · (2): sections 2.7 (data centres — rai figure not found, where we looked) and 2.8 (country split — company figure not found; derived) · (3): section 2.9 · (4): sections 4.1–4.3
- DCA 10 / 15 / 20-year table, price grows with DPS / price flat, bad / mid / good: section 4.3 tables A and B · config JSON block: the section above
- `## 0. Keep or cut`: WATCH, F3 evidence named (DPS FY2021–25 up, interim up; T1 clear)
- Files written: research/amata-deep-dive-2026-12-14.md (this file) · data/manual_facts/AMATA.json · closing-price date used: 2026-12-11 (24.50)
