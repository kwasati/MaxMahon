# SIS deep dive 2026-12-16 — "buy this every month for 10–20 years as the 4th dividend stock: is it on the right track?"

- Created 2026-12-16 · job job-03-dd-sis (desk 5s3t) · candidate for the 4th stock (round 2 of `research/niwes-candidates-2026-12-14.md` section 5), **not held** (no cost basis; every "cost" below = today's price)
- Reference price **22.90 baht = close of 2026-12-15** (fact sheet FS; yahoo closes 11 / 14 / 15 Dec 2026: 22.40 / 22.80 / 22.90). The five comparison stocks use their closes of 2026-12-11 (CN) — the dates differ by two trading days
- Latest data: Q3/2026 reviewed statements (16 Nov 2026) and MD&A (13 Nov 2026); FY2025 audited statements (24 Feb 2026). Latest complete dividend year = FY2025 (1.22, XD 6 Mar 2026). SIS pays once a year; there is no FY2026 interim
- Written under docs/deep-dive.md: growth rates are earnings-based (normal EPS) with the base year stated, D15 belief table with falsifiers. The owner's 7–12% yield-on-cost target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether the target is reached. No buy / sell order (R6)
- Format = the layout of research/pttep-deep-dive-2026-12-14.md (layout only; no number carried over except the comparison rows marked CN)
- Every Niwes reference = docs/niwes-principles.md (codes C/Q/P/F/H/X · T1–T6 · D1–D18). Niwes is not on record about SIS or IT distribution in that file; every judgement here is ours, standing on his general rules
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · `snippet` = search-result text, page not opened · "not found" where a source was unreachable

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/5s3t/files/facts/SIS_2026-12-16.md` (price 22.90 close 2026-12-15) — A1–A12, flags | FY2025 | 2026-12-16 |
| Y | yahoo via yfinance (`_desk/maxmahon/5s3t/files/sis/probe.py` → `probe_out.txt`, `peer.py`) — annual 2022–2025, quarterly to Q3/2026, dividends, closes, holders; SYNEX.BK balance sheet | Q3/2026 (30 Sep 2026) | 2026-12-16 |
| IRD | SIS IR "Dividend Policy & Payment" table https://sis.listedcompany.com/dividend_policy.html (declared amounts, XD dates FY2009–FY2025) | FY2025 | 2026-12-16 |
| OR25 | 56-1 One Report 2025 (English) https://sis.listedcompany.com/misc/ar/20260325-sis-56-1-one-report-2025-en.pdf — dividend policy p.32, business pp.13–19, industry pp.16–18, risk factors 2.2, related parties pp.30 / 102 / 114, legal 5.3 p.115 | FY2025 | 2026-12-16 |
| FS25 / FS24 | Audited statements FY2025 https://sis.listedcompany.com/misc/FS/20260224-sis-fs-fy2025-en.pdf (24 Feb 2026) · FY2024 https://sis.listedcompany.com/misc/FS/20250214-sis-fs-fy2024-en.pdf (14 Feb 2025) — segment notes, receivable aging, note 34 credit risk | FY2025 / FY2024 | 2026-12-16 |
| FS3Q26 | Reviewed statements Q3/2026 https://sis.listedcompany.com/misc/FS/20261116-sis-fs-3q2026-en.pdf (16 Nov 2026) | Q3/2026 | 2026-12-16 |
| MDA25 | MD&A FY2025 https://sis.listedcompany.com/newsroom/0776NWS230220261928280990E.pdf (filed 23 Feb 2026) | FY2025 | 2026-12-16 |
| MDA26 | MD&A Q3/9M 2026 https://sis.listedcompany.com/newsroom/0776NWS131120261827086290E.pdf (13 Nov 2026) | Q3/2026 | 2026-12-16 |
| OPP | Opportunity Day deck Q4/2025 https://sis.listedcompany.com/misc/PRESN/20260226-sis-oppday-4q2025.pdf (26 Feb 2026) · earnings deck Q2/2026 …/20260813-sis-oppday-2q2026.pdf (13 Aug 2026) | as dated | 2026-12-16 |
| TR | SET filings served via `https://ir.listedcompany.com/tracker.pl?type=6&id=<n>`: 289500 / 289502 (23 Feb 2012, FY2011 dividend + results) · 342266 / 342267 (1 Mar 2013, FY2012 results, no dividend, rights offering) · 343445 (8 Mar 2013, auditor remark) · 773094 (16 Apr 2020) · 2391956 (10 Jun 2022, KUB tokens) · 2477838 / 2477881 (16 Feb 2024, FY2023 results + dividend) · 2505847 / 2517072 (Aug / Nov 2024, director change) · 2598796 (23 Feb 2026, FY2025 dividend) · 2609339 (Apr 2026 AGM) · 2618487 (29 Jun 2026, online-platform related-party deal) · 2632284 (4 Nov 2026, Vietnam subsidiary) · 2634525 / 2634527 (13 Nov 2026, EJIP, Q3 MD&A) | as dated | 2026-12-16 |
| SH | SIS shareholder page https://sis.listedcompany.com/shareholdings.html (record date 9 Mar 2026) · history page https://www.sisthai.com (company history, incorporation 17 Jun 1998, listing 15 Jun 2004) | Mar 2026 | 2026-12-16 |
| PR9M | SIS press release on 9M/2026 results, sisthai.com News (18 Nov 2026) | 9M/2026 | 2026-12-16 |
| SYX | Synnex (Thailand) FY2025 opportunity-day deck https://www.synnex.co.th/Th/Assets/Files/Pdf/Ir/VdoOpportunity/VDOOpportunity028.pdf (undated, FY2025 results) | FY2025 | 2026-12-16 |
| GT | Gartner Thailand PC and smartphone shipments as charted in OR25 pp.17–18 (values read off the chart; 2025 / 2026 totals match the text) | 2025 + 2026 forecast | 2026-12-16 |
| OM | Omdia press release "Global PC shipments fall 21% in 3Q26" (Oct 2026, `snippet`) | Q3/2026 | 2026-12-16 |
| CN | research/niwes-candidates-2026-12-14.md section 4 (PTTEP / KTC / AMATA / BBL / TCAP deep-dive scenarios and DCA mid numbers, closes 2026-12-11) + research/pttep-deep-dive-2026-12-14.md section 4.3 (year-15 columns) | 2026-12-11 closes | 2026-12-16 |
| CALC | Our arithmetic: `_desk/maxmahon/5s3t/files/sis/calc.py` → `calc_out.txt` (uses `dca_yoc` from scripts/fact_sheet.py) | — | 2026-12-16 |

Research for IRD / OR25 / TR / FS25 / MDA were collected by two research sub-agents (PDF text in `_desk/maxmahon/5s3t/files/sis/research_a/`, `research_b/`); every yahoo figure they were given (revenue, gross profit, net profit 2022–2025, quarterly net profit Q3/25–Q3/26) matched the company filings.

Unreachable / not found this round: share of purchases from the largest vendor (not disclosed in OR25, FS25, MD&A) · credit-insurance coverage % · amount of the Q3/2026 vendor rebates · IDC / Canalys Thailand PC data (Gartner via OR25 used instead) · Thailand PC shipments 2026 YTD · any SIS guidance figure for 2026 / 2027 · board's stated reason for the FY2023 cut · SEC Thailand enforcement search (market.sec.or.th loads by JS / 403 — web search only) · exact first trading day (15 Jun per company vs 21 Jun 2004 per stockanalysis, `snippet`) · the nature of the relation between SIS and Hardware House International (company calls it a related party; link not extracted) · VST ECS / Ingram Micro 2025 figures.

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% target is not judged):**

