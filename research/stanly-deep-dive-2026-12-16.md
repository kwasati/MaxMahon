# STANLY deep dive 2026-12-16 — "buy this every month for 10–20 years as the 4th dividend stock: is it on the right track?"

- Created 2026-12-16 · job job-01-dd-stanly (desk 5s3t) · candidate for the 4th stock, **not held** (no cost basis; every "cost" below = today's price) · round 2 of the candidate search (research/niwes-candidates-2026-12-14.md section 5)
- Reference price **233.00 baht = close of 2026-12-15** (fact sheet FS; yahoo closes 11 / 14 / 15 Dec 2026: 237.00 / 236.00 / 233.00 — two sources agree)
- **Fiscal year ends 31 March.** In this book "FY Mar-2026" = 1 Apr 2025 – 31 Mar 2026 (the company itself calls it "FY2025"). Latest complete fiscal year = FY Mar-2026 (DPS 25.00 = 8.00 interim + 17.00 final). Latest statements = reviewed six months to 30 Sep 2026 (Q2 of FY Mar-2027, filed 27–29 Oct 2026) — this is the "Q3/2026 calendar quarter" asked for; there is no later filing
- Written under docs/deep-dive.md: growth rates are earnings-based (normal EPS) with the base year stated, D15 belief table with falsifiers. The owner's 7–12% yield-on-cost target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether the target is reached. No buy / sell order (R6)
- Format = the layout of research/pttep-deep-dive-2026-12-14.md (layout only; no number carried over except the peer DCA rows, which were recomputed)
- Every Niwes reference = docs/niwes-principles.md (codes C/Q/P/F/H/X · T1–T6 · D1–D18). Niwes is not on record about STANLY or auto parts in that file; every judgement here is ours
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · `snippet` = search-result text, page not opened · "not found" where a source was unreachable

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/5s3t/files/facts/STANLY_2026-12-16.md` (price 233.00 close 2026-12-15) — A1–A12, flags | cache "2025" | 2026-12-16 |
| Y | yahoo via yfinance (`_desk/maxmahon/5s3t/files/stanly/probe.py` → `probe_out.txt`) — annual FY Mar-2023…Mar-2026, quarterly to 30 Sep 2026, dividends with XD dates, closes | 30 Sep 2026 | 2026-12-16 |
| SC | Screener cache `data/screener_cache/2026-12-16/STANLY.BK.json` (`yearly_metrics`) — same numbers as FS A5–A7 | FY Mar-2025 | 2026-12-16 |
| IRD | Company dividend table (by year paid, with total baht paid, company-only net profit and payout) https://www.thaistanley.com/investor-relations/information-for-shareholders/ | Nov 2026 | 2026-12-16 |
| DN | Company dividend notices on SET / company site: D12 (18 May 2012), D14 (16 May 2014), D21 (14 May 2021), D23 (19 May 2023), D24 (17 May 2024), D25F (24 Apr 2025), D25I (27 Oct 2025), D26F (12 May 2026), D26I (27 Oct 2026) — URLs under https://www.thaistanley.com/wp-content/uploads/ (local copies `files/stanly/dl/`) | as dated | 2026-12-16 |
| PP | Panphol dividend table https://aio.panphol.com/stock/STANLY/dividend (XD dates) | Nov 2026 | 2026-12-16 |
| MDA | Company MD&A: FY Mar-2026 (12 May 2026), FY Mar-2025 (24 Apr 2025), FY Mar-2021 (14 May 2021), Oct–Dec 2011 (10 Feb 2012) | as dated | 2026-12-16 |
| FS26 | Audited statements FY Mar-2026 (approved 12 May 2026) `…/2026/05/thai-stanley-march-69-th.pdf` — income statement, note 8 (segments, customers), note 17 (impairment), note 29 (related parties) | 31 Mar 2026 | 2026-12-16 |
| FSQ2 | Reviewed statements six months to 30 Sep 2026 (review 27 Oct 2026) `…/2026/11/Thai-Stanley_Q2_September-69_TH.pdf` — notes 4, 5, 8, 12 | 30 Sep 2026 | 2026-12-16 |
| ANQ2 | Analyst deck Jul–Sep 2026 (29 Oct 2026) `…/2026/11/Thai_Stanley_Analyst_Q2_2026.pdf` | 30 Sep 2026 | 2026-12-16 |
| OR26 / OR25 | 56-1 One Report FY Mar-2026 (Thai and English, Jun 2026) https://www.thaistanley.com/wp-content/uploads/2026/06/STANLEY-AR2025-EN-Small-File-Size.pdf · One Report FY Mar-2025 (English) `…/2025/12/2567-rp-cp-2024.pdf` | FY Mar-2026 / Mar-2025 | 2026-12-16 |
| SH | Shareholder register 30 Sep 2026 `…/2026/11/STANLY_OR_Distribute_20260930.pdf` | 30 Sep 2026 | 2026-12-16 |
| HIST | Company history https://www.thaistanley.com/en/about/company-history/ | — | 2026-12-16 |
| OICA | Vehicle production by country (OICA series as tabulated at https://en.wikipedia.org/wiki/List_of_countries_by_motor_vehicle_production) | 2025 | 2026-12-16 |
| FTI | Federation of Thai Industries figures via mreport.co.th 28 Jan 2026 (2025 full year), AseanNow 25 Nov 2026 + Just Auto 25 Nov 2026 (Jan–Oct 2026), The Nation 27 Jul 2026 (target cut to 1.45 m), Bloomberg Tax 4 Nov 2026 (2027 forecast 1.55 m, imported-BEV excise 35% from 1 Jan 2027) | Oct 2026 | 2026-12-16 |
| EV | electrive 29 Jan 2026 (BEV 2024–25), Krungsri Research EV outlook 2 Dec 2025, Proliance 2025 brand shares (consultancy page), Daily Star/ANN (Japanese share Jan–Oct 2025, `snippet`), Thairath (Japanese share 2010, `snippet`), plant-closure news Subaru / Suzuki / Honda / Nissan (`snippet`) | as dated | 2026-12-16 |
| SEJ | Stanley Electric Co., Ltd. Integrated Report 2026 (mirror https://www.companiesmarketcap.com/integrated-reports/126319.int.ja.2026.pdf) — 9th mid-term plan, Asia/Oceania segment, ADB share | FY to Mar-2026 | 2026-12-16 |
| HEL | FORVIA HELLA strategy deck 29 Jul 2025 https://www.hella.com/press-newsletter/assets/documents/250729_SP2025_Global_Communication.pdf p.12 (lighting market size) | 2024 | 2026-12-16 |
| CN | research/niwes-candidates-2026-12-14.md section 4 (peer mid DCA numbers) + PTTEP book section 4.3 (year 15) | 2026-12-11 closes | 2026-12-16 |
| CALC | Our arithmetic: `_desk/maxmahon/5s3t/files/stanly/calc.py` (uses `dca_yoc` from scripts/fact_sheet.py) — reproduces every CN peer number exactly | — | 2026-12-16 |

Unreachable / not found this round: company MD&A for the six months to 30 Sep 2026 (not posted; FSQ2 + ANQ2 used) · split of sales between car and motorcycle lamps and LED/electronics · customer names with % (four unnamed groups only) · Thai lamp-market shares (Thai Koito size not found) · lamp value per vehicle from a named maker · which lamp suppliers the Chinese EV plants in Thailand use · stated reasons for the FY Mar-2014 / Mar-2015 cuts (annual reports of those years are scanned images, not read) · date of the par change 10 → 5 baht · SEC Thailand case on the company or its major holders: none found (search level) · set.or.th (JS), kaohoon / bangkokpost / prachachat (blocked).

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% target is not judged):**

1. **The fact sheet's dividend years are misaligned.** STANLY's fiscal year ends in March; the fact sheet sums XD payments by roughly calendar year, so its "FY2025 = 20.00, payout 80%" mixes the FY Mar-2025 final (12.00) with the FY Mar-2026 interim (8.00), and divides by an EPS from a different year. Real fiscal-year DPS: FY Mar-2023 20.00 (10.00 special) · FY Mar-2024 20.00 (10.00 special) · **FY Mar-2025 12.00** · **FY Mar-2026 25.00** (8.00 + 17.00) · FY Mar-2027 interim 10.00 (IRD, DN, Y, PP).
2. **Yield today is high on any base.** 25.00 ÷ 233.00 = **10.7%**; on the dividend that normal profit can carry at 100% payout (23.19) = **10.0%**; 3-year average 8.2% headline, **6.7% excluding the two specials**.
3. **But FY Mar-2026 paid out everything and a bit more.** DPS 25.00 = 99.5% of reported EPS 25.12, **108% of normal EPS 23.19** (section 2.3). For 20 years before FY Mar-2021 the payout was 32–43%. The answer to "payout 80% — sustainable?" is: the real latest payout is ~100%, and free cash flow covered only 0.73× of dividends paid in each of the last two fiscal years; it is carried by an 8.96 bn-baht cash pile (117 baht per share, no debt) (section 2.4).
4. **Normal profit has been flat for four years:** normal EPS FY Mar-2023…Mar-2026 = 22.74 / 22.53 / 22.47 / 23.19. Sales fell from 15,150 m (FY Mar-2020) to 11,847 m (FY Mar-2026, −22%); the FY Mar-2026 profit jump (+38.7%) was mostly the absence of the FY Mar-2025 plant-merger charge (317.5 m) plus a dividend-income jump. Six months to Sep 2026: sales −3.6%, profit −5.8% (FSQ2).
5. **Scenarios proposed: −3% / 0% / +3% a year** in normal EPS (section 4.1), against the fact sheet's mechanical 4.4 / 7.2 / 10% (which rest on misaligned EPS years). **Year-5 DPS (FY Mar-2031): 19.91 / 23.19 / 26.88 baht = 8.5% / 10.0% / 11.5%** of today's price on the normal-profit base; 21.47 / 25.00 / 28.98 if the 25.00 is held.
6. **Dividend cuts ≥10% (fiscal-year basis): FY Mar-2012 −54% (2011 floods), Mar-2014 −11% and Mar-2015 −20% (Thai car market after the first-car scheme), Mar-2021 −33% (COVID), Mar-2025 −40% headline (end of the two 10.00 specials; ordinary part rose 10 → 12).** All follow profit at a steady ~33–36% payout — auto-cycle cuts, not parent policy. The fact sheet's "2004 −50%" cut is a par-value artifact (section 2.1).
7. **The industry it serves is shrinking at home.** Thai vehicle production 2,457k (2013 peak) → 1,456k (2025) = −41%; Jan–Oct 2026 −3.6% (FTI). Japanese brands 92.3% of the Thai market (2010) → 68.5% (2025); BEV share 11.9% (2024) → 19.4% (2025) → ~31% (Jan–Oct 2026). Thai Stanley's customers are Japanese makers; the company itself writes that they face "increasingly intense competition from Chinese EV manufacturers" (OR26).
8. **Japanese parent control:** Stanley Electric group 42.90%, consolidated as a subsidiary since 1 Apr 2024; Lee-issaranukul family + executives 29.59%. Royalty 5% of sales (less imported parts) = 463.85 m in FY Mar-2026 = **24% of net profit**; total non-purchase payments to the Stanley group ≈ 599 m (section 3B). The payout step-up (44% → 94–100%) coincides with the parent raising its stake and consolidating — `guess:` the parent group prefers cash upstream; no document says so.

**Decisions left to Art + head:** (a) accept −3 / 0 / +3% and which DPS base (25.00 actual or 23.19 normal-supported); (b) whether a business whose sales have fallen 22% in six years and whose customers are losing share to Chinese EV makers fits a 10–20-year monthly buy — the high yield is today's, the trend is the question; (c) whether the payout will stay near 100% (it depends on the board, where the Japanese parent holds 43% and two directors); (d) the fact sheet's dividend-year and EPS-year mapping is wrong for March year-ends (sections 9, 10).

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year (Apr–Mar) — company table (IRD) vs yahoo (Y) / panphol (PP) vs fact sheet (FS A1) (Must-answer 1)

| FY ending Mar | DPS (IRD) | XD (PP / Y) | Y amount | FS A1 shows | Payout on company-only NP (IRD) | Change vs prior FY | Note |
|---|---:|---|---:|---|---:|---:|---|
| 2003 | 4.20 (par 10) | 29 Apr 2003 | 4.20 | 2002: 4.20 | 33.3% | | |
| 2004 | 6.50 (par 10) | 28 Apr 2004 | 6.50 + 1.00 (25 May 2004) | 2003: 7.50 | 32.6% | | yahoo's extra 1.00 is in neither IRD nor PP — unconfirmed |
| 2005 | 3.75 (par 5) | 7 Jun 2005 | 3.75 | 2004: 3.75 (−50%) | 33.1% | +15% per par-5 share | total paid 287.33 m = 3.75 × 76.625 m shares; 2004 total 249.03 m = 6.50 × 38.31 m → the "−50%" is a par split, **not a cut** (IRD) |
| 2006 | 4.60 | 31 May 2006 | 4.60 | 4.60 | 33.0% | +23% | |
| 2007 | 4.85 | 13 Jun 2007 | 4.85 | 2006: 4.85 | 32.3% | +5% | FS has no 2007 row → its "paid 13 years without a gap" is an artifact |
| 2008 | 5.30 | 8 Jul 2008 | 5.30 | 5.30 | 33.0% | +9% | |
| 2009 | 5.00 | 9 Jul 2009 | 5.00 | 5.00 | 35.7% | −6% | |
| 2010 | 5.00 | 8 Jul 2010 | 5.00 | 5.00 | 42.8% | 0% | |
| 2011 | 6.50 | 13 Jul 2011 | 6.50 | 2011: 9.50 (6.50 + 3.00 merged) | 36.4% | +30% | |
| **2012** | **3.00** | 29 Jun 2012 | 3.00 | missing | 36.6% | **−54%** | 2011 floods; D12: 2.45 non-BOI + 0.55 BOI profit |
| 2013 | 6.75 | 11 Jul 2013 | 6.75 | 6.75 | 33.7% | +125% | |
| **2014** | **6.00** | 9 Jul 2014 | 6.00 | 6.00 | 32.5% | **−11%** | |
| **2015** | **4.80** | 10 Jul 2015 | 4.80 | 4.80 | 34.5% | **−20%** | |
| 2016 | 5.00 | 12 Jul 2016 | 5.00 | 5.00 | 32.7% | +4% | |
| 2017 | 5.00 | 13 Jul 2017 | 5.00 | 5.00 | 34.2% | 0% | |
| 2018 | 7.00 | Jul 2018 (PP date garbled) | 7.00 | 7.00 | 36.0% | +40% | |
| 2019 | 8.25 | 11 Jul 2019 | 8.25 | 8.25 | 35.3% | +18% | |
| 2020 | 8.25 | 13 Jul 2020 | 8.25 | 8.25 | 34.7% | 0% | |
| **2021** | **5.50** | 12 Jul 2021 | 5.50 | 5.50 | 44.4% | **−33%** | COVID |
| 2022 | 8.50 | 11 Jul 2022 | 8.50 | 8.50 | 44.5% | +55% | |
| 2023 | 20.00 (10.00 ordinary + **10.00 special**) | 4 Jul 2023 | 20.00 | 20.00 | 93.7% | +135% (ordinary +18%) | D23: special for the 40th anniversary and "3 years of COVID" |
| 2024 | 20.00 (10.00 ordinary + **10.00 special**) | 11 Jul 2024 | 20.00 | 20.00 | 94.0% | 0% | D24: special for joining the Stanley group consolidation ("One Stanley") |
| **2025** | **12.00** | 8 Jul 2025 | 12.00 | 2025: 20.00 (12.00 + 8.00 merged) | 75.2% | **−40% headline** (ordinary +20%) | D25F: no reason given |
| 2026 | **25.00** = 8.00 interim + 17.00 final | 10 Nov 2025 / 8 Jul 2026 (record 9 Jul) | 8.00 + 17.00 | 2026: "27, incomplete" (17.00 + 10.00) | 97.4% | +108% | D26F: "on the occasion of the 45th anniversary", no special portion stated; 17.00 paid 24 Jul 2026 (FSQ2 cash flow: dividends paid 1,302.6 m in Apr–Sep 2026 = 17.00 × 76.625 m) |
| 2027 (interim) | 10.00 | 10 Nov 2026 | 10.00 | — | 67.7% of Apr–Sep 2026 | vs 8.00 interim a year earlier: +25% | D26I; paid 25 Nov 2026 |

Two sources agree on every fiscal year 2005–2026 (IRD + Y; PP for XD dates). Paid every fiscal year FY Mar-2001…Mar-2026 (Y from 2001, IRD from 2003) = **26 years without a gap**.

**Cuts ≥10% and their causes (Must-answer 1):**

| Cut | Size | Profit that year (company-only NP, IRD) | Payout | Cause on record | Auto cycle or parent policy? |
|---|---:|---|---:|---|---|
| FY Mar-2012 | −54% | 1,369.6 → 628.0 m (−54%) | 36.6% | MDA Oct–Dec 2011: sales −46.9% in the quarter, "the major flood in 50 years in central Thailand", quarter loss 366.9 m | external shock (floods halted the company and its customers); dividend followed profit at the same payout |
| FY Mar-2014 | −11% | 1,534.0 → 1,414.4 m (−8%) | 32.5% | none stated (D14); Thai production 2,457k (2013) → 1,880k (2014), −23% (OICA) | auto cycle — `guess:` the end of the 2012–13 first-car tax-rebate boom |
| FY Mar-2015 | −20% | 1,414.4 → 1,065.0 m (−25%) | 34.5% | none stated; annual reports of those years not read (scanned) | auto cycle (same as above) |
| FY Mar-2021 | −33% | 1,820.6 → 948.8 m (−48%) | 44.4% | MDA FY Mar-2021: sales −22.6%, profit −46.9%, "a result of the COVID-19 outbreak" | external shock; payout raised to cushion |
| FY Mar-2025 | −40% headline | 1,629.6 → 1,223.0 m (−25%) | 75.2% | MDA FY Mar-2025: weaker sales + 317.49 m cost of merging Lamp plants 1 and 5 into 2, 7, 8 (impairment 218.43 m); the prior two years each carried a 10.00 special | not a cut of the ordinary dividend (10 → 12); headline fell because the specials ended |

Reading (facts): every real cut tracked a fall in profit at a payout of 33–44%; no cut was a payout decision. The payout policy itself ("not less than 30%") did not change. What changed after FY Mar-2022 is the **level** of payout: 44% → 94% → 94% → 75% → 97%, in the same years Stanley Electric raised its voting stake to 40% and consolidated the company (deemed 1 Apr 2024, SEJ / `snippet`). `guess:` parent-group cash policy (Stanley pays DOE 3.5% or 40% payout, SEJ) is behind the step-up; not stated in any notice read.

### 2.2 How much the dividend follows Thai car production

| Calendar year | Thai vehicle production (OICA / FTI) | Change | STANLY fiscal year ending the next March | Sales (m, SC/FS26) | DPS |
|---|---:|---:|---|---:|---:|
| 2011 | 1,457,798 | −11% | FY Mar-2012 | 7,801 | 3.00 |
| 2012 | 2,429,142 | +67% | FY Mar-2013 | 11,335 | 6.75 |
| 2013 | **2,457,057** (peak) | +1% | FY Mar-2014 | 10,269 | 6.00 |
| 2014 | 1,880,007 | −23% | FY Mar-2015 | 9,524 | 4.80 |
| 2015 | 1,915,420 | +2% | FY Mar-2016 | 10,672 | 5.00 |
| 2016 | 1,944,417 | +2% | FY Mar-2017 | 11,025 | 5.00 |
| 2017 | 1,988,823 | +2% | FY Mar-2018 | 13,220 | 7.00 |
| 2018 | 2,167,694 | +9% | FY Mar-2019 | 14,635 | 8.25 |
| 2019 | 2,013,710 | −7% | FY Mar-2020 | 15,150 | 8.25 |
| 2020 | 1,427,074 | −29% | FY Mar-2021 | 11,728 | 5.50 |
| 2021 | 1,685,705 | +18% | FY Mar-2022 | 13,582 | 8.50 |
| 2022 | 1,883,515 | +12% | FY Mar-2023 | 14,448 | 20.00 (10 special) |
| 2023 | 1,841,663 | −2% | FY Mar-2024 | 14,380 | 20.00 (10 special) |
| 2024 | 1,468,997 | −20% | FY Mar-2025 | 12,235 | 12.00 |
| 2025 | 1,455,569 | −1% | FY Mar-2026 | 11,847 | 25.00 |
| Jan–Oct 2026 | 1,167,968 | −3.6% | FY Mar-2027 (H1) | 5,781 (−3.6%) | interim 10.00 |

Sales move with Thai production in direction in 12 of 14 pairs (CALC); motorcycles (≈2.0 m a year, Honda 80.8% of registrations 2024, Krungsri) steady the base. FS A5 revenue rows are FY Mar labels (cache "2025" 12,235 = FY Mar-2025; FY Mar-2026 11,847 not yet in the cache).

### 2.3 Normal EPS — reported profit minus one-offs (D1)

Net profit (equity method; no subsidiaries, associates Vietnam Stanley 20% and Lao Stanley 50%) from FS26 / OR25 / OR26 income tables; EPS = profit ÷ 76.625 m shares (no share change since 2005).

| m THB | FY Mar-2023 | FY Mar-2024 | FY Mar-2025 | FY Mar-2026 |
|---|---:|---:|---:|---:|
| Sales | 14,447.85 | 14,379.93 | 12,234.73 | 11,847.31 |
| Net profit reported (Y = company) | 1,745.68 | 1,756.92 | 1,387.95 | 1,924.85 |
| Reported EPS | 22.78 | 22.93 | 18.11 | **25.12** |
| FX gain (loss) — removed | +2.86 | +30.70 | −16.55 | +2.64 |
| Plant-merger cost incl. impairment 218.43 — added back | — | — | −317.49 | — |
| Dividend income above the FY Mar-2025 level (128.30) — removed | — | — | — | +145.63 (273.93 total; 269.25 from Stanley-group companies) |
| Share of associates' profit (kept — recurring) | 386.96 | 378.11 | 413.67 | 369.36 |
| Interest income (kept — recurring on the cash pile) | 41.15 | 123.43 | 160.87 | 115.62 |
| **Normal profit** | 1,742.82 | 1,726.22 | 1,721.99 | 1,776.58 |
| **Normal EPS** | **22.74** | **22.53** | **22.47** | **23.19** |

Why removed: FX is not from making lamps; the plant merger is a one-time restructuring (MDA FY Mar-2025); the FY Mar-2026 dividend income more than doubled (128.3 → 273.9 m, mostly from unlisted Stanley-group holdings — once a year in Jul–Sep) and the excess over the prior year is treated as non-repeatable until a second year confirms it. Amounts are removed **pre-tax** from after-tax profit (tax effect not found — the cut is therefore slightly too large, i.e. conservative). Yahoo "Total Unusual Items" for the same years (+277.7 / −115.0 m) is close to these items (+276.9 / −106.1 m by the agent's reconstruction) — second source in direction.

Interim check: six months to 30 Sep 2026 EPS 12.13 vs 12.87 (FSQ2), dividend income 185.47 vs 198.07 m, FX +28.24 m → normal EPS H1 ≈ (929.37 − 28.24) ÷ 76.625 = 11.76 (CALC) vs ≈ 12.89 a year earlier → **−9%**.

### 2.4 Revenue, profit, cash (million baht; Y and FS26/FSQ2 for FY Mar-2023 onward, SC earlier)

| FY ending Mar | Sales | Net profit | OCF | Capex | OCF − capex | Dividends paid in the FY | Cover | Cash + short-term deposits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2023 | 14,448 | 1,746 | 2,995 | 910 | 2,085 | 651 | 3.2× | 7,976 |
| 2024 | 14,380 | 1,757 | 3,016 | 968 | 2,048 | 1,532 | 1.34× | 8,841 |
| 2025 | 12,235 | 1,388 | 2,114 | 989 | 1,125 | 1,532 | **0.73×** | 8,947 |
| 2026 | 11,847 | 1,925 | 2,307 | 1,189 | 1,118 | 1,532 | **0.73×** | 9,312 |
| Apr–Sep 2026 | 5,781 | 929 | 878 | 503 | 375 | 1,303 | 0.29× | 8,958 |

"Dividends paid in the FY" is cash (the July final of the prior FY + the November interim) — FY Mar-2026 cash paid = 12.00 + 8.00 = 20.00 × 76.625 m. At the FY Mar-2026 rate (25.00) the annual cash dividend is **1,915.6 m** vs OCF − capex of 1,118 m. Cash still rose in FY Mar-2026 because dividends from investees (Vietnam Stanley 427.89 m in Apr–Sep 2026, FS26 note 31) and interest sit in investing cash flow, not OCF (`guess:` on the exact line; FSQ2 cash flow not itemised here). Cash + deposits 8,958 m = **117 baht per share = 4.7 years of a 25.00 dividend** with zero profit; interest-bearing debt 0 (Y).

### 2.5 Balance sheet and what the price buys (30 Sep 2026, Y / FSQ2)

| Item | m THB | Baht per share |
|---|---:|---:|
| Cash + short-term deposits | 8,957.8 | 116.9 |
| Equity investments at fair value (1,624.75 unlisted, mostly Stanley-group companies in Indonesia, Asia Pacific, Pakistan, etc.) | 1,919.2 | 25.0 |
| Associates (Vietnam Stanley 20% 1,783.3 · Lao Stanley 50% 24.3) | 1,807.6 | 23.6 |
| Total liabilities (no interest-bearing debt) | (2,830.7) | (36.9) |
| **Net cash + investments after all liabilities** | **9,853.9** | **128.6** |
| Equity | 21,340.1 | 278.5 |
| Price 233.00 → market cap | 17,853.6 | 233.0 |

The lamp-making business is valued at ≈233.0 − 128.6 = **104 baht per share** (CALC).

---

## 3. D1–D18 one by one

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **Yes: 10.7%** (25.00 ÷ 233.00) · on normal-supported DPS 23.19: 10.0% · 3-year average (FY Mar-2024…2026, 20 / 12 / 25) 8.2%; excluding the 10.00 special of FY Mar-2024: **6.7%** · **Normal EPS FY Mar-2026 = 23.19** vs reported 25.12: removed FX +2.64 m and dividend income +145.63 m above the prior year (section 2.3) · DPS 25.00 = **108% of normal EPS** → about 8% of the dividend came from beyond normal profit (cash / the dividend-income jump) · no loss year in 17 years (FY Mar-2010…2026) · **fact sheet D1 inputs are wrong**: "FY2025 DPS 20 / EPS 25.04 / payout 80%" mixes fiscal years (section 10) | FS A10 A12 · IRD · DN · FS26 · Y (2026-12-16) | number+person | high |
| D2 year-5 dividend ≥5% of today's price? | **Yes in all three cases.** Base = normal EPS 23.19 paid at 100% (Niwes C1 allows 100%); growth −3 / 0 / +3% (section 4.1) → FY Mar-2031 DPS **19.91 / 23.19 / 26.88** = 8.5% / **10.0%** / 11.5% of 233.00 (CALC) · if 25.00 is held as base: 21.47 / 25.00 / 28.98 = 9.2 / 10.7 / 12.4% · if payout returns to the FY Mar-2025 level (75% of normal): 14.93 / 17.39 / 20.16 = 6.4 / 7.5 / 8.7% · DPS could fall to 11.65 (−53%) and still be 5% of today's price · Confidence rests on: no debt, 117 baht/share cash, 26 years unbroken, motorcycle lamps (Stanley group claims world No. 1, SEJ), associates' profit 369 m/yr · **Obstacles:** (1) Thai production −41% from 2013 and −3.6% in 2026 YTD; (2) Japanese brands' share falling 6.6 points a year (Jan–Oct 2025); (3) BEV ~31% of 2026 sales, mostly Chinese makers whose lamp sourcing is unknown; (4) payout already ~100% — no room to raise DPS faster than profit; (5) the payout is a board choice with the Japanese parent at 43% | CALC · FTI · EV · SEJ · IRD | number+person | medium |
| D3 (only if yield 2–3%) | Not applicable — yield 10.7%; enters through C1. For the record: most of the DPS growth since FY Mar-2022 (8.50 → 25.00) is payout widening (44% → 97%) and two specials, while normal EPS was flat — A12-type growth that cannot repeat | IRD · section 2.3 | number | high |
| D4 if business dips, can the dividend hold? | **Not at today's payout from profit alone; yes for a few years from cash.** EPS headroom before payout hits 100%: 0.5% on reported EPS, **none on normal EPS** (FS A5 tail says 20.1% — built on the misaligned 20.00 / 25.04) · worst EPS falls: FY Mar-2012 −49% (floods), FY Mar-2021 −47% (COVID) (SC) · each time the DPS was cut 33–54% · cash covers 4.7 years of 25.00 with zero profit · Niwes C4 "keep the dividend level if business falls somewhat": the record is cut-with-profit; the new high payout makes the next cut likely to be larger unless the board draws on cash | SC · IRD · Y · FSQ2 | number+person | high |
| D5 revenue / profit / dividend streaks, breaks, why | Revenue up 9 of 16 years; streak 0 (FY Mar-2025 −14.9%, FY Mar-2026 −3.2%, H1 FY Mar-2027 −3.6%) · normal EPS flat 22.5–23.2 for four years · reported EPS peak FY Mar-2020 26.06, not regained in normal terms · DPS streak 1 (FY Mar-2026 up) · breaks: floods 2011, car market 2014–15, COVID 2020, restructuring 2024–25 — the first three temporary (1–4 years back); the current sales decline has lasted two years with the Thai market structurally lower · C7 (rising every year) not met; C7 itself unconfirmed | SC · FS26 · FSQ2 · MDA | number+person | high |
| D6 how old, how big | Registered **30 May 1980** (OR26 p.91, HIST); listed on SET **May 1991** (HIST timeline; narrative says 10 May 1991; a `snippet` says Jan 1992 — not used) → 46 years / 35 years listed · dividends paid 26 fiscal years without a gap (Y from 2001, IRD from 2003) · market cap 17.85 bn baht (Y; FS 233 × 77 m) — above our 5 bn gate, small vs PTTEP 560 bn · written to manual_facts | OR26 · HIST · Y | number | high (listing month: medium) |
| D7 does management look after shareholders? | Policy "not less than 30 per cent of the net profits deduction of tax (The Company Only)" (OR25 p.89; OR26 p.110) · paid vs policy: never below 32% (IRD), 94–97% in 3 of the last 4 years · two labelled specials (FY Mar-2023, Mar-2024) · no share issue since the 2005 par split, no buyback · **Japanese parent control, related-party deals, minority treatment → section 3B** · SEC Thailand cases: none found (search "ก.ล.ต. กล่าวโทษ" + STANLY; OR25 p.97: no lawsuits or regulatory accusations) — DC-4 met at search level | IRD · OR25 · OR26 · FS26 note 29 | person | medium |
| D8a is the industry declining? | **At home, yes in volume: section 3A.** Thai vehicle production −41% from the 2013 peak, −28% from 2019; FTI cut its 2026 target to 1.45 m; 2027 forecast 1.55 m after the imported-BEV excise rise | 3A | person | medium |
| D8b what disrupts it easily, already happening? | Section 3A: Chinese EV makers taking share from Japanese customers (happening) · Japanese plant closures (Subaru 2024, Suzuki end-2025, Honda Ayutthaya 2025 — happened) · LED / ADB raises lamp value per car (happening, Stanley ADB 10% of its headlamps) · Chinese lamp makers (HASCO, Xingyu) price pressure (HEL) — no Thai lamp plant found yet · parent's focus regions are South America, India, China — not ASEAN (SEJ) | 3A | person | medium |
| D9 market leader? why can't rivals catch up? | **One of two large lamp makers in Thailand.** OR26: the local lamp industry has "only 3 main manufacturers", one comparable in size (unnamed; `guess:` Thai Koito, whose customers are Toyota, Isuzu, Nissan, Mitsubishi — MarkLines `snippet`) · advantage: Stanley technology licence, Honda car + motorcycle relationship (Honda 80.8% of Thai motorcycle registrations, Krungsri), mold/die in-house (573 m of mold sales Apr–Sep 2026) · market shares not found · four customer groups = ≈80% of sales, the largest 36.6% (FS26 note 8, CALC) | OR26 · FS26 · FSQ2 | person | medium |
| D10 cash ample? | **Yes — the strongest point.** Cash + deposits 8,958 m (117 baht/share) vs total liabilities 2,831 m, no interest-bearing debt (Y, FSQ2) · plus 1,919 m of equity investments and 1,808 m of associates (section 2.5) · but OCF − capex covered 0.73× of dividends paid in FY Mar-2025 and FY Mar-2026, 0.29× in H1 FY Mar-2027 (Y) | Y · FSQ2 | number | high |
| D11 low debt vs industry? | **Yes:** interest-bearing debt 0; total liabilities / equity 0.12–0.14 four years (FS A6, Y 0.13 at Sep 2026) · T6 not flagged · peers' figures not pulled this round | FS A6 · Y | number | high |
| D12 crises 2008 / 2011 / 2020: paid? cut? recovered? | Paid every year · 2008–09: FY Mar-2009 −6%, back to 5.30+ in FY Mar-2011 (2 years) · 2011 floods: −54%, back above 6.50 the next year · 2020 COVID: −33%, above 8.25 the next year (8.50) · recoveries were fast (1–2 years) because the cause was a one-off shock, not a market shrinking | IRD · Y | number | high |
| D13 hidden assets? | **Yes — cash and holdings worth 128.6 baht per share after all liabilities, 55% of the price** (section 2.5) · Vietnam Stanley 20% carried at 1,783 m and paid 427.9 m of dividends in Apr–Sep 2026 (24% of carrying value in one half — `guess:` market value above book) · but the cash is controlled by a board where the Japanese parent holds 43%; it is "hidden" only if paid out | Y · FSQ2 · FS26 note 31 | number+person | medium |
| D14 is today's price reasonable? | PE 9.3 on reported EPS 25.12 · **10.0 on normal EPS 23.19** · `guess:` ≈6.9 on the lamp business alone ((233 − 128.6) ÷ ≈15.2 normal EPS ex interest, ex dividend income, ex associates — tax effect ignored) · PBV 0.84 (Y BVPS 278.5) · yield 10.7% · 52-week range 186–256 → 67% · FS label "middle vs itself" (70th percentile) rests on calendar-mixed yields — not reliable · P3 "PE < 10" (weak evidence): borderline · a 20–30% fall = 163–186 baht → 13.4–15.3% on 25.00 | FS A10 · Y | number+person | medium |
| D15 what do we want to believe? | Table in section 5A (4 beliefs, each with counter-evidence + falsifier tied to a T flag) | — | person | — |
| D16 "wrong-track" flags | Section 6: state today T1 ✅ (FY Mar-2026 up) · T2 ✅ · C2 ✅ · **T3 watch** (payout 108% of normal) · **T4 lit on the cash-flow test** (0.73× two fiscal years running) but cash did not fall → not "paid from the bone" yet · T5 watch (production, Japanese share) · T6 ✅ | Y · CALC | number+person | — |
| D17 good enough to add? what concentration grows? | Facts, no recommendation: it would be the only manufacturer / auto name next to AMATA (industrial estates — whose tenants include car makers and parts suppliers in the Eastern Seaboard) and two banks · highest starting yield of all candidates (10.7% vs PTTEP 6.2, KTC 5.0) · its cut years 2012, 2015, 2021 overlap AMATA's 2015, 2020 (COVID) and the banks' 2020 · Thai car-market risk is shared with AMATA (auto tenants) and with bank / hire-purchase books (TCAP via ttb auto loans) — `guess:` on the size of that overlap · liquidity: 76.6 m shares, insiders 82.6% (Y) → small free float for monthly buying | CN · IRD · Y | person | — |
| D18 (AMATA-specific) lumpy revenue / suspicious cache EPS | Not an AMATA question; the cache check found: cache EPS column does not match cache net profit (FY Mar-2012: EPS 19.64 vs profit 727 m = 9.49; FY Mar-2025: 25.04 vs 1,388 m = 18.11) — EPS appears shifted / from another basis; dividend years merged across fiscal years (section 10) · the STANLY analogue of "lumpy land sales" is the car cycle (2.2, D5) | SC · Y | number | high |

---

## 3A. D8 — is the Thai car-lamp market in long decline? EV shift and lamp content (Must-answer 3)

### Thai vehicle production and sales (OICA / FTI)

| | 2013 | 2019 | 2024 | 2025 | Jan–Oct 2026 |
|---|---:|---:|---:|---:|---:|
| Production | 2,457,057 | 2,013,710 | 1,468,997 | 1,455,569 | 1,167,968 (−3.6% y/y) |
| Domestic sales ('000, FTI via OR26 p.81) | — | 1,008 | 573 | 621 | 572 (+15.6%) |
| Production for export | — | — | — | 956,230 (−5.2%) | 743,161 (−6.6%) |
| FTI target | | | | | 2026: 1.50 m → cut to **1.45 m** (Nation 27 Jul 2026) · 2027: ≈1.55 m (+7%) after excise on imported BEVs rises 10 → 35% from 1 Jan 2027 (Bloomberg Tax 4 Nov 2026) |

Capacity 3 m vehicles, less than half used (Nation 27 Jul 2026). Motorcycles: production 1.8–2.1 m a year 2015–2025, 1.97 m in 2025 (+4.5%); FTI 2026 forecast 2.0 m; electric motorcycles 1.3% of registrations in 2025 (OR26 FTI chart; Krungsri `snippet`).

### Who is buying: Japanese share and the EV shift

| | Value | Source + date |
|---|---|---|
| Japanese brands' share of the Thai market | 92.3% (2010) → about 76% (Jan–Oct 2024, implied) → 69.8% (Jan–Oct 2025) → 68.51% (full 2025) | Thairath `snippet` · Daily Star/ANN `snippet` · Proliance (2025 registrations) |
| Chinese brands' share | 22.58% (2025); BYD 6.86%, MG 4.03% | Proliance |
| BEV share of new sales | 11.85% (2024, 66,732) → 19.37% (2025, 120,301) → ≈31.2% (Jan–Oct 2026, 178,730, CALC) | electrive 29 Jan 2026 · Just Auto 25 Nov 2026 |
| Chinese plants | BYD Rayong 150k/yr (Jul 2024, < 50% used), MG 100k, GWM 80k, GAC Aion, Changan (2025); IEA puts Chinese BEV plant use in Thailand ≈20% | KrASIA 19 Jun 2026 · Nation 23 Apr 2025 · Automotive Logistics 18 Sep 2026 |
| Japanese plant closures / consolidations | Subaru (assembly ended 30 Dec 2024) · Suzuki Rayong (end-2025) · Honda Ayutthaya cars (2025, moved to Prachinburi) · Nissan plant 1 into plant 2 (Sep 2025) | news `snippet` (Nation, Khaosod, Paultan, Nissan TH) |
| Company's own words | Main customers (Japanese makers) face "increasingly intense competition from Chinese EV manufacturers"; FY Mar-2026 sales fell on "a still-weak economy, high household debt, tighter lending, more EVs and imported cars" | OR26 · MDA FY Mar-2026 (12 May 2026) |

### Lamp content per car

| Question | Answer | Source |
|---|---|---|
| Lamp value per vehicle | **Not found** from Koito, Stanley, Hella or Yole; market-research estimates conflict ($363 vs $175 LED-only, Ken Research `snippet`) — not used | searched 2026-12-16 |
| Global lighting market | ≈€34 bn (2024) → ≈€41 bn (2030), +3.5%/yr, driven by content per vehicle (LED, ADB, light panels); "strong price pressure, especially from the Chinese market and suppliers" | HEL p.12 (29 Jul 2025) |
| Do EVs carry more lamp value? | Only qualitative claims (more lighting content) — no number found | `snippet` (FMI, Valeo via Automotive News Europe) |
| Stanley group ADB share of its car headlamps | 9% (FY Mar-2024), 9% (Mar-2025), 10% (Mar-2026) vs an 18% target; 27% target for FY Mar-2029 | SEJ |
| Where Chinese EV plants in Thailand buy lamps | **Not found** (MarkLines, BOI news, BYD coverage); BYD buys ≈50% of parts locally (CnEVPost `snippet`); no Chinese lamp plant in Thailand found | searched 2026-12-16 |
| Thai Stanley sales split car / motorcycle / LED | **Not published** (FS26 note 8, OR26 p.94–95 checked): lamps 11,622.8 m + molds 224.5 m in FY Mar-2026; domestic 7,928.6 m vs export 3,918.7 m | FS26 · OR26 |
| Parent's view of the region | 9th mid-term plan focus regions: South America, India, China — ASEAN / Thailand not named; non-Japanese carmakers 1.8% of Stanley automotive sales (FY Mar-2026), target > 8% by FY Mar-2029; Asia/Oceania margin 18.8% | SEJ |

### D8a answer
At home, **yes, the volume base is lower and not recovering**: 2024–2026 production is ≈1.45 m a year, 41% below 2013 and 28% below 2019, while the share of Thai Stanley's Japanese customers falls by several points a year and BEVs — mostly Chinese brands — reached ≈31% of 2026 sales. Thai Stanley's sales (−22% FY Mar-2020 → Mar-2026) followed. Offsets: motorcycles (steady ≈2 m), more LED content per car (+3.5%/yr globally, HEL), molds/dies, exports (31% of revenue), associates in Vietnam / Laos. The 2027 excise rise on imported BEVs may move EV assembly into Thailand (FTI +7% forecast) — whether that helps depends on lamp sourcing, which was not found. `person`, medium confidence.

### D8b — what disrupts this business easily, and is it happening?

| Disruptor | Already happening? | Evidence |
|---|---|---|
| Chinese brands replacing Japanese customers | yes — Japanese 92% → 69% | EV table above |
| Japanese plant closures / consolidation | yes — 2024–2025 | closures above |
| Chinese lamp suppliers following Chinese carmakers | not seen in Thailand yet (no plant found); price pressure globally | HEL |
| Parent re-allocating to other regions | parent's focus is elsewhere; Thai Stanley is consolidated, so `guess:` export / mold work can be shifted either way | SEJ |
| Thai car-credit tightening (household debt) | yes — named by the company | MDA FY Mar-2026 |
| Floods / one-off shocks | yes — 2011, Oct 2026 (October production −35%) | MDA 2012 · AseanNow 25 Nov 2026 |

---

## 3B. Japanese parent control, related-party deals, minority treatment (Must-answer 4)

| Item | Fact | Source + date |
|---|---|---|
| Stanley Electric group | **42.90%** indirect (FSQ2 note 8, 30 Sep 2026); register: Stanley Electric Holding Asia-Pacific Pte (Singapore) 29.951% (SH 30 Sep 2026; 35.65% on 12 Jul 2024 per OR25 — the rest now via nominees, `guess:`) · consolidated as a subsidiary of Stanley Electric Co., Ltd. from 1 Apr 2024 after buying 3.9% for ¥2,755 m (voting 36.1% → 40.0%, "control criteria") | FSQ2 · SH · OR25 · Stanley notices 31 Oct 2023 / 26 Apr 2024 (`snippet`) |
| Thai founding family | Lee-issaranukul family + executives **29.59%** (Apichart 9.29%, Thanong 7.61%, Porntip Sethiwan 4.43%, Sittipol 1919 3.34%, …); chairman Apichart Lee-issaranukul | FSQ2 · SH |
| Free float / liquidity | insiders 82.6% (Y); foreign 38.13% vs 49% limit (SH) | Y · SH |
| Board | Stanley directors Yasuaki Kaizumi, Tomohiro Kondo; OR26 p.116: both groups > 25%, "no conflict" | OR25 p.179 · OR26 |
| **Royalty** to Stanley Electric Co., Ltd. | 5% of sales less materials imported from it: FY Mar-2022 326.40 m · Mar-2023 324.13 · Mar-2024/25 473.77 (source columns ambiguous — see note) · **Mar-2026 463.85 m = 3.9% of sales = 24% of net profit = 6.05 baht/share** · Apr–Sep 2026 223.84 m | FS26 note 29 · OR25 p.179 · FSQ2 note 8 |
| Other payments to the Stanley group FY Mar-2026 | purchases 2,408.16 m (2,672.28 m prior) · design & development 43.20 m (108.39) · technical 2.76 · training 17.82 · commission 71.62 (186.18 in FY Mar-2024) → non-purchase total ≈ **599 m = 7.8 baht/share** (CALC) | FS26 note 29 |
| Flows back | sales to Stanley group 329.67 m · dividend income from Stanley-group holdings 269.25 m (FY Mar-2026) | FS26 |
| Other related parties | purchases from director-linked companies (Sittipol, also the spare-parts dealer) 373.69 m; SAP / software licence contracts with Stanley Japan filed as connected transactions (27 Jan 2026, 12 May 2026 — titles only) | FS26 · SET notices |
| Minority treatment | audit committee: normal business, cost-plus pricing (OR26 p.200) · no complaint, lawsuit or SEC case found · dividends: Stanley group receives 42.9% of every baht paid, minorities 57.1% → a high payout serves both · the royalty is paid before profit; minorities bear 57% of it | OR26 · CALC |
| Note | OR25 shows 473.77 m for its "2024" column and FS26 shows 473.77 m for FY Mar-2025; if the OR25 columns are shifted, the step 324 → 474 m happened in FY Mar-2025, the first year of consolidation — **not resolved** | — |

Reading (facts): the parent's take before profit (≈599 m) is about a third of the dividend bill at 25.00 (1,916 m). The payout step-up after FY Mar-2022 benefits all holders equally. What a minority holder cannot control: royalty rate, transfer prices, where new programmes are built, and the payout level. `guess:` the main tail risk for minorities is a tender offer / delisting at a price near book by the parent (no such plan found).

---

## 4. Dividend vs cost — facts only (the 7–12% target is a direction; no verdict)

### 4.1 Earnings-based growth scenarios (ours, not Niwes; for Art to confirm → config)

Rule applied (deep-dive.md): forward growth = normal-EPS growth; dividend growth from payout widening does not count; abnormal base years excluded. Payout is now ~100% of normal profit, so **DPS can grow only as fast as normal EPS**.

| Window (FY ending Mar) | Base → end | CAGR | Base year normal? |
|---|---|---:|---|
| Normal EPS FY Mar-2023 → Mar-2026 (3 y) | 22.74 → 23.19 | **0.6%** | yes |
| Reported EPS FY Mar-2016 → normal Mar-2026 (10 y) | 17.00 → 23.19 | **3.1%** | base FY Mar-2016 = 2 years after the 2014 car-market drop (low base, flatters) |
| Reported EPS FY Mar-2013 → normal Mar-2026 (13 y) | 21.18 → 23.19 | 0.7% | base = first-car boom (high base) |
| Reported EPS FY Mar-2011 → normal Mar-2026 (15 y) | 18.64 → 23.19 | 1.5% | roughly normal |
| Reported EPS FY Mar-2019 → normal Mar-2026 (7 y) | 25.81 → 23.19 | **−1.5%** | yes (pre-COVID, production 2.17 m) |
| Sales FY Mar-2013 → Mar-2026 | 11,335 → 11,847 m | 0.3% | — |
| Sales FY Mar-2020 → Mar-2026 | 15,150 → 11,847 m | −4.0% | peak base |
| Thai vehicle production 2013 → 2025 / 2019 → 2025 | — | −4.3% / −5.3% per year | OICA |
| H1 FY Mar-2027 normal EPS vs a year earlier | 12.89 → 11.76 | −9% | half-year |
| Fact sheet A3 as printed: 5 y 11.7% · 10 y 4.4% | — | — | built on the cache EPS column that does not match cache profit (section 10) — **not usable** |

Scenarios (per year, base FY Mar-2026 normal EPS 23.19, 5–20 years):

| Case | Normal-EPS growth | Why this number | What has to be true |
|---|---:|---|---|
| Bad | **−3%** | Thai production keeps falling 3–5%/yr (2013→25 −4.3%/yr) and Japanese customers keep losing share; 2019 → 2026 record −1.5%/yr even with restructuring gains; H1 FY Mar-2027 −9% | Chinese brands source lamps elsewhere; no new export programmes |
| Mid | **0%** | Normal EPS flat 22.5–23.2 for four years; content-per-car gains (+3.5%/yr globally) offset volume loss; 15-year record 1.5%, 13-year 0.7% | production ≈1.45–1.55 m, Japanese share stabilises near 65–70%, motorcycles steady |
| Good | **+3%** | 10-year record 3.1% (from a low base); 2027 excise pushes EV assembly local and some of it buys from Thai Stanley; LED / ADB content; mold exports | production back above 1.6 m with Thai Stanley on Chinese or new programmes |

All three sit under our 10% ceiling. The fact sheet's mechanical 4.4 / 7.2 / 10% (used in the round-2 candidates read "growth 15%/yr") is replaced. A negative bad case is used because the base business has shrunk for six years; the fact sheet's mechanical rule floors at 0.

### 4.2 Lump at today's price (yield = DPS of that year ÷ cost; CALC)

Base A = normal EPS 23.19 at 100% payout (main) · Base B = FY Mar-2026 DPS 25.00 held · Base C = payout back to 75% of normal (17.39, the FY Mar-2025 level).

| Case | g | Base | Year 5 DPS | @233.00 | @186.40 (−20%) | @139.80 (−40%) | Year 10 DPS | @233 | Year 15 DPS | @233 | Year 20 DPS | @233 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad | −3% | A | 19.91 | 8.5% | 10.7% | 14.2% | 17.10 | 7.3% | 14.69 | 6.3% | 12.61 | 5.4% |
| Mid | 0% | A | 23.19 | 10.0% | 12.4% | 16.6% | 23.19 | 10.0% | 23.19 | 10.0% | 23.19 | 10.0% |
| Good | +3% | A | 26.88 | 11.5% | 14.4% | 19.2% | 31.17 | 13.4% | 36.13 | 15.5% | 41.88 | 18.0% |
| Bad | −3% | B | 21.47 | 9.2% | 11.5% | 15.4% | 18.44 | 7.9% | 15.83 | 6.8% | 13.59 | 5.8% |
| Mid | 0% | B | 25.00 | 10.7% | 13.4% | 17.9% | 25.00 | 10.7% | 25.00 | 10.7% | 25.00 | 10.7% |
| Good | +3% | B | 28.98 | 12.4% | 15.5% | 20.7% | 33.60 | 14.4% | 38.95 | 16.7% | 45.15 | 19.4% |
| Bad | −3% | C | 14.93 | 6.4% | 8.0% | 10.7% | 12.82 | 5.5% | 11.01 | 4.7% | 9.46 | 4.1% |
| Mid | 0% | C | 17.39 | 7.5% | 9.3% | 12.4% | 17.39 | 7.5% | 17.39 | 7.5% | 17.39 | 7.5% |
| Good | +3% | C | 20.16 | 8.7% | 10.8% | 14.4% | 23.37 | 10.0% | 27.09 | 11.6% | 31.41 | 13.5% |

### 4.3 Monthly DCA — 10 / 15 / 20-year yield on all money invested

Same function as the fact sheet (`dca_yoc`, scripts/fact_sheet.py): equal money every month; yield = dividend received in year N ÷ all money put in by then. (A) buy 10 years then hold (fact-sheet rule); (B) keep buying every month through year N (the owner's 10–20-year plan). Each cell = **price grows with DPS / price flat**. Uneven monthly amounts (owner's real pattern) are not modelled. With g < 0 "price grows with DPS" means the price falls with the DPS.

**STANLY, base A (23.19):**

| Case | g | Year 5 | Year 10 (A = B) | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---|---|---|---|---|---|
| Bad | −3% | 9.2% / 8.5% | 8.6% / 7.3% | 7.4% / 6.3% | 8.0% / 6.3% | 6.3% / 5.4% | 7.4% / 5.4% |
| Mid | 0% | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% |
| Good | +3% | 10.7% / 11.5% | 11.6% / 13.4% | 13.4% / 15.5% | 12.5% / 15.5% | 15.6% / 18.0% | 13.6% / 18.0% |

**STANLY, base B (25.00):** bad 9.2/7.9 (y10) · 7.9/6.8 (y15 A) · 8.6/6.8 (y15 B) · 6.8/5.8 (y20 A) · 8.0/5.8 (y20 B) — mid 10.7% flat everywhere — good 12.5/14.4 · 14.5/16.7 · 13.5/16.7 · 16.8/19.4 · 14.6/19.4.
**STANLY, base C (17.39):** bad 6.4/5.5 (y10) · 4.7/4.1 (y20 A) — mid 7.5% everywhere — good 8.7/10.0 (y10) · 11.7/13.5 (y20 A).

**Side by side — mid case of each (STANLY close 2026-12-15; peers close 2026-12-11; peer numbers recomputed by CALC with each stock's config / book mid rate and equal CN section 4 exactly):**

| | Price | Base DPS | Yield today | Mid growth (basis) | Year 10 | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---:|---:|---|---|---|---|---|---|
| **STANLY base A** | 233.00 | 23.19 (normal) | 10.0% | 0% (this book) | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% | 10.0% / 10.0% |
| STANLY base B | 233.00 | 25.00 | 10.7% | 0% | 10.7% / 10.7% | 10.7% / 10.7% | 10.7% / 10.7% | 10.7% / 10.7% | 10.7% / 10.7% |
| STANLY bad (A, −3%) | 233.00 | 23.19 | 10.0% | −3% | 8.6% / 7.3% | 7.4% / 6.3% | 8.0% / 6.3% | 6.3% / 5.4% | 7.4% / 5.4% |
| STANLY good (A, +3%) | 233.00 | 23.19 | 10.0% | +3% | 11.6% / 13.4% | 13.4% / 15.5% | 12.5% / 15.5% | 15.6% / 18.0% | 13.6% / 18.0% |
| PTTEP | 141.00 | 8.75 | 6.2% | 3% | 7.2% / 8.3% | 8.4% / 9.7% | 7.8% / 9.7% | 9.7% / 11.2% | 8.5% / 11.2% |
| KTC | 35.20 | 1.77 | 5.0% | 4% | 6.2% / 7.4% | 7.5% / 9.1% | 6.9% / 9.1% | 9.1% / 11.0% | 7.6% / 11.0% |
| AMATA (held) | 24.50 | 1.10 | 4.5% | 5% | 5.8% / 7.3% | 7.4% / 9.3% | 6.6% / 9.3% | 9.4% / 11.9% | 7.6% / 11.9% |
| BBL (held) | 179.00 | 10.00 | 5.6% | 2.5% | 6.3% / 7.2% | 7.2% / 8.1% | 6.8% / 8.1% | 8.1% / 9.2% | 7.2% / 9.2% |
| TCAP (held) | 76.75 | 3.50 | 4.6% | 4% | 5.6% / 6.8% | 6.8% / 8.2% | 6.2% / 8.2% | 8.3% / 10.0% | 6.9% / 10.0% |

Reading (facts): STANLY's figures are the highest at year 10 and 15 in every case including its bad case, because the starting yield (10.0–10.7%) is about double the others'; at year 20 its bad case (6.3 / 5.4%, pattern A) falls below every peer's mid. The table assumes the payout stays near 100%; base C (payout 75%) brings STANLY's mid to 7.5% — still at or above every peer's year-10 mid.

### 4.4 What the smooth line hides — the car cycle (stress, not a scenario)

| If the year looks like… | DPS then | % of 233.00 | Basis |
|---|---:|---:|---|
| FY Mar-2012 (floods) | 3.00 | 1.3% | actual at 36.6% payout |
| FY Mar-2021 (COVID, production −29%) | 5.50 | 2.4% | actual at 44% payout |
| `guess:` a COVID-size profit fall (−47%) at today's ~100% payout | ≈12.3 | 5.3% | 23.19 × 0.53 |
| `guess:` same fall, board holds 25.00 from cash | 25.00 | 10.7% | cash covers 4.7 years at zero profit; would cost ≈1,000 m a year |
| FY Mar-2025 (restructuring year) | 12.00 | 5.2% | actual |

### 4.5 Numbers still unknown that would move the answer
- FY Mar-2027 final dividend (board ~May 2027, XD ~Jul 2027) — whether the payout stays near 100% with H1 normal EPS −9%
- Whether the 2027 imported-BEV excise brings Chinese EV assembly that buys from Thai Stanley
- Car / motorcycle / LED split of sales; customer names and shares
- Market value of the unlisted Stanley-group holdings and Vietnam Stanley

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (all odds = `guess:`; "temporary" = dividend back within ≤5 years; "permanent" = X1)

| # | Cause | 10-yr odds | Damage to DPS | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | Payout falls back from ~100% toward the 40–75% of recent years | guess: 50% | −25% to −60% (25.00 → 10–19) | permanent as a level, not a business failure | 20 years at 32–44% (IRD); FY Mar-2025 75%; H1 interim 68% of company-only profit |
| 2 | Japanese customers keep losing share to Chinese EVs; Thai production stays ≈1.4–1.5 m or lower | guess: 60% | normal EPS −2 to −5%/yr | permanent, gradual | section 3A; sales −22% in 6 years |
| 3 | A shock year (flood, pandemic, credit squeeze) | guess: 60% (2011, 2020, Oct 2026 flood) | −33 to −54% for 1–2 years | temporary | section 2.1 |
| 4 | Parent decisions: royalty / fees up, programmes moved, tender offer near book | guess: 15% | 5–25% of profit, or forced exit at a low price | permanent | section 3B |
| 5 | Dividend income from Stanley-group holdings falls back (273.9 → ~128 m) | guess: 40% | −2 baht EPS | temporary | section 2.3 |
| 6 | Chinese lamp makers enter Thailand with their carmakers | guess: 30% | price pressure on 2/3 of sales | permanent | HEL; no Thai plant found yet |

Normal cycle vs wrong track: normal = DPS cut in a year when Thai production fell ≥15% or a named shock hit, normal profit still positive, cash still > 5 bn → H2 "temporary, do nothing" · wrong track = normal EPS down two years running with production flat or up (share loss), or DPS cut while profit is flat (payout policy change), or cash falling with dividends > OCF − capex → X1.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "A 10.7% yield from a debt-free company with 117 baht of cash per share is a safe income" | FY Mar-2026 DPS = 108% of normal EPS; OCF − capex 0.73× dividends paid two fiscal years running and 0.29× in H1 FY Mar-2027 (Y, 2026-12-16); 20 years of 32–44% payout and five cuts ≥10% (IRD) | FY Mar-2027 full DPS < 25.00 and FY Mar-2028 lower again (**T1**) · cash + deposits below 7,000 m with dividends > OCF − capex (**T4**) |
| B2 | "The plant restructuring lifted profit for good (FY Mar-2026 +38.7%)" | Normal EPS 22.74 / 22.53 / 22.47 / 23.19 — flat; the jump was the end of the 317 m merger charge plus +146 m dividend income (section 2.3); H1 FY Mar-2027 normal EPS −9%, gross margin 22.9 → 22.1% (ANQ2, 29 Oct 2026) | FY Mar-2027 normal EPS < 22.0 (**T3**) · year-10 yield on cost in the mid case recomputed below the system line (**T2 / C2**) |
| B3 | "Japanese carmakers will keep making cars in Thailand and Thai Stanley grows with them" | Production −41% from 2013; Japanese brands 92.3% → 68.5%; BEV ≈31% in 2026; Subaru, Suzuki, Honda Ayutthaya closed (section 3A); parent's 9th plan focuses on South America, India, China (SEJ) | Thai production < 1.40 m in 2026 or 2027, or Japanese share < 60% (**T5**) · STANLY sales < 11,000 m for a fiscal year (**T5 / T3**) |
| B4 | "Japanese parent control protects minorities and keeps the payout high" | Royalty = 24% of net profit; non-purchase payments ≈599 m (FS26 note 29); the payout step-up coincided with consolidation — a policy choice that can reverse; insiders 82.6% leave a thin float (Y) | Payout on company-only profit back below 60% with cash still rising (**T3** — policy, not business) · royalty rate above 5% or new fee lines (**T3**) · tender offer / delisting announcement (outside T1–T6 → open a review at once) |

"Niwes holds it / a guru holds it": not claimed by anyone in our sources — nothing to test.

---

## 6. "Wrong-track" flags T1–T6 for an auto-lamp maker (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS down how many years | Full fiscal-year DPS (interim + final, April–March) vs prior FY — never calendar sums | DN after the May board meeting | FY Mar-2026 25.00 vs 12.00 → ✅ · FY Mar-2027 interim 10.00 > 8.00 | down 1 year > 25% | down 2 FYs running **and** Thai production not down ≥15% | B1 |
| T2 yield on cost year 10 (mid case) | DPS FY Mar-2036 ÷ cost at the agreed mid growth | FS A4 after config entry (and after the year-mapping fix) | 23.19 ÷ 233.00 = 10.0% at 0% → ✅ (FS prints 17.2% at a mechanical 7.2% on a wrong base) | < 7% in the mid case (system line; target is a direction) | < 5% in the good case | B2 |
| C2 year-5 yield on today's price | DPS FY Mar-2031 ÷ 233.00, mid case | FS A4 | 10.0% → ✅ | < 5% in the mid case | < 5% in the good case | B2 |
| T3 why did the dividend fall | (a) normal EPS (section 2.3 method) (b) payout on normal and on company-only profit (c) dividend income / FX / restructuring items (d) royalty rate | MD&A + statements each quarter | normal EPS 23.19 (+3%) · payout 108% of normal · H1 normal EPS −9% → **watch** | normal EPS down > 15% in a year with production down < 10% | normal EPS below 22.0 two FYs · or payout cut below 60% while profit is flat | B2, B4 |
| T4 paid from real cash | dividends paid vs OCF − capex (full FY) + cash and deposits | Y annual cash flow | FY Mar-2025 0.73× · FY Mar-2026 0.73× → **lit on the two-year test**, but cash + deposits rose 8,947 → 9,312 m → not "paid from the bone" yet | < 1× with cash + deposits down | cash + deposits < 7,000 m | B1 |
| T5 industry / customers | Thai production and domestic sales (FTI), Japanese brand share, BEV share, STANLY sales | FTI monthly, MD&A | 2026 Jan–Oct −3.6% · Japanese 68.5% (2025) · BEV ≈31% · sales FY Mar-2026 11,847 m → **watch** | production < 1.40 m in a calendar year · STANLY sales down 3rd FY running | Japanese share < 60% and STANLY sales < 11,000 m | B3 |
| T6 debt vs peers | interest-bearing debt (0) and total liabilities / equity (0.13) | Y / FS A6 | ✅ | any interest-bearing debt to fund dividends | debt rising with T4 | B1 |

Combination rule (niwes-principles section 4): T1 or T2 triggered **and** T3 / T4 / T5 pointing to permanent → open an "adjust portfolio" review · triggered but T3–T5 say temporary (shock year) → hold (H2) · no auto-sell · every belief has a flag and every flag a belief (B1 ← T1 T4 T6 · B2 ← T2 C2 T3 · B3 ← T5 · B4 ← T3).

Next dates: FTI monthly production (late each month) · Q3 FY Mar-2027 results (~Feb 2027) · FY Mar-2027 results + final dividend (~May 2027, XD ~Jul 2027) · imported-BEV excise from 1 Jan 2027.

---

## 7. Is today's price cheap or expensive (for the cash-for-bargains pocket — not a quality judgement)

| Measure | Today 233.00 (close 2026-12-15) | Own history | Reading |
|---|---:|---|---|
| PE on reported EPS 25.12 | 9.3 (FS 9.3 on cache 25.04; Y trailing 9.7 on 24.06) | FS year-end PE rows use the misaligned cache EPS → not shown | — |
| PE on normal EPS 23.19 | 10.0 | — | borderline for P3 "PE < 10" (weak evidence) |
| PE on the lamp business ex cash and holdings | `guess:` ≈6.9 | — | — |
| PBV | 0.84 (Y BVPS 278.5) | FS year-end 0.69–1.36 (2016–2025) | lower-middle |
| Yield on FY Mar-2026 DPS 25.00 | 10.7% | FS year-end yields 2.3–10.8% are calendar sums — not comparable | — |
| 52-week position | 186–256 → 67% (Y) | — | upper-middle |

A 20–30% fall = 163–186 baht: 13.4–15.3% on 25.00, ≈ 1.3–1.4× the net cash + holdings per share. The fact-sheet rule gives no "cheap" trigger today (and its percentile is built on mixed years).

---

## 8. Weight — what a position would carry (not held; no weight proposed)

Per 100,000 baht bought at 233.00 (429 shares): FY Mar-2026 dividend 10,725 baht/yr; on normal-supported 23.19: 9,949 baht/yr.

| If STANLY … | Effect per 100,000 baht | Happened before? |
|---|---|---|
| DPS −33% (as FY Mar-2021) | 10,725 → 7,180/yr | yes — COVID |
| DPS −54% (as FY Mar-2012) | 10,725 → 4,930/yr | yes — floods |
| payout back to 44% of normal EPS (FY Mar-2022 level) | 10,725 → 4,380/yr | yes — the level until 2022 |
| price back to the 52-week low 186 | 100,000 → 79,800 | yes — within the last year |

Thin float (insiders 82.6%): monthly buying of small amounts is possible but the order book is shallow (`guess:`; daily volume not pulled).

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | Fiscal-year end not December | Y `lastFiscalYearEnd` = 31 Mar | group dividends by the company's fiscal year (interim XD Nov of FY start + final XD Jul after FY end), not by calendar / "XD before July = previous year" | FY "2025" = 12.00 + 8.00 mixes two FYs; FS 2011 = 6.50 + 3.00 hides the FY Mar-2012 −54% cut; FS "2007" and "2012" rows missing → "paid 13 years without a gap" (real: 26) |
| 2 | Cache EPS column vs cache net profit | SC | check EPS × shares ≈ net profit ±10%; else ⛔ and use profit ÷ shares | FY Mar-2025 EPS 25.04 vs profit 1,388 m (18.11); FY Mar-2012 19.64 vs 9.49 → A3 11.7% / 4.4% and the A4 scenarios are built on wrong EPS |
| 3 | Latest fiscal year missing from the cache | SC has FY Mar-2025 as "2025"; FY Mar-2026 (filed May 2026) absent | pull the latest annual from Y when the cache lags | T4 checked 2024–2025 only and missed FY Mar-2026 0.73× |
| 4 | Par split before 2005 | IRD total-paid column | scale per-share history by total paid ÷ shares | the "2004 −50%" cut is a split |
| 5 | Specials | DN 2023, 2024 | `special_dividends` entries (below) | ordinary dividend rose in FY Mar-2025 while the headline fell 40% |
| 6 | Payout on normal profit near 100% | — | print headroom on normal EPS, not reported | FS "EPS can fall 20.1%" — real headroom 0% |
| 7 | DCA with negative growth | fact_sheet rule floors bad case at 0 | allow negative bad case from config | shrinking businesses look safe |

---

## 10. Where the fact sheet / cache was wrong or has been replaced (no earlier STANLY book exists)

| # | Fact sheet / cache of 2026-12-16 | This book | Type |
|---|---|---|---|
| 1 | A1: FY2025 DPS 20.00, FY2026 "27 incomplete" | FY Mar-2025 12.00 · FY Mar-2026 **25.00** (8 + 17) · FY Mar-2027 interim 10.00 | year mapping |
| 2 | A1: FY2011 9.50, no FY2012 row | FY Mar-2011 6.50 · FY Mar-2012 3.00 (−54%) | year mapping |
| 3 | A1: "paid 13 years without a gap" | 26 fiscal years without a gap (Y 2001–2026, IRD 2003–2026) | follows from #1–2 |
| 4 | A2: 4 cuts ≥10% = 2004, 2014, 2015, 2021 | 2004 is a par split; real cuts = FY Mar-2012, 2014, 2015, 2021 (+ 2025 headline, specials ending) | year mapping / par |
| 5 | A5: EPS 2025 25.04 next to net profit 1,388 | FY Mar-2025 EPS 18.11; FY Mar-2026 25.12; whole EPS column inconsistent with profit | data error |
| 6 | A12: payout 2025 80% | FY Mar-2025 66% of reported (12.00 / 18.11); FY Mar-2026 99.5% of reported, 108% of normal | follows from #1, #5 |
| 7 | A3/A4: scenarios 4.4 / 7.2 / 10% | −3 / 0 / +3% on normal EPS 23.19 | method |
| 8 | A5 tail: "EPS can fall 20.1% before payout hits 100%" | 0% on normal EPS | follows from #6 |
| 9 | T4 ✅ (2024 2,048 vs 1,532; 2025 1,185 vs 1,532) | FY Mar-2025 1,125 vs 1,532 and FY Mar-2026 1,118 vs 1,532 → two years < 1× (cash rose) | missing year |
| 10 | Candidates table CN section 5: "yield 8.4%, growth 15%/yr" | yield 10.7% on the real FY DPS; earnings growth ≈0% | method |

---

## ค่าที่ต้องจดลง config

Head writes these into config.json (`normal_eps` and `holdings.growth_scenarios`); this job did not edit config.json. Year keys follow the cache convention for this stock (cache "2025" = FY ending 31 Mar 2025 — net profit 1,388 m matches). After entry run `fact_sheet.py STANLY --refresh`; note the fact sheet will still apply the rates to its mis-grouped "FY2025" DPS 20.00 until item 1 of section 9 is fixed — the correct base is FY Mar-2026 (25.00 paid; 23.19 normal-supported). Suggested `special_dividends` entries (not in the block, shape unknown to this job): FY Mar-2023 10.00 and FY Mar-2024 10.00 (DN 19 May 2023, 17 May 2024).

```json
{
  "normal_eps": {
    "STANLY": {
      "2026": 23.19,
      "2025": 22.47,
      "2024": 22.53,
      "2023": 22.74,
      "_source": "research/stanly-deep-dive-2026-12-16.md section 2.3 - fiscal year ends 31 March (key 2026 = FY 1 Apr 2025 - 31 Mar 2026). Normal profit = reported net profit (equity method) minus FX gain/loss, plus the FY Mar-2025 plant-merger cost 317.49 m (incl. impairment 218.43 m, MD&A 24 Apr 2025), minus FY Mar-2026 dividend income above the prior year (273.93 - 128.30 = 145.63 m); pre-tax amounts, tax effect not adjusted. Reported EPS 22.78 / 22.93 / 18.11 / 25.12 on 76.625 m shares (audited statements FY Mar-2026 approved 2026-05-12; One Report FY Mar-2025 / Mar-2026). Cache EPS column (e.g. 25.04 for 2025) does not match cache net profit - do not use",
      "_as_of": "2026-12-16"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "STANLY": {
        "bad": -0.03,
        "mid": 0.0,
        "good": 0.03,
        "source": "research/stanly-deep-dive-2026-12-16.md section 4.1 - earnings-based from FY Mar-2026 normal EPS 23.19: normal EPS flat 22.5-23.2 over FY Mar-2023..2026 (0.6%/yr); FY Mar-2019 -> 2026 -1.5%/yr; 10-yr 3.1% from a low FY Mar-2016 base; Thai vehicle production -4.3%/yr 2013-2025 (OICA/FTI), Japanese brand share 92% (2010) -> 69% (2025), BEV ~31% of 2026 sales. bad = volume and share loss continue; mid = content gains offset volume loss; good = 10-yr record repeats. Payout is ~100% of normal EPS, so DPS cannot outgrow EPS. Base DPS should be the FY Mar-2026 dividend (25.00 paid, 23.19 normal-supported), not the fact sheet's calendar-grouped 20.00",
        "as_of": "2026-12-16"
      }
    }
  }
}
```

STANLY is not held: `holdings.costs` has no entry and none is proposed.

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows (D3 and D18 answered as not applicable with the equivalent check done); D8 expanded in 3A, D7 in 3B
- D1 normal EPS with what was removed and why: FY Mar-2026 23.19 vs reported 25.12 — FX +2.64 m and dividend income +145.63 m above prior year (section 2.3)
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: 19.91 / 23.19 / 26.88 (FY Mar-2031) at −3 / 0 / +3%; five obstacles
- D15 ≥2 beliefs with sourced counter-evidence and falsifier tied to a T flag: 4 beliefs in 5A
- Must-answer 1 (cuts and causes): section 2.1 cuts table · Must-answer 2 (payout 80% sustainable?): section 1 item 3, 2.4, D4, 4.2 bases B / C · Must-answer 3 (car production, EV, lamp content): section 3A (lamp value per car: not found + where looked) · Must-answer 4 (parent control, related parties, minorities): section 3B
- DCA 10 / 15 / 20 years, bad / mid / good, price grows / flat, next to PTTEP, KTC, AMATA, BBL, TCAP mid: section 4.3
- Config JSON block: above, parses as JSON (checked with `json.loads` after writing)
- Owner's 7–12% target: numbers reported only; no sentence concludes whether it is reached
- Files written: research/stanly-deep-dive-2026-12-16.md (this file) · data/manual_facts/STANLY.json · closing-price date used: 2026-12-15 (233.00)