1. **Yield today clears the 5% rule on normal profit.** FY2025 DPS 1.22 ÷ 22.90 = **5.3%** · 3-year average 4.9% (FS A10). FY2025 reported EPS 2.50 (net profit 876 m); **normal EPS 2.49** = the company's "adjusted net profit" 875 m that removes unrealised FX (MDA25) — reported and normal are practically equal → payout 49% of normal profit, above the stated policy of "approximately 40%" (OR25).
2. **The two cuts ≥10% — and a zero year the fact sheet does not count.** FY2011 cash DPS 0.50 → 0.15 (−70%; 0.25 including a 1-for-10 stock dividend) after the Q4 2011 floods (inventory allowance 118.6 m, investment write-down 51 m; profit 143.5 m vs 295 m) · **FY2012 no dividend at all**: net loss 738.7 m, of which 646.8 m was a provision after a related party, Hardware House International, failed to pay for goods on consignment, and 298.6 m a loss clearing old smartphone stock · FY2023 1.20 → 1.05 (−12.5%): profit −6% on higher selling and finance costs, phones −34.7%; board gave no reason (TR, section 2.2).
3. **5-year dividend growth 4.1% vs 10-year 15.1% is a payout story, not a slowdown in earnings of that size.** The 5-year window starts at FY2020, the year the payout jumped 45% → 58% (DPS +82%); since then the payout fell back to 49%, worth −3.6%/yr. Normal EPS grew 7.9%/yr over the same five years, but only 2.6%/yr from the FY2021 work-from-home peak. The 10-year window starts at FY2015 (payout 40%, net margin 0.9%) and includes both the margin recovery and payout widening (+2.0%/yr) (section 2.6).
4. **Earnings growth came from margin, on a market that does not grow.** Thai PC shipments 2015 → 2025 = −1.3%/yr in units (GT); SIS revenue +5.3%/yr; net margin 0.9% (2015) → 2.1% (2018) → 2.9% (2025) as the mix moved to value-added, security, servers and solar (13–20% gross margin vs 3–6% for PCs and phones). Proposed earnings-based scenarios **0 / 4 / 7%** (section 4.1), against the fact sheet's mechanical 7.9 / 9.0 / 10%.
5. **Year-5 dividend (FY2030): 1.22 / 1.48 / 1.71 baht** = 5.3% / 6.5% / 7.5% of today's price — C2 clear in all three; the DPS could fall 6% (to 1.145) and still be 5%.
6. **Distributor economics: thin margin, big working capital, and 2026 stretched it.** Gross margin 6.6–7.9% (2022–2025), net margin 2.4–2.9% (Synnex 1.4–1.6%, SYX) · no customer ≥10% of revenue, 10,339 resellers, >170 vendors (FS25, OPP) · largest-vendor share not disclosed; contracts mostly annual · at 30 Sep 2026 inventory 5,957 m (+63% from 3,652 m; 58.9 days vs 42.7) stocked against a memory-chip shortage, funded by short-term loans 1,083 → 3,012 m; 9M/2026 operating cash flow −1,517 m (MDA26, Y).
7. **Control and record of management:** SiS group (Bermuda parent SiS International Holdings; Lim family) via SiS Technologies (Thailand) Pte Ltd 47.29% + Thai Alliance (owned by MD Somchai Sittichaisrichart, MD since 2004) 13.96% (SH). Payout above policy every year since FY2016; but the one zero-dividend year came from a related-party consignment default (2012), and in 2026 a new related-party fee was approved (10% of gross profit on online-platform sales to a Lim-owned company). No SEC Thailand case found (web search only).
8. **Concentration fact for the 4-stock plan:** SIS raised its dividend in FY2009 (+14%) and FY2020 (+82%) — the years PTTEP, AMATA and the banks cut. Its own cut years (2011–12, 2023) do not overlap theirs. It is also the only non-financial, non-commodity, non-property name of the candidates studied.

**Decisions left to Art + head:** (a) accept 0 / 4 / 7% as the earnings-based scenarios or set others; (b) whether a 2026 profit lifted by FX gains (128 m) and memory-shortage pre-buying should be treated as a new base (this book does not); (c) whether the related-party record (2012 loss, 2026 fee) is acceptable; (d) the fact sheet's A2 misses the FY2012 zero dividend (section 10).

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year — company table (IRD) vs yahoo (FS A1) + EPS

Method: SIS pays once a year after the AGM (XD Mar–May of year N+1 = FY N). Only interim: the FY2019 payment was made as an interim in May 2020 because COVID postponed the AGM (TR 773094). No payment labelled special. Yahoo values before 2012 are scaled by ≈1.31 (2012 stock dividend 1:10 + 2013 rights offering 1 new for 2 held at 3.25 baht → 350,198,655 shares, TR 342266); the factor yahoo uses was not confirmed — percentage changes agree. Shares unchanged at 350.2 m since 2013 (Y).

| FY | DPS declared (IRD) | yahoo (FS A1) | YoY (yahoo) | EPS (FS A5) | Payout (FS A12 / OR25) |
|---|---:|---:|---:|---:|---:|
| 2009 | 0.40 | 0.3055 | +14% | not found | — |
| 2010 | 0.50 | 0.3818 | +25% | not in cache (net profit 295 m) | — |
| 2011 | **0.15 cash + stock dividend 1:10 (0.10)** | 0.1145 | **−70%** | 0.52 | 22% |
| 2012 | **0.00 — "No Dividend"** | — (row missing) | **−100%** | −2.68 (loss 738.7 m) | — |
| 2013 | 0.20 | 0.20 ✓ | — | 0.65 | 31% |
| 2014 | 0.20 | 0.20 ✓ | 0% | 0.53 | 38% |
| 2015 | 0.30 | 0.30 ✓ | +50% | 0.75 | 40% |
| 2016 | 0.40 | 0.40 ✓ | +33% | 0.65 | 62% |
| 2017 | 0.45 | 0.45 ✓ | +12% | 0.85 | 53% |
| 2018 | 0.55 | 0.55 ✓ | +22% | 1.34 | 41% |
| 2019 | 0.55 (interim, May 2020) | 0.55 ✓ | 0% | 1.21 | 45% |
| 2020 | 1.00 | 1.00 ✓ | +82% | 1.71 | 58% |
| 2021 | 1.20 | 1.20 ✓ | +20% | 2.26 | 53% (OR25 53.0) |
| 2022 | 1.20 | 1.20 ✓ | 0% | 1.97 | 61% (OR25 61.0) |
| 2023 | 1.05 | 1.05 ✓ | **−12.5%** | 1.84 | 57% (OR25 57.0) |
| 2024 | 1.12 | 1.12 ✓ | +7% | 1.99 | 56% (OR25 56.2) |
| 2025 | **1.22** (XD 6 Mar 2026, paid 8 May 2026, 427.2 m total, TR 2598796) | 1.22 ✓ | +9% | 2.50 | 49% (OR25 48.8) |

Reading: FY2013–FY2025 agree on two sources (DC-1). Pre-2012 rows agree in direction only (scaling). Dividends have been paid 13 years without a gap since FY2013; FY2012 was a zero year. Net profit 2022–2025 (688 / 646 / 698 / 876 m) agrees Y = FS25 / MDA25. OR25 prints the payout ratios under the heading "Dividend Yield (%)" — the values are payout ratios.

### 2.2 The two cuts ≥10% and the zero year — causes (Must-answer 1)

| Year | DPS before → after | Cut | Cause (company documents) | Source + date | Back to the old level |
|---|---|---:|---|---|---|
| FY2011 | 0.50 → 0.15 cash (+0.10 stock dividend) | −70% cash / −50% incl. stock | Net profit 143.5 m vs ≈295 m. Q4 2011 Thai floods: slower sales, aging stock, inventory allowance 118.6 m; write-down of an investment in a retail business 51 m | TR 289502 "Operating Results for 2011", 23 Feb 2012 | yahoo-adjusted 0.3818 regained in FY2016 (0.40) — 5 years (FS A2) |
| FY2012 | 0.15 → **0.00** | −100% | Net loss 738.7 m: (1) provision 646.8 m after **Hardware House International, a related party**, failed to pay for goods SIS had placed with it on consignment (599.8 m goods + 47 m receivables); SIS ended the arrangement 9 Nov 2012; (2) loss 298.6 m clearing old smartphone stock after the floods; (3) finance cost doubled to 100.9 m. Without the provision the loss would have been 91.9 m. Board: "the Company had loss in 2012 and need a working capital" | TR 342267 (1 Mar 2013) · TR 343445 "Clarification of Auditors' Remark" (8 Mar 2013) · TR 342266 | dividend resumed FY2013 (0.20). Hardware House: rehabilitation 26 Jun 2012 → absolute receivership 27 Aug 2014; claim 537.09 m still fully provided (OR25 5.3 p.115) |
| FY2023 | 1.20 → 1.05 | −12.5% | Board notice gives the rate only (367.7 m). FY2023 MD&A: net profit 646 m (−6.2%); selling costs +72 m, finance costs +42 m on higher rates; phone sales −34.7%; EPS 1.97 → 1.84; payout 61% → 57% (the cut was larger than the profit fall) | TR 2477881 / 2477838 (16 Feb 2024) · OR25 p.32 | FY2025 (1.22) — 2 years (FS A2) |

Reading (`person`): both serious episodes (2011–12) were inventory and counter-party events in a thin-margin, high-working-capital business — the flood left unsellable phone stock, and a related-party consignment channel defaulted. FY2023 was an ordinary profit dip with the payout trimmed at the same time. The FS A2 table lists only 2011 and 2023 and misses FY2012 because the A1 table has no FY2012 row (section 10).

### 2.3 Normal EPS — reported profit minus one-offs

SIS publishes an "adjusted net profit" that excludes unrealised FX gains / losses (MDA25, MDA26). Other items checked in the statements: inventory write-down / reversal, expected credit loss, write-offs, tax.

| Period | Reported net profit (m) | Company adjusted net profit (m) | Items in the year (MDA / FS) | Reported EPS | **Normal EPS** (adjusted ÷ 350.2 m shares, scaled to reported EPS) |
|---|---:|---:|---|---:|---:|
| FY2024 | 698 | 737 | FX loss 16 m; ECL reversal 11.6 m; inventory write-down reversed 10 m | 1.99 | **2.10** |
| **FY2025** | **876** | **875** | **FX loss 34 m (adjusted figure removes only its unrealised part); ECL: MD&A net loss 1.0 m, the FS25 receivable note shows a 14.1 m charge — definitions differ, not reconciled; inventory write-down reversal 11 m; no tax one-off (tax 221 m on pretax 1,097 m = 20.1%)** | **2.50** | **2.49** |
| 9M/2026 | 827 (9M/2025: 612) | 775 (9M/2025: 610) | FX gain 128 m (9M/2025: loss 35 m); ECL reversal 6.2 m; new inventory write-down 83.1 m (air purifiers); intangible write-off 7.9 m; Q3 vendor rebates in HPC & Networking (amount not disclosed) | 2.36 | 2.21 (incomplete year) |

Why remove unrealised FX: it reverses with the baht; realised FX on imports (29% of purchases imported, OR25 1.2.2.3) stays in normal profit because it recurs. Removing 1 m from FY2025 changes nothing material: **normal EPS FY2025 = 2.49** (2.497 × 875 ÷ 876.4, CALC). The yahoo "normalized income" (904.5 m) uses its own unusual-items definition and is not used.

The more important question in this business is whether FY2025 margin is "normal": net margin 2.91% is the highest in the record (2.42% in 2024, 2.07–2.50% 2019–2023, CALC). That is handled in the scenarios (section 4.1), not by cutting the base.

### 2.4 Revenue, profit, cash (million baht; FS A5 / A7, Y for 2022–2026)

| Year | Revenue | Gross margin | Net profit | Net margin | OCF − capex | Dividends paid | Cash at year-end |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 18,023 | — | 169 | 0.9% | 1,256 | ~105 (est.) | 49 |
| 2018 | 22,128 | — | 468 | 2.1% | 46 | ~193 (est.) | 248 |
| 2019 | 20,392 | — | 423 | 2.1% | −129 | ~193 (est.) | 309 |
| 2020 | 23,851 | — | 597 | 2.5% | 767 | ~350 (est.) | 263 |
| 2021 | 32,294 | — | 793 | 2.5% | **−2,373** | ~420 (est.) | 420 |
| 2022 | 29,042 | 6.6% | 688 | 2.4% | 862 | 420 | 237 |
| 2023 | 27,647 | 7.0% | 646 | 2.3% | 1,662 | 420 | 336 |
| 2024 | 28,795 | 7.6% | 698 | 2.4% | 1,415 | 368 | 651 |
| 2025 | 30,066 | 7.9% | 876 | 2.9% | 1,651 (Y) / 1,641 (FS) | 392 | 745 |
| 9M 2026 | 23,724 (9M25: 21,975) | 7.9% | 827 | 3.5% | **−1,519** | 427 | 639 |

Reading: cash flow swings with working capital, not with profit — 2021 (revenue +35% in the work-from-home boom) consumed 2.4 bn; 2023–2025 released it. Over 2016–2025, cumulative OCF − capex 3,962 m vs dividends ≈3,054 m = 1.3× and = 69% of cumulative net profit 5,713 m (CALC). Capex is negligible (2–74 m a year).

### 2.5 Debt and liabilities (million baht, Y)

| | 31 Dec 2023 | 31 Dec 2024 | 31 Dec 2025 | 30 Sep 2026 |
|---|---:|---:|---:|---:|
| Interest-bearing debt incl. leases | 2,954 | 2,523 | 1,287 | **3,229** |
| of which short-term bank loans (trust receipts, 1.20–1.25%, MDA26) | 2,796 | 2,261 | 1,082 | 3,012 |
| of which leases | 158 | 262 | 205 | 217 |
| Equity | 3,770 | 4,100 | 4,584 | 4,983 |
| Interest-bearing debt / equity | 0.78 | 0.62 | 0.28 | **0.65** |
| Total liabilities / equity (FS A6) | 1.71 | 1.60 | 1.44 | **1.81** |
| Inventory | 3,255 | 3,266 | 3,652 | 5,957 |
| Trade receivables | 5,074 | 5,209 | 5,257 | 5,576 |
| Trade payables | 2,083 | 2,492 | 3,309 | 5,586 |

FS A6 identity check FY2025: 6,612 + 4,584 = 11,196 = total assets 11,196 (Y) · Q3/2026: 9,009 + 4,983 = 13,993 = total assets 13,993 — no ⛔ row. Peer: Synnex (SYNEX.BK, 30 Sep 2026) total liabilities / equity 2.38, interest-bearing debt / equity 1.39 (Y).

### 2.6 Why 5-year dividend growth is 4.1% and 10-year 15.1% (Must-answer 3)

DPS growth = EPS growth × change in payout. Windows ending FY2025 (DPS 1.22, EPS 2.50, payout 49%; CALC):

| Base year | Years | EPS CAGR | DPS CAGR | Payout base → 2025 | Payout effect /yr | Revenue CAGR | Net margin in base year | Is the base normal? |
|---|---:|---:|---:|---|---:|---:|---:|---|
| FY2015 | 10 | 12.8% | **15.1%** | 40% → 49% | +2.0% | 5.3% | 0.9% | no — low margin after the 2011–12 losses; recovery, not growth |
| FY2018 | 7 | 9.3% | 12.1% | 41% → 49% | +2.5% | 4.5% | 2.1% | yes |
| FY2019 | 6 | 12.9% | 14.2% | 45% → 49% | +1.2% | 6.7% | 2.1% | yes (low-revenue year) |
| FY2020 | 5 | 7.9% | **4.1%** | 58% → 49% | **−3.6%** | 4.7% | 2.5% | no for DPS — payout step-up year (DPS +82%) |
| FY2021 | 4 | 2.6% | 0.4% | 53% → 49% | −2.1% | −1.8% | 2.5% | no — work-from-home peak (revenue +35%) |
| FY2022 | 3 | 8.3% | 0.6% | 61% → 49% | −7.1% | 1.2% | 2.4% | payout peak |

What changed:
1. **The payout went up and then came back.** FY2016–FY2019 payout 41–62%, then a step to 58% in FY2020 and 53–61% in FY2021–24, then 49% in FY2025. The 5-year window starts at the step-up, so payout falling back subtracts 3.6%/yr; the 10-year window starts at 40% and adds 2.0%/yr (FS A12, OR25).
2. **Earnings growth slowed after the 2021 peak.** EPS 2.26 (2021) → 1.84 (2023) → 2.50 (2025) = 2.6%/yr from the peak; 7.9%/yr from FY2020. Revenue 2021 → 2025 −1.8%/yr; profit was carried by margin (2.5% → 2.9%).
3. **The 10-year figure includes a recovery.** FY2015 net margin 0.9% followed the 2012 loss; margin tripling to 2.9% is not repeatable at the same speed. Revenue growth itself was a steady 4.5–5.3%/yr over 7–10 years.

Reading (`person`): neither 4.1% nor 15.1% is a forward rate. The earnings record at normal bases is EPS +9.3%/yr (2018 → 2025) of which ≈4.5 points is revenue and the rest margin (2.1% → 2.9%).

---

## 3. D1–D18 one by one

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **Yes: 5.3%** (1.22 ÷ 22.90) · 3-year average 4.9% (FS A10, our 3-year rule; Niwes C6 "5% on average over 3–4 years" — just under) · **Normal EPS FY2025 = 2.49** vs reported 2.50: removed the unrealised part of the FX loss (company adjusted net profit 875 m vs 876 m reported) because FX reverses with the baht; inventory reversal 11 m and ECL 1 m kept (they recur in a distributor) (section 2.3) · DPS 1.22 = 49% of normal EPS → paid from normal profit · LOSS flag: no loss in 10 years ✅ (last loss FY2012, no dividend paid that year) | FS A10 A12 · MDA25 (23 Feb 2026) · FS25 | number+person | high |
| D2 year-5 dividend ≥5% of today's price? | **Yes in all three cases.** Base FY2025 DPS 1.22, payout held at 49%, normal-EPS growth 0 / 4 / 7% (section 4.1) → FY2030 DPS **1.22 / 1.48 / 1.71** = 5.3% / **6.5%** / 7.5% of 22.90 (CALC) · DPS may fall 6% (to 1.145) and still be 5% — the margin of safety on C2 is thin in the bad case · Confidence rests on: #1 profit share among Thai IT distributors (38.2% of the five's 2024 profit on 22% of revenue, OR25 p.16), mix shift to value-added / security / servers / solar, >10,000 resellers and no customer ≥10% · **Obstacles:** (1) Thai PC units −1.3%/yr 2015–2025 (GT) — the core market does not grow; (2) vendors selling direct (happening in phones, MDA26); (3) 2025–26 margin helped by rebates and a Windows 10 refresh (OR25 p.13) — may not recur; (4) memory-shortage stock 5,957 m — write-down risk if prices turn (2011–12 precedent); (5) VMware line lost after Broadcom price rises (OR25 p.87) shows one vendor decision can remove a business | CALC · OR25 · MDA25 · MDA26 · GT | number+person | medium |
| D3 (only if yield 2–3%) | Not applicable — yield 5.3%, SIS enters through C1. Record: DPS up 2 years running (FS A1); part of the 10-year DPS growth is payout widening (+2.0%/yr, section 2.6) | FS A1 A12 | number | high |
| D4 if business dips, can the dividend hold? | **Room on the payout, not on working capital.** EPS can fall 51% before payout hits 100% (FS A5 tail; 51.0% on normal EPS 2.49, CALC) · worst EPS years: FY2012 loss (−610%), FY2011 net profit −51% (295 → 144 m; EPS 2010 not in the cache), FY2023 EPS −7% · each serious fall came from inventory / counter-party losses, not from sales volume; dividend was cut −70% then 0 in 2011–12 · cash at 30 Sep 2026 639 m = 1.5 years of the FY2025 dividend (427 m) (CALC); FS: end-2025 cash covers 1.9 years · Niwes C4 asks "even if the business falls somewhat, the dividend level is kept" — record: kept in 2008–09 and 2020, cut in 2011–12 and 2023 | FS A2 A5 · TR · Y | number+person | high |
| D5 revenue / profit / dividend streaks, breaks, why | Revenue up 9 of 15 years, streak 2 (break 2023, −4.8%: phones −34.7%) · EPS streak 2 (break 2023) · dividend streak 2 (break FY2023) · earlier breaks: 2011–12 (floods + related-party default, section 2.2), 2016 EPS −13%, 2019 revenue −8% / EPS −10%, 2021–23 post-WFH normalisation · each break temporary (back in 2–5 years) · 9M/2026 net profit +35% (adjusted +27%) — helped by FX gain 128 m and pre-buying before memory price rises (MDA26) · C7 ("rises every year") not met; C7 itself unconfirmed | FS A1 A5 · MDA26 · TR | number+person | high |
| D6 how old, how big | Incorporated **17 Jun 1998**, business started 1999 as a JV with the SiS group; public company 9 Feb 2004; listed on SET **15 Jun 2004** (SH history page; OR25 p.25 "established in 1998") → 28 years old / 22 years listed · dividend paid 13 years without a gap (FY2013–2025), FY2012 zero (IRD) · market cap 8.0 bn baht at 22.90 (Y 8,019.5 m; FS 350 m shares × 22.90) — above our 5 bn gate, small next to PTTEP / KTC · written to manual_facts | SH · OR25 · IRD · Y | number | high |
| D7 does management look after shareholders? | Section 3B (Must-answer 4) · Policy: "approximate rate of 40% of net profits after tax and legal reserves…" (OR25 1.6.1 p.32) · paid 41–62% every year FY2016–2025, above the policy · minus: 2012 related-party consignment loss 646.8 m → zero dividend; 2026 new related-party fee to a Lim-owned company; 2022 KUB-token purchase made before board approval | OR25 · TR · SH | person | medium |
| D8a is the industry declining? | **Units flat-to-down, value up in niches.** Section 3A | GT · OR25 · SYX · OM | person | medium |
| D8b what disrupts it easily, already happening? | Section 3A table: vendors going direct (happening — phones) · vendor contract loss (happened — VMware 2025) · memory-cycle inventory swings (happening — 2026) · e-commerce platforms · tariffs (new risk factor, no 2025 impact) · AI-PC / Windows refresh cycles (helped 2025) | section 3A | person | medium |
| D9 market leader? why can't rivals catch up? | **No. 3 by revenue, No. 1 by profit.** Among the five main Thai distributors (DBD data, OR25 p.16): SIS 22.0% of 2024 revenue, 38.2% of net profit; 2024 revenue VST ECS 47,134 m · Synnex 41,904 m · SIS 28,795 m · Ingram 8,634 m · WellTech 4,509 m · net margin SIS 2.4% (2024) / 2.9% (2025) vs Synnex 1.5% / 1.6% (SYX) · advantage = mix (value-added 13–20% gross margin), reseller reach (10,339), cost control (opex 4.1% of revenue 2025) · but brand ownership sits with the vendors; any distributor can be appointed — a Niwes-style "No. 1 that rivals cannot fight" (Q2, unconfirmed wording) applies to profitability, not to franchise | OR25 · SYX · OPP · Y | person | medium |
| D10 cash ample? | **Thin cash, liquid assets, short-term debt.** Cash 639 m vs short-term loans 3,012 m (30 Sep 2026) · the "cash" is in receivables (5,576 m, 63.5 days) and inventory (5,957 m, 58.9 days) · 2016–2025 cumulative OCF − capex 1.3× dividends (section 2.4) · 9M/2026 OCF − capex −1,519 m vs dividends 427 m · A7 negative years: 2011, 2013, 2017, 2019, 2021 (FS) — working-capital years, all followed by release | Y · FS A7 · MDA26 | number | high |
| D11 low debt vs industry? | **Yes against Synnex, rising in 2026.** Interest-bearing debt / equity 0.65 (Q3/2026) vs Synnex 1.39; total liabilities / equity 1.81 vs Synnex 2.38 (Y, 30 Sep 2026) · SIS's own trend: 0.78 → 0.62 → 0.28 (2023–2025) → 0.65 (Q3/2026) · FS T6 not flagged (2022–2025 falling); A6 identity checks pass | Y · FS A6 | number | high |
| D12 crises 2008 / 2020: paid? cut? recovered? | Paid and **raised** both times: FY2008 +75%, FY2009 +14% (yahoo; IRD starts FY2009) · FY2020 +82% (work-from-home demand: revenue +17%, EPS +41%) · the company's real crisis was the 2011 floods + 2012 related-party default: −70% then zero, 5 years to regain the FY2010 level (adjusted) | FS A1 A2 · IRD · TR | number | high |
| D13 hidden assets? | **None found.** Asset-light (capex 2–74 m a year); PBV 1.61 on BVPS 14.23 (Y) · small items: KUB tokens 67.1 m (2022, buy-back guarantee from Bitkub at ≥ cost, TR 2391956) · new 80% Vietnam subsidiary (USD 0.8 m, TR 2632284) · Hardware House claim 537 m fully provided — any recovery would be a gain (company expects none further) · 1.06% of SIS is held by competitor Synnex (SH) | Y · TR · OR25 · SH | number+person | medium |
| D14 is today's price reasonable? | PE 9.2 on FY2025 EPS 2.50 and on normal 2.49 · 7.3 on trailing EPS 3.12 (Y; includes FX gain 128 m) · PBV 1.61 · yield 5.3% = 40th percentile of its own 10 year-end yields (2.7–7.3%), FS label "middle vs itself" (our rule) · 52-week closes 19.00–27.25 → 47% of the range (Y) · P3 "PE < 10" (weak evidence): passes · a 20–30% fall = 16.03–18.32 baht → 6.7–7.6% on the FY2025 dividend; year-end 2019 close was 7.55 and 2021 44.00 — the price has moved 2–6× in either direction within 2–3 years | FS A10 · Y · section 7 | number+person | high |
| D15 what do we want to believe? | Table in section 5A (4 beliefs, each with counter-evidence + falsifier tied to a T flag) | — | person | — |
| D16 "wrong-track" flags | Section 6: T1–T6 defined for an IT distributor, each mapped to a D15 belief; today: T1 ✅ · T2 ✅ · C2 ✅ · T3 ✅ (watch 2026 FX + rebates) · T4 watch (9M/2026 negative) · T5 watch · T6 watch (1.44 → 1.81 in nine months) | FS · CALC · Y | number+person | — |
| D17 good enough to add? what concentration grows? | Facts, no recommendation: it would be the only technology / consumer-spending name next to AMATA (industrial estates) and two banks (BBL, TCAP) · starting yield 5.3% (AMATA 4.5 / BBL 5.6 / TCAP 4.6, CN) · its cut years (2011–12, 2023) do not overlap AMATA's (2009, 2015, 2018, 2020) or the banks' (2020) — SIS raised in 2009 and 2020 · it is the smallest company studied (8.0 bn market cap vs KTC 90.8 bn, PTTEP 560 bn) and controlled by a foreign group + the MD (61% together) · Art does not use the 5-stock / 5-industry rule (2026-10-19) | CN · IRD · Y | person | — |
| D18 (AMATA-specific) lumpy revenue / suspicious cache EPS | The SIS analogue of "lumpy revenue" is government tablet / project orders (2025 "Anywhere Anytime" student tablets, OR25) and stimulus-driven phone upgrades — both helped 2025 and are not recurring by design · cache check: FS A5 EPS 2013–2025 agree with net profit ÷ 350.2 m shares; FY2012 −2.68 = loss 738.7 m (TR) ✓; FY2010 EPS missing in the cache · FS A1 FY2012 row missing (section 10) | OR25 · TR · FS | number | high |

---

## 3A. IT distribution — margins, concentration, working capital, receivables (Must-answer 2) and D8

### Margins by segment (million baht; revenue share / gross margin) — FS24, FS25, FS3Q26 segment notes

| Segment | 2023 | 2024 | 2025 | 9M/2026 (re-cut segments) |
|---|---|---|---|---|
| Commercial (business PCs, servers) | 7,814 (28.3% / 4.4%) | 6,671 (23.2% / 5.5%) | 7,372 (24.5% / 6.0%) | 5,710 (24.1% / 5.8%) |
| Consumer (retail PCs, accessories) | 8,555 (30.9% / 4.9%) | 8,790 (30.5% / 5.3%) | 9,493 (31.6% / 5.1%) | 8,288 (34.9% / 5.3%) |
| Value Added (2026: HPC & Networking + IT Security) | 4,686 (16.9% / 12.0%) | 5,254 (18.2% / 11.4%) | 4,712 (15.7% / 12.9%) | 1,891 (8.0% / 14.1%) + 1,068 (4.5% / 14.7%) |
| Phones | 4,204 (15.2% / 2.9%) | 5,078 (17.6% / 2.9%) | 5,286 (17.6% / 3.8%) | 3,512 (14.8% / 3.3%) |
| Others (solar, CCTV, …) | 2,388 (8.6% / 20.2%) | 3,002 (10.4% / 20.0%) | 3,203 (10.7% / 20.5%) | 3,255 (13.7% / 17.0%) |
| **Total gross margin** | **7.0%** | **7.6%** | **7.9%** | **7.9%** (9M/2025 8.0%) |
| Opex / revenue (Y) | 3.8% | 4.4% | 4.1% | — |
| Net margin | 2.3% | 2.4% | 2.9% | 3.5% (incl. FX gain) |

Reading: 26% of 2025 revenue (value-added + others) earned 12.9–20.5% gross margin and carried roughly half of gross profit (`guess:` ≈ 1,264 m of 2,385 m by multiplying the segment margins — CALC-level, not company-stated). PCs and phones (74% of revenue) earn 3.8–6.0%. The Q3/2026 HPC & Networking margin jump 8.9% → 17.7% came from vendor rebates, amount not disclosed (MDA26) — not counted as normal growth.

### Vendor and customer concentration

| Item | Fact | Source + date |
|---|---|---|
| Vendors | >170; >95% of purchases direct from manufacturers; domestic vs imported purchases 71 : 29 (2025) | OR25 1.2.2.3 (25 Mar 2026) |
| Brands named | PCs Acer, Asus, Dell, HP, Lenovo · servers Dell, HPE, Lenovo · phones / tablets Samsung, Xiaomi · software / cloud Microsoft, AWS, Alibaba Cloud, Lark (new Q3/2026) · security Fortinet, Trend Micro · Nutanix, Hikvision, DJI · Huawei (solar inverters; Gold partner for SMB, press release 24 Sep 2025 `snippet`) · Apple: not found | OR25 pp.13–19 · MDA26 |
| Largest vendor's share of purchases | **not disclosed** (looked in OR25 EN/TH, FS25, MDA25, MDA26) | — |
| Contract terms | "typically extend on an annual basis, with approximately half of them automatically renewed"; risk factors 2.2.1.1 / 2.2.2.4: vendors may sell direct online, add distributors or appoint exclusive distributors; the company "manages" the share any one vendor contributes | OR25 1.2.2.3, 2.2 |
| Customers | 10,339 resellers bought in 2025 (>10,000); **no customer ≥10% of revenue in 2023, 2024, 2025** | OPP (26 Feb 2026) · FS25 / FS24 segment notes |
| Credit terms and protection | 30–90 days; partial trade-credit insurance and collateral (coverage % not disclosed); bad debt < 1% of revenue in 2025 | FS25 note 34 · OR25 2.2.3 |

### Working capital (company-stated days, MDA25 / MDA26)

| | 2024 | 2025 | 30 Sep 2026 |
|---|---:|---:|---:|
| Receivable days | 69.5 | 67.3 | 63.5 |
| Inventory days | 41.5 | 42.7 | **58.9** |
| Payable days | 31.4 | 38.3 | 42.4 |
| Cash cycle (CALC: R + I − P) | 79.6 | 71.7 | 80.0 |
| Net trade working capital (receivables + inventory − payables, Y) | 5,983 m | 5,600 m (18.6% of revenue) | 5,947 m |
| Inventory write-down allowance | 180.3 m | 169.5 m | + 83.1 m charge in 9M/2026 |

2026 inventory 5,957 m = 4,509 m for sale + 581 m in transit + 867 m already sold awaiting next-day delivery. Reason given: stockpiling in memory-chip-based products during the DRAM / NAND shortage, rising costs, longer vendor lead times, preparing for Q4; funded by trust-receipt loans at 1.20–1.25%; the company "plans to reduce borrowing levels" once supply normalises (MDA26 p.17).

### Receivables and credit risk (third-party trade receivables, million baht — FS24, FS25, FS3Q26)

| | Dec 2023 | Dec 2024 | Dec 2025 | Sep 2026 |
|---|---:|---:|---:|---:|
| Not yet due | 3,795 | 3,969 | 3,963 | 4,690 |
| Overdue ≤ 3 months | 967 | 918 | 1,276 | 861 |
| Overdue 3–12 months | 306 | 307 | 19 | 61 |
| Overdue > 12 months | 144 | 142 | 140 | 106 |
| Expected-credit-loss allowance | 138.3 | 127.4 | 141.5 | 142.6 |
| Allowance / gross third-party receivables (CALC) | 2.6% | 2.4% | 2.6% | 2.5% |
| ECL charge (+) / reversal (−) through profit | +28.4 | −10.9 | +14.1 | −6.2 (9M) |

Plus the Hardware House claim 537 m, fully provided since 2012. Old receivables are not fully provided because the debtors are "private companies that obtain government projects or are large private companies" (OR25 2.2.3) — the >12-month bucket (106–144 m) is the exposure to watch.

### D8a — is IT distribution in Thailand a declining industry?

| Measure | Figures | Source + date |
|---|---|---|
| Thailand PC shipments (desktop + laptop, thousand units) | 2015 2,636 · 2016 2,535 · 2017 2,475 · 2018 2,385 · 2019 2,383 · 2020 2,248 · **2021 2,798** · 2022 2,399 · 2023 2,114 · 2024 2,194 · 2025 2,316 (+5.5%) · 2026F 2,329 (+0.6%) → 2015–2025 −1.3%/yr | GT via OR25 pp.17–18 (chart values) |
| Thailand smartphones (million units) | 2020 16.5 · 2021 17.6 · 2022 14.6 · 2023 12.8 · 2024 13.0 · 2025 13.75 · 2026F 14.17 | GT via OR25 |
| Global PC shipments Q3/2026 | −21% YoY "as pull-forward demand subsides" | OM (Oct 2026, `snippet`) |
| Thai IT spending 2026 | ≈1.1 trillion baht (+8.4%), data-centre spending +27.9% | Gartner via Bangkok Post ≈May 2026 (`snippet`) |
| Distributor revenue, five main players | SIS 28,795 m (2024) · VST ECS 47,134 m · Synnex 41,904 m · Ingram 8,634 m · WellTech 4,509 m | OR25 p.16 (DBD data) |
| Synnex revenue / net margin | 2021 37,085 / 2.3% (`snippet`) · 2022 39,142 / 2.1% · 2023 36,588 / 1.4% · 2024 41,904 / 1.5% · 2025 47,393 / 1.6% | SYX · OR25 |

D8a answer (`person`): the core hardware market (PCs, phones) is **flat-to-shrinking in units** over ten years and swings with refresh cycles (2021 WFH, 2025 Windows 10); IT spending overall and the niches SIS has moved into (servers, security, cloud, solar) are growing. C6 "not in a declining industry": not a clean pass, not a fail — a mature volume business with growing niches.

### D8b — what disrupts this business easily, and is it happening?

| Disruptor | Happening now? | Evidence |
|---|---|---|
| Vendors selling direct to consumers / online | yes, in phones: "Some manufacturers have increased their proportion of Direct-to-Consumer (D2C) sales"; phones −20% in 9M/2026 | MDA26 |
| Vendor ends or reassigns a distributorship | happened: VMware business lost after Broadcom price rises, Value Added −10.3% in 2025 | OR25 p.87 |
| Memory-price cycle → inventory losses | building: stock +63% in 2026 on the shortage; 83 m write-down (air purifiers); 2011–12 precedent 298.6 m | MDA26 · TR 342267 |
| Pull-forward then slump | global PC shipments −21% in Q3/2026; company warns 2026 commercial sales "may not grow" | OM · OR25 p.90 |
| Government / stimulus dependence | 2025 helped by student-tablet project and phone-upgrade stimulus | OR25 / MDA25 |
| US tariffs | new risk factor 2.2.2.6; no material 2025 impact | OR25 |
| E-commerce platforms | SIS's own response: online-platform sales via a Lim-owned affiliate (fee 10% of gross profit, approved 29 Jun 2026) | TR 2618487 |

---

## 3B. Management and major-shareholder record (Must-answer 4)

| Item | Fact | Source + date |
|---|---|---|
| Major shareholders (record 9 Mar 2026) | SiS Technologies (Thailand) Pte Ltd 47.29% · Thai Alliance Co Ltd 13.96% · Chavalit Charaschotepinit 4.03% · Tiwa Shintadapong 2.00% · Thai NVDR 1.88% · Pete Sittichaisrichart (MD's son) 1.24% · UBS AG London 1.21% · Vichien Srimuninnimit 1.17% · Synnex (Thailand) PCL 1.06% · Viroj Gosontanawong 0.86% · free float 37.19% | SH · OR25 (same list at 31 Dec 2025) |
| Ultimate control | SiS International Holdings Ltd (Bermuda); ultimate individuals Lim Kiah Meng, Lim Hwee Hai, Lim Yi Alex, Lim Ee Ray (Lim Kiah Meng shown as indirectly controlling 60.77%); Thai Alliance ultimately owned by MD Somchai Sittichaisrichart | OR25 pp.30, 102 · TR 2632284 (4 Nov 2026) |
| Chairman / MD | Chairman Lim Kiah Meng (chairman since 2017, director since 2013) · MD Somchai Sittichaisrichart (director since 17 Jun 1998, MD since 2004) — 22 years as MD, no change found | OR25 p.30 |
| Board changes 2020–2026 | Director Lim Kia Hong died 12 Aug 2024 → Lim Yi Alex appointed 8 Nov 2024 · Lim Ee Ray replaced Mrs Lim Hwee Noi at the AGM 27 Apr 2026 — family succession inside the controlling group | TR 2505847 · 2517072 · 2609339 |
| Dividend policy vs paid | "approximate rate of 40% of net profits after tax and legal reserves" (board may make exceptions) · paid 41–62% FY2016–2025; zero in the FY2012 loss year | OR25 p.32 · IRD |
| Related party — parent management fee | 0.0625% of sales to SiS International Holdings since 2004: 17.2 m (2023), 17.9 m (2024), 18.6 m (2025) = 2.1% of 2025 net profit (CALC) | OR25 pp.30, 102, 114 |
| Related party — 2012 loss | Hardware House International (company: related party) defaulted on consignment goods → 646.8 m provision, FY2012 dividend zero; auditor remark clarified 8 Mar 2013 | TR 342267 · 343445 |
| Related party — 2026 new deal | SiS Technology Pte Ltd (69.94% owned by the four Lim directors) handles online-platform sales for 10% of the gross profit on those sales; approved 29 Jun 2026, interested directors abstained | TR 2618487 |
| Governance event 2022 | KUB tokens 67.1 m bought by management before board approval, ratified afterwards; Bitkub guaranteed buy-back at ≥ cost | TR 2391956 (10 Jun 2022) |
| Share purchases | not a buyback: treasury shares for the Employee Joint Investment Program, 18.3 m (2024), 19.5 m (2025); programme extended to 31 Dec 2031 | OR25 cash-flow statement · TR 2634525 (13 Nov 2026) |
| Legal / regulator | no legal dispute with competitors in 2025 (OR25 p.115) · SEC Thailand enforcement on SIS, the MD, the Lim directors or Hardware House: **none found** — English + Thai web search, both spellings of the MD's name; market.sec.or.th not readable (JS / 403) → DC-4 not fully met | OR25 · search 2026-12-16 |

Reading (`person`): a stable owner-manager structure (same MD for 22 years, same controlling group since 1999) that pays more than its policy. The weak points are related-party channels: the one zero-dividend year came from one, and a new one (online sales, 10% of gross profit) started in 2026. The size of the 2026 deal is not yet visible in the statements.

---

## 4. Dividend vs cost — facts only (the 7–12% target is a direction; no verdict)

### 4.1 Earnings-based growth scenarios (ours, not Niwes; for Art to confirm → config)

Rule applied (deep-dive.md): forward growth = normal-EPS growth, payout held at the FY2025 level (49%); dividend growth from payout widening does not count; abnormal base years excluded (FY2015 recovery base, FY2020 payout step, FY2021 WFH peak, 9M/2026 FX + rebate year).

| Window | Base → end | CAGR | Base year normal? |
|---|---|---:|---|
| EPS FY2018 → FY2025 (7 y) | 1.34 → 2.50 | **9.3%** | yes — of which revenue 4.5%/yr, the rest margin 2.1% → 2.9% |
| EPS FY2019 → FY2025 (6 y) | 1.21 → 2.50 | 12.9% | low-revenue base year (−8%) — flatters |
| Normal EPS FY2024 → FY2025 (1 y) | 2.10 → 2.49 | 18.6% | one year; Windows 10 refresh + government tablets |
| EPS FY2021 → FY2025 (4 y) | 2.26 → 2.50 | 2.6% | peak base — understates |
| Revenue FY2015 → FY2025 (10 y) | 18,023 → 30,066 | 5.3% | — |
| Thai PC units 2015 → 2025 | 2,636 → 2,316 k | −1.3% | market, not company |
| Fact sheet A3 as printed: EPS 5 y 7.9% · 10 y 12.7% | — | — | 5 y base FY2020, 10 y base FY2015 — see section 2.6; mechanical scenarios 7.9 / 9.0 / 10% |

Scenarios (per year, FY2025 base, 5–20 years):

| Case | Normal-EPS growth | Why this number | What has to be true |
|---|---:|---|---|
| Bad | **0%** | Revenue keeps growing ≈4% but net margin gives back the 2025 gain (2.9% → 2.4%, the 2022–2024 level); or units shrink with the PC market; 2021 → 2025 record is 2.6% | Hardware market flat, rebates and stimulus do not recur |
| Mid | **4%** | Revenue grows at its 7–10-year rate (4.5–5.3%) with the net margin held at ≈2.9%; nothing from further margin gains | Mix shift holds the margin; no vendor loss of VMware size |
| Good | **7%** | The 2018–2025 record (9.3%) minus part of the margin expansion that cannot repeat at the same speed | Value-added / security / solar keep growing as a share of revenue |

All three sit under our 10% ceiling. The fact sheet's mechanical 7.9 / 9.0 / 10% is replaced. None of these smooth rates captures inventory / counter-party shocks (section 4.4).

### 4.2 Lump at today's price (yield = DPS of that year ÷ cost; CALC)

| Case | g | Year 5 (FY2030) DPS | @22.90 | @18.32 (−20%) | @13.74 (−40%) | Year 10 DPS | @22.90 | Year 15 DPS | @22.90 | Year 20 DPS | @22.90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad | 0% | 1.220 | 5.3% | 6.7% | 8.9% | 1.220 | 5.3% | 1.220 | 5.3% | 1.220 | 5.3% |
| Mid | 4% | 1.484 | 6.5% | 8.1% | 10.8% | 1.806 | 7.9% | 2.197 | 9.6% | 2.673 | 11.7% |
| Good | 7% | 1.711 | 7.5% | 9.3% | 12.5% | 2.400 | 10.5% | 3.366 | 14.7% | 4.721 | 20.6% |

### 4.3 Monthly DCA — 10 / 15 / 20-year yield on all money invested

Same function as the fact sheet (`dca_yoc`, scripts/fact_sheet.py): equal money every month; yield = dividend received in year N ÷ all money put in by then. (A) buy for 10 years, then hold (fact-sheet rule) · (B) keep buying every month through year N (the owner's 10–20-year plan). Each cell = **price grows with DPS / price flat**. The owner's real pattern (1–2 uneven buys a month) falls between; uneven amounts are not modelled.

| Case | g | Year 10 (A = B) | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---|---|---|---|---|
| Bad | 0% | 5.3% / 5.3% | 5.3% / 5.3% | 5.3% / 5.3% | 5.3% / 5.3% | 5.3% / 5.3% |
| Mid | 4% | 6.5% / 7.9% | 7.9% / 9.6% | 7.3% / 9.6% | 9.7% / 11.7% | 8.1% / 11.7% |
| Good | 7% | 7.6% / 10.5% | 10.7% / 14.7% | 9.3% / 14.7% | 15.0% / 20.6% | 11.3% / 20.6% |

Year 5 for reference: bad 5.3 / 5.3 · mid 5.9 / 6.5 · good 6.4 / 7.5. On the fact sheet's mechanical mid 9.0% the year-10 figure would be 8.5 / 12.6% (CALC; FS prints the same).

**Side by side — mid case of each (SIS close 2026-12-15; the others close 2026-12-11 with their deep-dive mid rates from CN section 4; year-10 and year-20 (A) cells reproduce CN exactly, year 15 and (B) cells computed by CALC with the same function):**

| | Price | Base DPS FY2025 | Yield today | Mid growth (basis) | Year 10 | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---:|---:|---|---|---|---|---|---|
| **SIS** | 22.90 | 1.22 | 5.3% | 4% (this book) | 6.5% / 7.9% | 7.9% / 9.6% | 7.3% / 9.6% | 9.7% / 11.7% | 8.1% / 11.7% |
| PTTEP | 141.00 | 8.75 | 6.2% | 3% (deep dive) | 7.2% / 8.3% | 8.4% / 9.7% | 7.8% / 9.7% | 9.7% / 11.2% | 8.5% / 11.2% |
| KTC | 35.20 | 1.77 | 5.0% | 4% (deep dive) | 6.2% / 7.4% | 7.5% / 9.1% | 6.9% / 9.1% | 9.1% / 11.0% | 7.6% / 11.0% |
| AMATA (held) | 24.50 | 1.10 | 4.5% | 5% (deep dive) | 5.8% / 7.3% | 7.4% / 9.3% | 6.6% / 9.3% | 9.4% / 11.9% | 7.6% / 11.9% |
| BBL (held) | 179.00 | 10.00 | 5.6% | 2.5% (deep dive) | 6.3% / 7.2% | 7.2% / 8.1% | 6.8% / 8.1% | 8.1% / 9.2% | 7.2% / 9.2% |
| TCAP (held) | 76.75 | 3.50 | 4.6% | 4% (deep dive) | 5.6% / 6.8% | 6.8% / 8.2% | 6.2% / 8.2% | 8.3% / 10.0% | 6.9% / 10.0% |

Bad / good for the comparison stocks (scenarios from CN): PTTEP 0 / 5% · KTC 0 / 6% · AMATA 0 / 9% · BBL 0 / 4.5% · TCAP 1.5 / 7% — their bad/good DCA cells are in their own books; SIS bad / good are in the table above.

Reading (facts): on the same earnings-based footing SIS sits between KTC and PTTEP — the same mid growth as KTC and TCAP (4%) on a higher starting yield (5.3% vs 5.0 / 4.6%), lower than PTTEP at year 10 (starting yield 6.2%) and level with it at year 20 (A). Every row assumes a smooth dividend.

### 4.4 What the smooth line hides — inventory and counter-party shocks (stress, not a scenario)

| If the year looks like… | DPS then | % of 22.90 | Basis |
|---|---:|---:|---|
| FY2011 (floods, inventory allowance) | −70% cash → ≈0.37 on today's base | 1.6% | actual percentage applied to 1.22 |
| FY2012 (related-party default + stock loss) | 0.00 | 0.0% | actual |
| FY2023 (ordinary profit dip) | −12.5% → 1.07 | 4.7% | actual percentage applied to 1.22 |
| `guess:` memory-price reversal: write-down of 5–10% of the 5,957 m stock (300–600 m before tax) | ≈0.55–0.89 at a 49% payout | 2.4–3.9% | 300–600 m × (1 − 20.1% tax) = 240–480 m off 875 m normal profit; payout held — not company guidance |
| FY2026 `guess:` | ≥1.22 | ≥5.3% | 9M reported net profit 827 m (+35%); board decides ≈Feb 2027 |

### 4.5 Numbers still unknown that would move the answer
- FY2026 dividend and full-year profit (board ≈Feb 2027) — whether the FX gain and rebates are passed through
- Whether the 2026 stock is sold through at cost or written down when memory prices turn
- Size of the new online-platform related-party fee once it starts
- Largest-vendor share of purchases (not disclosed)

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (all odds = `guess:`; "temporary" = dividend back within ≤5 years as SIS did after 2012; "permanent" = X1)

| # | Cause | 10-yr odds | Damage to DPS | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | Inventory loss when a component / product cycle turns (memory shortage stock 2026; 2011 floods precedent) | guess: 50% | −10% to −50% for 1–3 years | temporary | MDA26 inventory 58.9 days · TR 289502 / 342267 |
| 2 | Margin falls back from 2.9% to 2.4% as rebates, Windows-10 refresh and stimulus fade | guess: 50% | −15% to −20% of normal profit | temporary-to-permanent | OR25 p.13 · MDA26 rebates |
| 3 | A major vendor goes direct or moves the line to another distributor (VMware 2025 precedent; phones D2C now) | guess: 40% for one significant line | −5% to −20% of revenue of that segment | permanent for that line | OR25 p.87 · MDA26 |
| 4 | Hardware market keeps shrinking in units (PCs −1.3%/yr 10 years; global −21% Q3/2026) | guess: 50% | growth closer to the bad case | permanent, slow | GT · OM |
| 5 | Related-party leakage (2012 consignment default 646.8 m; 2026 online fee 10% of GP to a Lim company) | guess: 20% | one-off loss or a slow fee drain | either | TR 342267 · TR 2618487 |
| 6 | Large reseller default / government-project receivable not collected (>12-month bucket 106–144 m; credit insurance partial) | guess: 20% | 1–5% of profit per event | temporary | FS25 note 34 · OR25 2.2.3 |
| 7 | Interest-rate rise on 3.0 bn of short-term loans (finance cost +42 m in 2023) | guess: 30% | −3% to −5% of profit | temporary | TR 2477838 · MDA26 |
| 8 | Control change / delisting by the SiS group (61% held with the MD) | guess: 5% | ends the holding | permanent | SH |

Normal cycle vs wrong track: normal = DPS cut ≤ 25% in a year with a visible one-off (write-down, FX) while gross margin stays ≥ 7% and operating cash recovers next year → Niwes "temporary, do nothing" (H2) · wrong track = gross margin < 7% two years running, or a top-vendor loss without replacement, or OCF − capex below dividends two full years with short-term loans rising → X1.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "SIS is the most profitable IT distributor in Thailand, so its margin is a lasting edge" | 74% of revenue (PCs, phones) earns 3.8–6.0% gross margin; contracts are mostly annual and vendors can appoint others or go direct (OR25 1.2.2.3 / 2.2, 25 Mar 2026); VMware line lost in 2025 (OR25 p.87); 2026 margin jump came from undisclosed rebates (MDA26, 13 Nov 2026) | Full-year gross margin < 7.0% (**T3**) · loss of a top-5 brand without replacement (**T5**) |
| B2 | "Earnings grow ≈8%/yr, so the dividend will keep rising" | DPS grew 4.1%/yr over 5 years; EPS 2021 → 2025 only 2.6%/yr; Thai PC units −1.3%/yr 2015–2025 (GT via OR25); 9M/2026 profit includes FX gain 128 m and memory pre-buying, global PC shipments −21% in Q3/2026 (OM, Oct 2026 `snippet`) | Company adjusted net profit FY2026 or FY2027 below 875 m (**T3**) · DPS down 2 years running (**T1**) · year-10 mid yield recomputed below the system line (**T2**) |
| B3 | "Working capital is as good as cash — low debt, self-funding" | 9M/2026 OCF −1,517 m; short-term loans 1,083 → 3,012 m; inventory days 42.7 → 58.9 (MDA26); 2011–12 stock and consignment losses produced a zero dividend (TR 342267, 1 Mar 2013); 2021 OCF − capex −2,373 m (FS A7) | OCF − capex below dividends two full years (**T4**) · total liabilities / equity rising 3 years or interest-bearing debt / equity > 1.0 at a year-end (**T6**) · write-down > 2% of inventory in a year (**T3**) |
| B4 | "The owner-manager family looks after minorities — they pay above the 40% policy" | Only zero-dividend year came from a related-party default (646.8 m, 2012); new 2026 fee of 10% of online gross profit to a Lim-owned company (TR 2618487, 29 Jun 2026); KUB tokens bought before board approval (TR 2391956, 10 Jun 2022) | Payout below 40% of normal profit while profit rises (**T3** — payout part) · related-party fees + management fee > 5% of net profit (our number) (**T5**, governance) |

"Niwes holds it / a guru holds it": not claimed by anyone in our sources — nothing to test.

---

## 6. "Wrong-track" flags T1–T6 for an IT distributor (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS down how many years | Full-year DPS vs prior year | IRD after the board (~Feb) | FY2025 +9% → ✅ (FS) | down 1 year > 20% | down 2 years running with gross margin < 7% | B2 |
| T2 yield on cost year 10 (mid case) | DPS FY2035 ÷ cost at the agreed mid | FS A4 after config entry | 1.806 ÷ 22.90 = 7.9% at 4% → ✅ (FS prints 12.6% at the mechanical 9.0%) | < 7% in the mid case (system line; target is a direction) | < 5% in the good case | B2 |
| C2 year-5 yield on today's price | DPS FY2030 ÷ 22.90, mid | FS A4 | 6.5% → ✅ | < 5% in the mid case | < 5% in the good case | B2 |
| T3 why did profit / dividend fall | (a) company adjusted net profit vs prior year (b) gross margin (c) payout on normal profit (d) inventory write-down | MD&A each quarter | adjusted net profit 875 m (+18.8%, MDA25) · GM 7.9% · payout 49% · write-down 83 m in 9M/2026 → ✅, watch | adjusted net profit down > 15% or GM < 7.0% for a year | adjusted net profit below 875 m two years · payout < 40% while profit rises | B1, B2, B3, B4 |
| T4 paid from real cash | dividends paid vs OCF − capex (full year) + short-term loans | Y annual / quarterly cash flow | 2024 3.8× · 2025 4.2× ✅ · 9M/2026 −1,519 m vs 427 m → watch | < 1× for a full year with loans up | 2 years running | B3 |
| T5 industry / vendor | Thai PC + phone units (Gartner in the One Report) · brand list in the One Report vs last year · phone D2C · related-party fees | One Report, MD&A | PC units 2025 +5.5%, 2026F +0.6% · VMware lost 2025 · fees 18.6 m + online fee (not yet in statements) → watch | a top-5 brand lost · PC units down 2 years | segment revenue of a lost brand not replaced in 2 years · fees > 5% of net profit | B1, B4 |
| T6 debt vs peers | interest-bearing debt / equity and total liabilities / equity (FS A6, Y) vs Synnex | Y quarterly balance sheet | 0.65 / 1.81 (Q3/2026) vs Synnex 1.39 / 2.38 · year-ends falling 2022–2025 → ✅, watch Q3 jump | total liabilities / equity rising 3 year-ends | interest-bearing debt / equity > 1.0 at a year-end with T4 | B3 |

Combination rule (niwes-principles section 4): T1 or T2 triggered **and** T3 / T4 / T5 pointing to permanent → open an "adjust portfolio" review · triggered but T3–T5 say temporary (one-off write-down year) → hold ("do nothing" — H2) · no auto-sell · every belief has a flag and every flag a belief (B1 ← T3 T5 · B2 ← T1 T2 C2 T3 · B3 ← T3 T4 T6 · B4 ← T3 T5).

Next dates: FY2026 results and dividend (≈Feb 2027) · One Report 2026 (≈Mar 2027: vendor list, Gartner units, related-party fees) · Q1/2027 inventory and loans (≈May 2027).

---

## 7. Is today's price cheap or expensive (for the cash-for-bargains pocket — not a quality judgement)

History = actual year-end closes, not dividend-adjusted (FS A10, Y).

| Measure | Today 22.90 (close 2026-12-15) | Own history | Reading |
|---|---:|---|---|
| PE on FY2025 EPS 2.50 (normal 2.49) | 9.2 | year-end PE 2016–25: 10.0 · 9.4 · 7.3 · 6.2 · 10.3 · 19.4 · 13.2 · 11.7 · 14.3 · 8.2 (FS) | lower half |
| PE on trailing EPS 3.12 | 7.3 (Y) | — | includes FX gain 128 m |
| PBV | 1.61 (BVPS 14.23, Y) · 1.86 on FY2025 BVPS (FS) | 1.16–5.03 (2016–25, FS) | lower-middle |
| Yield on FY2025 DPS | 5.3% | year-end 2.7–7.3% (2016–25) | 40th percentile → FS label "middle vs itself" (our rule) |
| 3-year average yield | 4.9% | — | just under Niwes' 5% average (C6) |
| 52-week position | closes 19.00–27.25 → 47% (yahoo intraday 18.80–27.50) | 2021 year-end 44.00, 2019 7.55 | mid-range |
| Peer | Synnex PE 8.8 · PBV 1.48 · yield 5.4% (Y, 2026-12-16) | — | in line |

A 20–30% fall = 16.03–18.32 baht: yield 6.7–7.6% on the FY2025 dividend. The share closed 2022 at 26.00 after 44.00 a year earlier (−41%) with the dividend unchanged — price swings here are large relative to dividend changes. The fact-sheet rule gives no "cheap" trigger today.

---

## 8. Weight — what a position would carry (not held; no weight proposed)

Per 100,000 baht bought at 22.90 (4,366 shares): FY2025 dividend 5,327 baht/yr.

| If SIS … | Effect per 100,000 baht | Happened before? |
|---|---|---|
| DPS −12.5% (as FY2023) | 5,327 → 4,661/yr | yes — FY2023 |
| DPS −70% then 0 (as FY2011–12) | 5,327 → 1,598 → 0, 5 years to recover | yes — 2011–12 |
| price −41% within a year (as 2022: 44.00 → 26.00) | 100,000 → 59,091 | yes — 2022 |

Cut years side by side (≥10%): SIS 2011, 2012 (zero), 2023 · PTTEP 2009, 2014, 2015, 2020 · AMATA 2009, 2015, 2018, 2020 · banks 2020 · KTC 2006, 2007 and no dividend FY2008, FY2009, FY2011 (KTC manual_facts). SIS raised its dividend in 2009 and 2020. Niwes F1 (≥5 stocks, 5 industries) is not applied by Art; reported for weighing only.

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | Zero-dividend years inside the history | FS A1 has no FY2012 row | when a fiscal year between the first and last dividend year has no dividend, print it as 0 and count it in A2 as a −100% cut | A2 shows "2 cuts"; the real record is 2 cuts + 1 zero year |
| 2 | Stock dividends / rights offerings | IRD · TR 342266 | note on A1 when yahoo pre-split values are scaled by a factor ≠ the split table (1.1 split vs 1.31 implied) | declared 0.50 vs yahoo 0.3818 |
| 3 | Company "adjusted net profit" | MDA25 / MDA26 | `normal_eps` entries below | yahoo "normalized income" uses another definition (904.5 m vs 875 m) |
| 4 | Working-capital business | Y | print inventory / receivable / payable days and short-term loans in A6 for distributors | A7 negative years look like distress but are working-capital swings |
| 5 | Payout-step base years in A3 | FS A3 | print payout of the base year beside each DPS window | 5 y window starts at a payout step (58%) |
| 6 | Quarter after the last year-end | Y quarterly | A6 should show the latest quarter (TL/E 1.44 → 1.81) | year-end-only T6 misses a 2026 build-up |

---

## 10. Where the fact sheet / cache was wrong or has been replaced (no earlier SIS book exists)

| # | Fact sheet of 2026-12-16 | This book | Type |
|---|---|---|---|
| 1 | A1 has no FY2012 row; A2 "cuts ≥10%: 2 (2011, 2023)" | FY2012 dividend = **0** ("No Dividend", IRD; loss 738.7 m) → 2 cuts + a zero year | data gap |
| 2 | A1 FY2011 −70% | cash −70%; including the 1:10 stock dividend (0.10) −50% (TR 289500) | definition |
| 3 | A1 FY2004–2011 yahoo values (0.0573 … 0.3818) | declared FY2009 0.40, FY2010 0.50, FY2011 0.15 (IRD); yahoo factor ≈1.31 | scaling |
| 4 | A3 / A4 scenarios 7.9 / 9.0 / 10% (mechanical) | earnings-based **0 / 4 / 7%** (section 4.1) | method |
| 5 | A4 DCA mid year-10 8.5 / 12.6% | 6.5 / 7.9% at 4% | method |
| 6 | A5 FY2010 EPS "no data" | net profit 295 m (FS A5); EPS not computed (share count before the 2013 rights offering not taken) | data gap |
| 7 | A7 pre-2022 dividends paid estimated with 350 m shares | correct from FY2013 (shares unchanged since 2013); FY2010–2011 overstated (fewer shares then) | minor |
| 8 | last section (manual-entry list): no manual-facts file | `data/manual_facts/SIS.json` written (founding, listing, policy) | filled |

---

## ค่าที่ต้องจดลง config

Head writes these into config.json (`normal_eps` and `holdings.growth_scenarios`); this job did not edit config.json. After entry run `fact_sheet.py SIS --refresh` so A3 / A4 / A12 pick them up. FY2024 and FY2025 use the company's adjusted net profit; earlier years are left to reported EPS (no adjusted figure collected).

```json
{
  "normal_eps": {
    "SIS": {
      "2025": 2.49,
      "2024": 2.10,
      "_source": "research/sis-deep-dive-2026-12-16.md section 2.3 — company 'adjusted net profit' (excludes unrealised FX) scaled to reported EPS: FY2025 2.497 x 875/876.4 = 2.49 (MD&A FY2025 filed 2026-02-23: FX loss 34 m, unrealised part removed; inventory reversal 11 m and ECL 1.0 m kept as recurring) · FY2024 1.99 x 737/697.6 = 2.10 (same MD&A comparison). 350.2 m shares unchanged since 2013",
      "_as_of": "2026-12-16"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "SIS": {
        "bad": 0.0,
        "mid": 0.04,
        "good": 0.07,
        "source": "research/sis-deep-dive-2026-12-16.md section 4.1 — earnings-based from the FY2025 base (normal EPS 2.49, payout 49%): EPS FY2018-25 9.3%/yr = revenue 4.5%/yr + net margin 2.1% -> 2.9%; revenue FY2015-25 5.3%/yr; EPS from the FY2021 peak 2.6%/yr; Thai PC units 2015-25 -1.3%/yr (Gartner via One Report 2025). bad = margin back to 2.4% offsets revenue growth; mid = revenue growth at flat 2.9% margin; good = part of the 2018-25 margin expansion repeats. Smooth rates - inventory / counter-party shocks cut DPS -70% and to zero in 2011-12 (section 4.4)",
        "as_of": "2026-12-16"
      }
    }
  }
}
```

`special_dividends`: none — the IR table labels no payment as special (FY2011 included a 1:10 stock dividend, not cash). SIS is not held: `holdings.costs` has no entry and none is proposed.

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows (D3 not applicable with the record given; D18 answered with the SIS analogue), D7 expanded in 3B, D8 in 3A
- D1 normal EPS of FY2025 with what was removed and why: 2.49 vs reported 2.50 — unrealised FX removed (company adjusted net profit 875 m), other items listed and kept with reasons (section 2.3)
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: 1.22 / 1.48 / 1.71 (FY2030) at 0 / 4 / 7%; five obstacles listed
- D15 ≥2 beliefs with sourced counter-evidence and a falsifier tied to a T flag: 4 beliefs in 5A
- Must-answer 1 (two cuts ≥10% — causes): section 2.2, with the FY2012 zero year added
- Must-answer 2 (margins, vendor / customer concentration, working capital, receivables): section 3A — four tables; largest-vendor share "not disclosed" with where looked
- Must-answer 3 (5-year 4.1% vs 10-year 15.1%): section 2.6
- Must-answer 4 (management / major shareholder record): section 3B
- DCA 10 / 15 / 20 years, bad / mid / good, price grows / flat, side by side with PTTEP, KTC, AMATA, BBL, TCAP mid: section 4.3
- Config JSON block: above, parsed with `json.loads` after writing
- Owner's 7–12% target: numbers reported only; no sentence concludes whether it is reached
- Files written: research/sis-deep-dive-2026-12-16.md (this file) · data/manual_facts/SIS.json · closing-price date used: 2026-12-15 (22.90)
