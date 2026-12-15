# BDMS deep dive 2026-12-14 — "buy this every month for 10–20 years: is it on the right track?"

- Created 2026-12-14 · job job-02-dd-bdms (desk xd73) · Niwes leg · **not held** — candidate for the 4th stock (plan: AMATA · BBL · TCAP + 1 new + 5% cash, monthly buying 1–2 times, uneven amounts, regardless of price, 10–20 years — F4 F7 F8)
- Reference price **20.90 baht = close of 2026-12-11** (fact sheet FS; yahoo closes 8–11 Dec 2026: 21.20 / 20.85 / 20.90; 14 Dec intraday 20.80 not used)
- Latest statements used: Q3/2026 (9M to 30 Sep 2026, MD&A dated 16 Nov 2026)
- Format follows the 10-section layout of research/amata-deep-dive-2026-10-19.md (layout only). Growth rates are earnings-based (normal EPS), base year stated for every rate. The owner's 7–12% target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether it is reached. No buy / sell order (R6)
- Every Niwes reference = docs/niwes-principles.md (codes C/Q/P/H/X · T1–T6 · D1–D18). Niwes never spoke about BDMS in that file; every judgement here is ours, standing on his general rules
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · "not found" where a source was looked for and not reached

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/xd73/facts/BDMS_2026-12-14.md` (price 20.90, close 2026-12-11) — A1–A12, flags | FY2025 + FY2026 interim | 2026-12-14 |
| Y | yahoo via yfinance (`_desk/maxmahon/xd73/files/bdms_probe.py` → `bdms_probe_out.txt`) — annual 2022–2025, quarterly to Q3/2026, dividends, prices, peers BH / BCH / CHG / PR9 / RAM / THG | Q3/2026 (30 Sep 2026) | 2026-12-14 |
| SC | Screener cache `data/screener_cache/2026-12-14/BDMS.BK.json` (`yearly_metrics`, thaifin/SETSMART) 2010–2025 | FY2025 | 2026-12-14 |
| MD3 | Company MD&A 3Q26 https://bdms.listedcompany.com/misc/mdna/20261117-bdms-mdna-3q2026-en.pdf (9 pages) | 30 Sep 2026 (dated 16 Nov 2026) | 2026-12-14 |
| FH | Company Financial Highlights sheets https://investor.bdms.co.th/storage/downloads/financial-highlights/financial-highlights-3q2026-en.pdf and `…-4q2025-en.pdf` — core profit vs net profit 2021–9M26, payout ratio | 9M26 / FY2025 | 2026-12-14 |
| ND | Notice of Dividend Payment 20 Apr 2026 and 21 Apr 2025 (investor.bdms.co.th/storage/downloads/notice-of-dividend/20260420-… and 20250421-…-en.pdf) | FY2025 / FY2024 | 2026-12-14 |
| IRD | investor.bdms.co.th/en/shareholder/dividend-policy-payment — policy sentence + payment table FY2003–1H2026 | 24 Sep 2026 payment | 2026-12-14 |
| FAQ | investor.bdms.co.th/en/faq — dividend policy wording ("consolidated") | — | 2026-12-14 |
| OR | 56-1 One Report 2025 (English) https://bdms.listedcompany.com/misc/one-report/bdms-one-report-2025-en.pdf — 198 PDF pages, text extracted with pypdf; page = PDF page index (printed page ≈ index − 2) | FY2025 | 2026-12-14 |
| AP25 | Analyst presentation 4Q2025 (4 Mar 2026) bdms.listedcompany.com/misc/PRESN/20260304-bdms-analyst-presentation-4q2025.pdf | FY2025 + Jan 2026 | 2026-12-14 |
| AP26 | Analyst presentation 3Q2026 (18 Nov 2026) …/PRESN/20261118-bdms-analyst-presentation-3q2026.pdf | 9M26 + Oct / 1–14 Nov 2026 | 2026-12-14 |
| AP21 | Analyst presentation 4Q2021 (1 Mar 2022) …/PRESN/20220301-bdms-analyst-presentation-4q2021.pdf — core profit and non-recurring items 2020–2021 | FY2021 | 2026-12-14 |
| SH | investor.bdms.co.th/en/shareholder/major-shareholder — top 10 as of 11 Mar 2026 | 2026-03-11 | 2026-12-14 |
| LH | LH Bank Business Research, private-hospital industry note dated 18 Aug 2026 (PDF, Thai) https://www.lhbank.co.th/getattachment/adac6b5f-bada-4f15-85fc-6738fd224caa/economic-analysis-Industry-Outlook-2026-Private-Hospital-2026 — industry revenue, hospitals, beds, bed share, OPD/IPD visits, listed-company table, outlook | FY2025 + 1H2026 + 7M2026 | 2026-12-14 |
| KH1 | kaohooninternational.com/markets/578411 (published 2026-03-05) — 2026 guidance, capex, broker view | Mar 2026 | 2026-12-14 |
| KH2 | kaohooninternational.com/?p=594861 (published 2026-11-17) — brokers on 3Q26 (DBS, Morgan Stanley, HSBC) | Q3/2026 | 2026-12-14 |
| ISX | InnovestX Café Invest note 2026-11-17 innovestx.co.th/cafeinvest/en/articles/bdms-earnings-20261117-en | Q3/2026 | 2026-12-14 |
| NT1 | nationthailand.com/health-wellness/40066609 (2026-05-25) — Q1/2026 results of listed hospitals | Q1/2026 | 2026-12-14 |
| NT2 | nationthailand.com/health-wellness/40056407 (2025-10-06) — licensed private hospitals 2022–2024, clinics, medical inflation claim, aged-society statement | 2024 | 2026-12-14 |
| NT3 | nationthailand.com/health-wellness/40063658 (2026-03-13) — ≈14 million people aged 60+; medical-hub policy | 2026 | 2026-12-14 |
| NT4 | nationthailand.com/health-wellness/40050602 (2025-05-29) — 2025 industry revenue projection +5.6% | 2025 forecast | 2026-12-14 |
| WS | Web-search result summaries only (pages **not** opened): BDMS 4Q18 analyst presentation mirror (sambuz) — core profit 2017 8,021 / 2018 9,918, gain 2,195 million on partial sale of Bumrungrad (BH) in 2017, 727 million tax on disposal of RAM in 4Q18 · BDMS 1Q19 report — RAM gain 6,094 million net of tax; 2019 core profit 10,053, non-recurring 5,464 · SEC news SECID=7302 + Bangkok Post / Bloomberg Jan 2019 — civil sanction on Prasert, Poramaporn and one other for Bangkok Airways share trading · Bangkok Post / Nation 2019 — medicines and medical services put on the price-control list, drug-price display | — | 2026-12-14 |

Unreachable / not found this round: company MD&A for 4Q2025 as a separate PDF (5 guessed file names → 404; the same content is in OR p.94–98) · 4Q2018 / 4Q2019 analyst decks on the company site (the list page returns only 2021+) → 2017–2019 core profit stays at WS level · Krungsri Research private-hospital outlook 2026–28 (page returned 958 bytes, no content) · TRIS rating report page (404; the rating itself is in MD3) · count of foreign patients / medical tourists for 2025–26 from an official source: **not found** (searched Krungsri, Nation, LH Bank note) · current status of medical price regulation in 2026: **not found** beyond the 2019 measures.

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% direction is not judged):**

1. **The 4.8% yield contains a one-time special dividend.** FY2025 DPS 1.00 = interim 0.35 + final 0.65, and the final is "normal dividend 0.40 + **special dividend 0.25**" (ND 20 Apr 2026, FH note 4, OR p.13, AP25 p.8). Ordinary DPS FY2025 = **0.75**, the same as FY2024 → ordinary yield **3.6%** at 20.90 (yahoo's own `dividendRate` is 0.75 / 3.59%). The FY2026 interim was again 0.35 (IRD) — no sign yet that 1.00 is the new level.
2. **The 1.00 was 100% of profit and more than the free cash.** Payout 100.3% (FH); FY2025 cash after investment 12,023 million vs 15,890 million paid in 2026 for it; in 9M26 interest-bearing debt rose 17,487 → 22,079 million and net debt 3,158 → 7,279 million (Y, MD3). Still a very strong balance sheet (interest-bearing debt / equity 0.2, TRIS AA+ stable, MD3).
3. **Earnings are normal and clean.** FY2025 normal EPS **1.02** (company "adjusted net profit" 16,187 million ÷ 15,892 million shares) vs reported 1.00; removed: 339 million after-tax one-offs (Hat Yai flood, actuarial provisions, write-offs — OR p.95, p.98). No loss year in 16 years of data (FS A5).
4. **Long-run earnings growth 7–9%/yr, but the last two years are flat.** Core profit CAGR FY2017→25 9.2% · FY2018→25 7.2% · FY2019→25 8.3% · reported EPS FY2015→25 7.0%. Recent: FY2024→25 +2.4%, 9M26 −3% YoY (Q3/26 alone +5%), 2026 revenue guidance +2–4% (KH1, ISX). We use **2 / 5 / 8%** as bad / mid / good (section 4.1), not the fact sheet's mechanical 7 / 8.5 / 10%.
5. **C3 test (year-5 dividend ≥5% of today's price = 1.045 baht):** on the ordinary base 0.75 with payout held ≈74% → FY2030 DPS 0.83 / **0.96** / 1.10 = 4.0% / **4.6%** / 5.3% — reached only in the good case; needs 6.9%/yr. If the board keeps paying 100% of profit (base 1.00) → 1.10 / 1.28 / 1.47 = 5.3% / 6.1% / 7.0% — reached in every case, but that is a payout assumption, not growth (section M1).
6. **Dividend growth since 2018 is mostly payout, not earnings.** Payout of core EPS: 51–53% (FY2015–18) → 74–78% (FY2022–25) → 98% with the special. Dividend 10-year CAGR 14.4% vs EPS 7.0% (FS A3). The payout lever is now used up (section M2).
7. **The two cuts ≥10% were not business failures.** FY2018 (−11%): payout stayed 55% of reported profit, and FY2017 profit had a 2,195 million gain on selling BH shares. FY2021 (−18%): the 0.55 of FY2019–20 came from the RAM sale gain and was held through COVID at 121–145% of profit; 0.45 was 90% of FY2021 profit (section M3).
8. **Industry is not declining, but growth has slowed and is uneven.** Private-hospital revenue 2025 341.8 billion baht (+7.2%), listed hospitals only +2.7%; 458 private hospitals (+18), 41,815 beds (+896); nationwide OPD visits −1.8% in 2025 and again −1.8% in 7M2026 (LH 2026-08-18). BDMS is the clear leader: 22.0% of private beds, 46% of listed-hospital revenue (LH).

**Decisions left to Art + head:** (a) accept 2 / 5 / 8% and enter `special_dividends` BDMS 2025 = 0.25 (this moves the system's yield to 3.6% and the gate/flags must be re-read — section 10); (b) whether a stock whose ordinary yield is 3.6% and whose mid case does not reach 5% of today's price in 5 years fits the 4th slot next to AMATA (same C2 flag) — numbers side by side in section M5; (c) which payout to assume going forward (≈75% ordinary vs 100% as paid for FY2025) — the FY2026 final dividend (board ~late Feb 2027) settles it.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year — sources compared (IRD vs yahoo/set in FS A1)

IRD rates before FY2014 are quoted at the old par (10× today's; FY2003 100×) — converted here. Interim (paid Sep–Oct of year N) + final (paid Apr of N+1) = FY N.

| FY | DPS | YoY | Composition and agreement | Reported EPS (SC) | Core EPS (section 2.2) | Payout of reported / core |
|---|---:|---:|---|---:|---:|---|
| 2008 | 0.06 | +20% | IRD 0.60 old par · FS ✓ | — | — | — |
| 2009 | 0.07 | +17% | IRD 0.70 old par · FS ✓ | — | — | — |
| 2010 | 0.08 | +14% | IRD 0.80 old par (Jan–Nov 2010, paid 12 Jan 2011) · FS ✓ | 0.19 | — | 42% |
| 2011 | 0.11 | +38% | IRD 1.10 · FS ✓ | 0.30 | — | 37% |
| 2012 | 0.18 | +64% | IRD 1.80 · FS ✓ | 0.51 | — | 35% |
| 2013 | **0.20 (IRD) / 0.1814 (yahoo)** | +11% / +1% | **sources disagree** — IRD 2.00 old par = 0.20; FS A1 carries yahoo 0.1814 · labelled mismatch (DC-1), no third source opened | 0.41 | — | 49% / 44% |
| 2014 | 0.23 | +15% vs 0.20 | IRD 0.23 · FS ✓ | 0.47 | — | 49% |
| 2015 | 0.26 | +13% | IRD · FS ✓ | 0.51 | — | 51% |
| 2016 | 0.29 | +12% | IRD 0.10 + 0.19 · Y ✓ | 0.55 | — | 53% |
| 2017 | 0.36 | +24% | IRD 0.13 + 0.23 · Y ✓ | 0.66 | 0.52 (WS) | 55% / 69% |
| 2018 | 0.32 | **−11%** | IRD 0.13 + 0.19 · Y ✓ | 0.59 | 0.63 (WS) | 55% / 51% |
| 2019 | 0.55 | +72% | IRD 0.25 + 0.30 · Y ✓ | 0.98 derived (SC shows 0.60 — see 2.2 note) | 0.63 (WS) | 56% / 87% |
| 2020 | 0.55 | 0% | IRD single payment 23 Apr 2021 · Y ✓ | 0.45 | 0.38 (AP21) | 121% / 145% |
| 2021 | 0.45 | **−18%** | IRD 0.25 + 0.20 · Y ✓ · FH payout 90.1% | 0.50 | 0.50 (AP21) | 90% |
| 2022 | 0.60 | +33% | IRD 0.30 + 0.30 · Y ✓ · FH 75.6% | 0.79 | 0.79 (FH) | 76% |
| 2023 | 0.70 | +17% | IRD 0.35 + 0.35 · Y ✓ · FH 77.4% | 0.90 | 0.90 (FH) | 78% |
| 2024 | 0.75 | +7% | IRD / ND 0.35 + 0.40 · Y ✓ · ND "75% of consolidated net profit" | 1.01 | 1.00 (FH, OR p.98) | 75% |
| 2025 | **1.00 = ordinary 0.75 + special 0.25** | +33% total / **0% ordinary** | ND 20 Apr 2026: 0.35 + 0.65 (normal 0.40 + special 0.25) · IRD ✓ · Y ✓ · FH 100.3% | 1.00 | 1.02 (FH, OR p.98) | 100% / 98% · ordinary 74% of core |
| 2026 interim | 0.35 | same as 2025 interim | IRD: paid 24 Sep 2026, XD 8 Sep 2026 · Y ✓ · **incomplete year, not compared with full years** | 9M 0.75 (MD3) | 9M 0.75 | — |

Reading: 25 years paid without a gap (FS A1). Every year from FY2014 agrees on two sources; FY2013 does not (0.20 vs 0.1814). Dividend CAGR by window (FS A3, total DPS, end FY2025 = 1.00 incl. special): 5y 12.7% (base FY2020 0.55 = a gain-funded dividend held through COVID) · 10y 14.4% (base FY2015 0.26, payout 51%) · 15y 18.3% (base FY2010, before the 2011 Phyathai / Paolo merger) · 20y 16.2%. On the ordinary 0.75: 5y 6.4% · 10y 11.2%. None of these is used for the forward rate (section 4.1).

### 2.2 Revenue, profit, cash (million baht)

Net profit = attributable to owners of the parent. "Core" = the company's own "core profit / adjusted net profit excluding non-recurring items".

| Year | Revenue (SC) | Net profit | Core profit | Source of core | Core EPS (÷ shares) | OCF | capex | OCF − capex | Dividend paid in year |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 2015 | 62,857 | 7,917 | not found | — | (reported 0.51) | 12,866 | 5,183 | 7,683 | ~4,132 est. (FS A7) |
| 2017 | 71,933 | 10,216 | 8,021 | WS | 0.52 (÷ ≈15,479 = profit ÷ SC EPS) | 10,933 | 11,870 | −936 | ~5,721 est. |
| 2018 | 78,417 | 9,191 | 9,918 | WS | 0.63 (÷ ≈15,685) | 14,804 | 13,351 | 1,453 | ~5,085 est. |
| 2019 | 82,723 | 15,517 | 10,053 | WS | 0.63 (÷ 15,892 — `guess:` share count for 2019) | 14,546 | 2,818 | 11,728 | ~8,741 est. |
| 2020 | 68,074 | 7,214 | 6,045 | AP21 p.6 | 0.38 | 11,681 | 12,385 | −704 | ~8,741 est. |
| 2021 | 74,451 | 7,936 | 7,936 | AP21 p.6, FH | 0.50 | 14,561 | 4,763 | 9,798 | ~7,151 est. |
| 2022 | 91,934 | 12,606 | 12,606 | FH | 0.79 | 20,266 | 5,072 | 15,194 | 7,943 (Y) |
| 2023 | 100,853 | 14,358 (Y, FH) / 14,375 (SC) | 14,358 | FH | 0.90 | 20,834 (Y) / 20,778 (SC) | 8,307 | 12,527 | 10,343 (Y) |
| 2024 | 107,867 | 15,987 | 15,814 | FH, OR p.98 | 1.00 | 22,958 | 11,681 | 11,277 | 11,119 (Y) |
| 2025 | 111,507 | 15,848 | **16,187** | FH, OR p.95 / p.98 | **1.02** | 23,355 (Y) / 23,449 (SC) | 11,332 | 12,023 | 11,917 (Y) |
| 9M2026 | 86,638 total operating income (+3%) | 11,843 (−3%) | 11,843 (FH; 9M25 12,155) | FH, MD3 | 0.75 | 19,148 (MD3) | 5,979 PPE + 651 intangibles (MD3, Y) | ≈12,518 | **15,890** (MD3) |

Notes: (1) SC `diluted_eps` FY2019 = 0.596 does not match SC's own net profit 15,517 million ÷ ≈15.8 billion shares ≈ 0.98; 0.596–0.63 is the core figure, so the cache mixes core EPS with reported profit in 2019 — a cache error of the DC-3 type; it lowers the FS A12 payout for 2019 to 92% (reported basis 56%). (2) Total operating income (company definition, incl. other income): 2022 92,968 → 2025 113,206 = +6.8%/yr (FH). (3) TTM to 30 Sep 2026: net profit 15,536 million = 0.98/share; core 15,875 million = 1.00/share (Y quarterly + FH). (4) Capex guidance 8–10% of revenue, "necessary investments over aggressive bed expansion" (KH1 2026-03-05).

### 2.3 Where the revenue comes from (the D5 / D18 "recurring vs lump" question)

| | FY2025 | 9M2026 | Q3/2026 | Source |
|---|---|---|---|---|
| Hospital revenue | 107,514 (+3.8%) | 82,077 (+2%) | 29,025 (+6%) | FH · MD3 |
| Thai : international | 72 : 28 (9M25) | 72 : 28 | 74 : 26 | MD3 |
| Thai patients YoY | — | +3% | +7% | MD3 |
| International YoY (ex Cambodia + Middle East) | (≈+11% ex-items, OR p.95) | +1% (+11%) | +4% (+11%) | MD3 |
| Cambodian patients | conflict from mid-2025 | **−66%** | — | MD3 |
| Middle East patients | ≈4% of revenue (KH1) | −13% | recovering QoQ | MD3 · KH1 |
| Payor mix | self-pay 48% · insurance 38% · contract 8% · social security 3% · other 3% | self-pay 47% · insurance 38% (local 31 + foreign 7; was 31% in 2019) | — | AP25 p.7 · AP26 p.7, p.27 |
| Bangkok : outside | 54 : 46 | 53 : 47 (+1% / +5%) | +3% / +10% | AP25 · MD3 |
| Occupancy | — | 61% (9M25 64%) | 67% (66%) | MD3 |

Reading: all of it is repeat medical service, no lump items (unlike AMATA's land sales). The moving parts are patient groups, not project timing.

### 2.4 Debt vs peers

| | BDMS 31 Dec 2025 | BDMS 30 Sep 2026 | Source |
|---|---:|---:|---|
| Interest-bearing debt (incl. leases 7,987 / 8,079) | 17,487 | **22,079** | Y · MD3 |
| Net debt | 3,158 | **7,279** | Y |
| Total equity (incl. minorities 4,114 / 4,149) | 110,009 | 106,396 | FH · MD3 |
| Interest-bearing debt / total equity | 0.16 | 0.21 (company: 0.2×) | computed · MD3 |
| Total liabilities / total equity | 0.44 | 0.51 | FH |
| Interest-bearing debt / EBITDA (LTM) | 0.7× (9M25) | 0.8× | MD3 |
| Interest coverage (EBITDA / interest) | 75.8× | 87.5× | FH |
| Cash + short-term investments | 7,242 | 7,589 | Y |
| Credit rating | TRIS AA+ Stable | affirmed 2 Nov 2026 | AP26 p.10 · MD3 |

Peers — yahoo `debtToEquity` (total debt ÷ equity, %) fetched 2026-12-14: BH 0.4 · PR9 0.3 · CHG 6.6 · BCH 16.4 · THG 18.8 · **BDMS 20.8 (computed above)** · RAM 36.8. FS A6 identity check FY2025: liabilities 47,952 + parent equity 105,894 + minorities 4,115 = 157,961 = total assets (Y) — no error row.

### 2.5 Crisis years — paid? cut? recovered? (IRD, FS A2, SC)

| Episode | DPS before → after | Cut | Back to the old level | Profit path |
|---|---|---:|---|---|
| 2008–09 global crisis | 0.05 (FY2007) → 0.06 → 0.07 | no cut | — | not in SC |
| 2011 flood | 0.08 → 0.11 | no cut | — | EPS 0.19 → 0.30 (merger year) |
| FY2018 | 0.36 → 0.32 | −11% | FY2019 (1 year) | reported −10%, core **+24%** (WS) |
| 2020 COVID | 0.55 → 0.55 (held) | no cut in FY2020 | — | revenue −18%, core −40% (10,053 → 6,045), reported EPS −24.5% |
| FY2021 | 0.55 → 0.45 | −18% | FY2022 (1 year) | core +31% (AP21) |

Never two cuts in a row (T1 condition never met in 25 years of data).

---

## Must-answer items (job brief)

### M1. Growth exception (C3): is the year-5 dividend ≥5% of today's price on earnings-based growth?

Threshold: 5% × 20.90 = **1.045 baht** in FY2030. Earnings-based rule: DPS = payout × normal EPS; payout held where the ordinary dividend sits today (0.75 ÷ 1.02 = 74%, in line with FY2022–24 at 75–78%); growth = scenarios of section 4.1.

| Case | EPS growth | FY2030 normal EPS (base 1.02) | FY2030 DPS, payout ≈74% (base 0.75) | % of 20.90 | FY2030 DPS if payout stays 100% (base 1.00) | % of 20.90 |
|---|---:|---:|---:|---:|---:|---:|
| Bad | 2% | 1.12 | 0.828 | 4.0% | 1.104 | 5.3% |
| Mid | 5% | 1.30 | **0.957** | **4.6%** | 1.276 | 6.1% |
| Good | 8% | 1.50 | 1.102 | 5.3% | 1.469 | 7.0% |

- Growth needed to reach 1.045: **6.9%/yr** from the ordinary 0.75 · 0.9%/yr from 1.00 (computed, `_desk/maxmahon/xd73/files/bdms_calc.py`).
- Answer: **on earnings-based growth with the payout unchanged, no in the bad and mid cases, yes in the good case.** The fact-sheet line "PASSED_VIA_GROWTH g=0.070 yield5y=6.7%" rests on base 1.00 (which includes the 0.25 special) and on a 7% rate that is the 10-year reported-EPS CAGR.
- The exception also asks for "a dividend that keeps rising" (C3). Ordinary DPS: 0.60 → 0.70 → 0.75 → **0.75** (FY2022–25) — flat in the latest year; the rise to 1.00 is the special (ND). The FY2026 interim is 0.35 = FY2025 interim (IRD).
- "Without obstacles" (C3) — obstacles in D2 (section 3) and section 5.

Sources: ND 2026-04-20 · FH (9M26 sheet) · IRD · FS A3/A4 · computed 2026-12-14.

### M2. Payout trend — did dividend growth come from payout expansion? (A12)

| Period | DPS | Core EPS | Payout of core | Payout of reported (company basis, FH) |
|---|---|---|---|---|
| FY2015–16 | 0.26 · 0.29 | (reported 0.51 · 0.55) | — | 51% · 53% |
| FY2017–18 | 0.36 · 0.32 | 0.52 · 0.63 | 69% · 51% | 55% · 55% |
| FY2019–21 | 0.55 · 0.55 · 0.45 | 0.63 · 0.38 · 0.50 | 87% · 145% · 90% | 56% · 121% · 90.1% |
| FY2022–24 | 0.60 · 0.70 · 0.75 | 0.79 · 0.90 · 1.00 | 76% · 78% · 75% | 75.6% · 77.4% · 74.6% |
| FY2025 | 1.00 (ordinary 0.75) | 1.02 | 98% (ordinary 74%) | 100.3% |

Decomposition FY2018 → FY2025 (7 years, our arithmetic): DPS 0.32 → 1.00 = ×3.13 (+17.7%/yr). Core EPS 0.63 → 1.02 = ×1.61 (+7.0%/yr). Payout 51% → 98% = ×1.94 (+9.9%/yr). **On the total dividend, more of the growth came from payout than from earnings.** On the ordinary 0.75: ×2.34 = EPS ×1.61 × payout ×1.45 — about 56% of the (log) growth from earnings, 44% from payout.

- Latest step FY2024 → FY2025: DPS +33%, core EPS +2%, reported EPS −1% → the whole increase is payout (the special).
- What repeats: earnings growth. What cannot repeat: the payout step — 100% is the ceiling Niwes himself names ("may pay 100% of profit", C1), and the policy floor is 50% (IRD, FAQ), so the range the board has actually used is 51–100%.
- Sources: IRD · FH (payout row) · AP21 · WS for 2017–19 core · SC · computed 2026-12-14.

### M3. The two cuts ≥10% (FY2018, FY2021) — cause

| Cut | Numbers | Cause | Evidence + date | Proven? |
|---|---|---|---|---|
| FY2018: 0.36 → 0.32 (−11.1%) | Reported profit 10,216 → 9,191 (−10%); payout 55% → 55% of reported profit (SC, IRD) | The board paid the same ~55% of reported profit both years. FY2017 profit contained a 2,195 million after-tax gain on a partial sale of Bumrungrad (BH) shares; FY2018 carried a 727 million tax charge on the RAM disposal. Core profit rose 8,021 → 9,918 (+24%) | SC (profit) · IRD (dividend) · WS (core profit and the two one-offs: BDMS 4Q18 analyst presentation mirror, search summary only) | Dividend and reported profit: yes (2 sources). One-off items: search-summary level — page not opened |
| FY2021: 0.55 → 0.45 (−18.2%) | FY2019 0.55 = 56% of reported profit 15,517 (which included the RAM sale gain, 5,464 million non-recurring net — WS); FY2020 0.55 held = 121% of profit 7,214 (incl. 1,169 million BH divestment gain) and 145% of core 6,045; FY2021 0.45 = 90.1% of profit 7,936 (COVID year, no one-offs) | The 0.55 level was a gain-funded dividend (RAM sale 2019, BH sale 2020 — cash end-2020 19,666 million, SC) kept through COVID. In FY2021 the board returned to paying out of that year's profit. 0.45 was still above every pre-2019 dividend (0.36) | AP21 p.5–6 (core 2020–21, BH gain) · FH 4Q2025 sheet (payout 90.1%) · IRD · SC · WS (2019 items) | 2020–21 figures: yes (company deck + highlights). 2019 one-off size: search-summary level |

Both cuts came back within one year (FS A2). Neither was caused by a fall in normal earnings in the year of the cut (core +24% in 2018, +31% in 2021). `guess:` the board's intent behind holding 0.55 in FY2020 — no board statement opened.

### M4. D8 — hospital industry in Thailand: declining or not? (numbers + source + date)

| Topic | Numbers | Source + date |
|---|---|---|
| Industry revenue | Private-hospital operators' total revenue 2025 = **341,821 million baht, +7.2% YoY**; listed hospitals 244,977 million (+2.7%), non-listed 96,844 million (+20.7%) | LH 2026-08-18 (BOL Enlite + SETSMART, filers only) |
| First half 2026 | Listed hospitals' revenue +3.0% YoY; BDMS +0.8%, BH +1.7%, BCH −0.6%, THG −3.3%, SKR −9.6% | LH 2026-08-18 |
| Earlier projection | 2025 industry revenue projected +5.6%, Thai patients +5.2% | NT4 2025-05-29 |
| Supply / competition | **458 private hospitals at 30 Sep 2025 (+18 YoY), 41,815 beds (+896)**; 411 → 440 hospitals in 2022–24; private clinics +6,389 to 40,552; "just over 300" hospitals before COVID (association president) · company's own count ≈430 hospitals, >42,000 beds, new openings aimed at mid-level patients | LH (Ministry of Public Health data) · NT2 2025-10-06 · OR p.82 |
| Demand volume | Nationwide inpatient admissions 2025 8.36 million (+4.0%); outpatient visits 307.05 million (**−1.8%**); 7M2026 175.29 million (**−1.8%**) — small clinics, weak household purchasing power, some patients moving to public hospitals or delaying | LH (Ministry of Public Health data warehouse) |
| Ageing | Thailand is an aged society: >20% of the population aged 60+ (NT2); ≈14 million people aged 60+ (NT3) | NT2 2025-10-06 · NT3 2026-03-13 |
| Health insurance | Health premiums grew 9.2%/yr in 2019–2025 (Thai Life Assurance Association via LH); 1H2026 +4.0% · co-payment policies introduced 2025: buyers delayed, behaviour "returned to normal" in 2H2025 (company) · LH lists co-payment as a brake on non-urgent visits · BDMS insurance share 31% (2019) → 38% (9M26), insurance revenue +4% in 9M26 | LH · OR p.60 · AP26 p.27 |
| Medical tourism | BDMS international revenue 28% of hospital revenue; ex Cambodia + Middle East **+11%** in 9M26 (Myanmar +29%, US +22%, Germany +13%); Cambodia −66% (border conflict since mid-2025); Middle East −13% (conflict since Mar 2026, ≈4% of revenue) · BH: 65.7% of Q1/2026 revenue from foreigners · global estimate >14 million medical travellers a year (MTA via NT3) · **count of medical tourists to Thailand 2025–26: not found** | MD3 2026-11-16 · KH1 · NT1 2026-05-25 · NT3 |
| Government pricing | 2019: medicines, medical supplies and medical service charges placed on the Commerce Ministry price-control list; hospitals must display drug prices (search summaries, pages not opened) · 2026 status / new caps: **not found** · the One Report 2025 risk section lists competition, not price control (keyword search "price control / Internal Trade / Ministry of Commerce" in OR: no hit) · social-security patients = 3% of BDMS revenue, so government-set tariffs touch little of it (AP25 p.7) | WS · OR · AP25 |
| Cost side | Medical inflation claimed ≈15%/yr vs general 3–5% (association president); 9M26 BDMS operating expenses +4% vs income +3% (doctor fees, drugs, depreciation) | NT2 · MD3 |
| Outlook | LH 1-year view "Neutral (+)": growth limited, shifting from more patients to more revenue per patient; advantage to large networks with mixed payors, pressure on mid/small self-pay hospitals · BDMS 2026 guidance revenue +2–4% (Thai +1–3%, international +5–7%), EBITDA margin 24% · November 1–14 2026 hospital revenue +5% YoY | LH · KH1 2026-03-05 · ISX · AP26 p.6 |

Answer (a) declining? **No — revenue has grown every year since 2020 and the structural drivers (ageing, insurance) are in the numbers; but volume growth has stalled (OPD −1.8% two periods running), supply keeps rising (+18 hospitals, +896 beds in a year) and the listed leaders grew only 2.7–3.0%.** `person`, confidence medium (one industry source for the totals).
Answer (b) what disturbs it easily, and is it happening: geopolitics on foreign patients — **happening** (Cambodia, Middle East) · weak Thai purchasing power / delayed non-urgent care — **happening** · co-payment insurance — **happening since 2025**, size not isolated · new mid-market hospitals and clinics — **happening** · price regulation — rules exist since 2019, no new cap found · technology / AI — named by the company as an emerging risk, no revenue effect shown (MD3).

### M5. DCA 10 / 15 / 20 years — yield on money invested, side by side with AMATA · BBL · TCAP

Rule = the fact sheet's own (`dca_yoc`, re-implemented in `_desk/maxmahon/xd73/files/bdms_calc.py`; it reproduces FS 7.4% / 10.8% for 8.5% and the three holdings' year-10 and year-15 rows): equal money every month, DPS grows at the scenario rate from the base; "price grows" = purchase price rises with the dividend, "price flat" = always bought at today's price. Result = dividend received in year N ÷ all money put in by then. Two buying patterns: **A** = buy 10 years then hold (the system's rule) · **B** = keep buying every month through year N (the owner's 10–20-year plan). Price-flat numbers are identical under A and B.

**BDMS, ordinary base 0.75 (special excluded) — price 20.90, yield at purchase today 3.6%**

| Case | g | Year 10: grows / flat | Year 15 (A): grows / flat | Year 15 (B): grows | Year 20 (A): grows / flat | Year 20 (B): grows |
|---|---:|---|---|---:|---|---:|
| Bad | 2% | 4.0% / 4.4% | 4.4% / 4.8% | 4.2% | 4.8% / 5.3% | 4.4% |
| Mid | 5% | 4.6% / 5.8% | 5.9% / 7.5% | 5.3% | 7.5% / 9.5% | 6.1% |
| Good | 8% | 5.4% / 7.7% | 8.0% / 11.4% | 6.8% | 11.7% / 16.7% | 8.6% |

**BDMS, base 1.00 (if 100% payout is kept) — yield at purchase today 4.8%**

| Case | g | Year 10: grows / flat | Year 15 (A): grows / flat | Year 15 (B): grows | Year 20 (A): grows / flat | Year 20 (B): grows |
|---|---:|---|---|---:|---|---:|
| Bad | 2% | 5.3% / 5.8% | 5.8% / 6.4% | 5.6% | 6.5% / 7.1% | 5.9% |
| Mid | 5% | 6.2% / 7.8% | 7.9% / 9.9% | 7.1% | 10.1% / 12.7% | 8.1% |
| Good | 8% | 7.2% / 10.3% | 10.6% / 15.2% | 9.0% | 15.6% / 22.3% | 11.4% |

**Side by side — mid cases (holdings = their deep-dive scenarios in config.json; year 10 as printed in research/niwes-candidates-2026-12-14.md section 2; years 15 and 20 computed with the same formula)**

| | Price 2026-12-11 | Base DPS | Mid g | Yield today | Year 10: grows / flat | Year 15 (A) | Year 15 (B) grows | Year 20 (A) | Year 20 (B) grows |
|---|---:|---:|---:|---:|---|---|---:|---|---:|
| **BDMS — ordinary base** | 20.90 | 0.75 | 5% | 3.6% | **4.6% / 5.8%** | 5.9% / 7.5% | 5.3% | 7.5% / 9.5% | 6.1% |
| BDMS — base incl. special | 20.90 | 1.00 | 5% | 4.8% | 6.2% / 7.8% | 7.9% / 9.9% | 7.1% | 10.1% / 12.7% | 8.1% |
| BDMS — fact-sheet mechanical (candidates table) | 20.90 | 1.00 | 8.5% | 4.8% | 7.4% / 10.8% | 11.1% / 16.2% | — | — | — |
| AMATA (held) | 24.50 | 1.10 | 5% | 4.5% | 5.8% / 7.3% | 7.4% / 9.3% | 6.6% | 9.4% / 11.9% | 7.6% |
| BBL (held) | 179.00 | 10.00 | 2.5% | 5.6% | 6.3% / 7.2% | 7.2% / 8.1% | 6.8% | 8.1% / 9.2% | 7.2% |
| TCAP (held) | 76.75 | 3.50 | 4% | 4.6% | 5.6% / 6.8% | 6.8% / 8.2% | 6.2% | 8.3% / 10.0% | 6.9% |

Reading (facts only): on the ordinary base, BDMS's mid row is below all three holdings at every horizon up to year 15 and reaches TCAP's level around year 20 under rule A; on the base that keeps the 100% payout it is level with BBL at year 10 and above the three from year 15. The gap between the two BDMS rows is entirely the payout assumption. The candidates table's 7.4 / 10.8% uses the mechanical 8.5% on the 1.00 base.

---

## 3. D1–D18 one by one

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **No: 4.8% on the total 1.00, 3.6% on the ordinary 0.75** · 3-year average (0.70 + 0.75 + 1.00) ÷ 3 ÷ 20.90 = 3.9% (FS A10); with ordinary 0.75 for FY2025: 3.5% · **Normal EPS FY2025 = 1.02** (company adjusted net profit 16,187 million ÷ 15,892 million shares; company prints EPS* 1.02). Removed, because one-time and named by the company as special items: Hat Yai flood impact −75 million (insurance partly reimbursed, rest expected in 2026), provision for life-long medical care programmes −229 million and employee long-service awards −40 million (actuarial assumption changes — discount rate, gold price), write-off of unused assets −72 million = −416 million pre-tax, **−339 million after tax** → reported 15,848 + 339 = 16,187. FY2024: reported 15,987 − 173 million net special gain = 15,814 → 1.00 · The ordinary 0.75 is paid from normal profit (74%); the extra 0.25 is a declared special paid "from 2025 operating results and retained earnings" (ND) · A5 jump years checked: 2012 (0.51, not examined — outside the 10-year window), 2017 (BH gain), 2019 (RAM gain; cache EPS inconsistent) · no LOSS year | FS A10 · OR p.95, p.98 · FH · ND 2026-04-20 | number+person | high |
| D2 year-5 dividend ≥5% of today's price? | Table M1. FY2030 DPS at 2 / 5 / 8% with payout ≈74%: **0.83 / 0.96 / 1.10** = 4.0 / **4.6** / 5.3% of 20.90 (C2 flag on in bad and mid). With payout 100%: 1.10 / 1.28 / 1.47 = 5.3 / 6.1 / 7.0% · Confidence rests on: largest network (60 hospitals, 22% of private beds), 16 years without a loss, core profit up every year 2021–25, ageing, insurance share rising 31% → 38%, AA+ balance sheet · **Obstacles:** 2026 revenue guidance only +2–4% and 9M26 profit −3%; Thai-patient growth +1–3% target; OPD visits nationwide falling; Cambodia −66% and Middle East −13%; +18 hospitals / +896 beds a year of new supply; costs growing faster than revenue in 9M26 (+4% vs +3%); capex 8–10% of revenue; payout already 74% ordinary / 100% total, so no payout room left | M1 · MD3 · LH · KH1 | number+person | medium |
| D3 (yield below 5%) rising dividends? can profit carry it to 5% in 5 years? | Total DPS up 4 years running (FY2022–25, FS A1) but the ordinary dividend was flat in FY2025 (0.75) and the FY2026 interim is unchanged (0.35) · of the growth since FY2018 roughly half came from payout widening (M2) — not counted · earnings must compound 6.9%/yr for the ordinary dividend to reach 1.045 by FY2030: equal to the long-run rate (7–9%), above the last two years (+2.4%, then −3% in 9M26) and above our mid case | M1 · M2 · IRD | number+person | medium |
| D4 if business dips, can the dividend hold? | Ordinary 0.75: normal EPS can fall **26%** before payout hits 100% · total 1.00: **2%** (FS prints "no data"; computed here) · worst years: core profit −40% in 2020 (reported EPS −24.5%, FS A5) — the dividend was held at 0.55 by paying 145% of core from asset-sale cash, then lowered to 0.45 · 2008–09: no cut · cash + short-term investments 7,589 million = 0.6 year of the ordinary dividend, 0.5 year of 1.00, if profit were zero (FS: 0.5) — small; the cover is operating cash flow 23 billion a year and interest coverage 87×, not a cash pile | FS A5 A2 · Y · MD3 | number+person | high |
| D5 streaks, breaks, why | Revenue up 5 years (FY2021–25), 14 of 15; broke in 2020 (COVID −18%) — temporary, back above 2019 in 2022 · core profit up 5 years (FY2021–25); reported EPS dipped −1% in FY2025 (339 million one-offs) and −3% in 9M26 (Cambodia, Middle East, weak Thai demand in 1H; Q3 +5%) — the company frames both as external and temporary; our view: Cambodia / Middle East are temporary by nature, the slow Thai volume is the part to watch (T5) · dividend: total up 4 years, ordinary flat 1 year · C7 is an unconfirmed Niwes rule — supporting fact only | FS A5 · FH · MD3 | number+person | high |
| D6 how old, how big | Established **30 Oct 1969**; Bangkok Hospital opened 26 Feb 1972; listed on SET **2 Oct 1991**; public company 1994 (OR p.28) → 57 years old, 35 years listed · dividend 25 years without a gap in the data (FS A1) · market cap 332 billion baht (15,892 million shares × 20.90) — the largest hospital stock; BH 149 billion, BCH 29 billion (Y) · written to manual_facts | OR · FS · Y | number | high |
| D7 does management look after shareholders? | Policy: "at the minimum of 50% of the net profit of the consolidated financial statements dependent upon the business expansion and need for capital each year" (FAQ; IRD same sentence with "the Company's net profit"; OR p.87 "not less than 50% of the consolidated net profit") · paid vs policy: never below 50% of reported profit in FY2014–25 (51–55% in 2015–18, 56% 2019, 121% 2020, 90% 2021, 75–78% 2022–24, 100% 2025) — FH, IRD · held the dividend through COVID · **Governance record:** founder Dr Prasert Prasarttong-Osoth (9.3% with spouse) resigned as chairman and CEO in Jan 2019 after an SEC civil sanction over Bangkok Airways share trading in 2015–16; the SEC release named three people including Dr Poramaporn Prasarttong-Osoth (WS — search summaries of SEC / Bangkok Post / Bloomberg, pages not opened), who today is Director, Chairperson of the Executive Committee and President and holds 5.9% (OR p.9, p.18, p.20; SH) · final outcome of the case: not found · Bangkok Airways group (same family) holds 4.6% of BDMS (SH) · connected-transaction detail and any deal hurting minorities: not examined beyond the policy text (OR p.148) — **not found**, not cleared · no legal dispute above 5% of equity (OR p.114) | FAQ · IRD · OR · SH · WS | person | medium |
| D8 industry declining? what disturbs it? | Table M4. (a) not declining, growth slowed and uneven · (b) foreign-patient geopolitics, Thai purchasing power, co-payment, new supply — all already happening; price regulation — in place since 2019, nothing new found | LH 2026-08-18 · MD3 · NT1–NT4 · OR | person | medium |
| D9 market leader? why can't rivals catch up? | **Yes, No. 1 by a wide margin.** 9,212 beds in service = **22.0%** of private beds; next BCH 5.6%, THG 3.9% (LH; company data) · revenue 113,386 million = 46.3% of listed-hospital revenue 2025 and ≈33% of all private-hospital revenue (LH, same table) — BH 10.5%, RAM 6.2% · 60 hospitals in Thailand and Cambodia under six brands (OR p.28, MD3) · why: referral network across price tiers (Bangkok Hospital / Samitivej / BNH at the top, Phyathai / Paolo mid, Royal), own labs, drug manufacturing and pharmacies (OR, AP26 p.35), AA+ funding cost · limits: BH earns more per bed from foreigners; rivals grow by adding mid-market beds (OR p.82) · Q2 is not a confirmed Niwes quote | LH · OR · MD3 | person (share = number) | high |
| D10 cash ample? | **Cash pile modest, cash generation large.** Cash 6,721 + short-term investments 867 million (30 Sep 2026) vs current debt 6,342 million (Y) · OCF − capex FY2022–25: 15,194 / 12,527 / 11,277 / 12,023 vs dividends paid 7,943 / 10,343 / 11,119 / 11,917 → 1.9 / 1.2 / 1.0 / 1.0× (FS A7, Y) · **9M2026: ≈12,518 vs 15,890 paid → 0.8×; the gap was borrowed** (loans +7,500, debentures −3,000; MD3) · net debt / EBITDA 0.6× · AA+ | Y · MD3 · FS A7 | number | high |
| D11 low debt vs industry? | Interest-bearing debt / equity 0.21 (0.16 at end-2025); total liabilities / equity 0.51 · peers 0.3–37% (2.4) — BDMS mid-to-upper within a low-debt sector, far below any stress level · A6 has no error row · T6 not flagged (0.53 → 0.47 → 0.48 → 0.45 FY2022–25; 9M26 0.51 is a first uptick) | Y · FH · FS A6 | number | high |
| D12 crises 2008 / 2020: paid? cut? recovered? | Paid every year · 2008–09 no cut (0.05 → 0.06 → 0.07) · 2020 held at 0.55; FY2021 0.45 (−18%), back above in FY2022 (0.60) — 1 year · table 2.5 | IRD · FS A2 | number | high |
| D13 hidden assets? | Land and improvements at cost 59,369 million (Y, 31 Dec 2025) for a network built since 1972 — market value **not found**, `guess:` above book, not quantified · investment properties 2,154 million (MD3) · the listed stakes that used to be hidden value (BH, RAM) were sold in 2017–2020 (AP21, WS) — none left of size · goodwill 17,539 million sits the other way (not impaired, MD3) · C11 sum-of-parts: nothing to add | Y · MD3 · AP21 | number+person | low |
| D14 is today's price reasonable? | PE 20.9 on FY2025 EPS 1.00 · 20.5 on normal 1.02 · 21.4 TTM (FS) — the **lowest year-end PE in its own 10 years** except 2025 (19.3); range 19.3–46.2 (FS A10) · PBV 3.25 (BVPS 6.43, Y) vs own 3.06–6.14 · yield 4.8% total = 90th percentile of own history → FS label "cheap vs itself", but that label uses the special; ordinary 3.6% would still be the second-highest year-end yield after 2025 · PE <10 (P3, weak evidence): fails · peers PE (Y 2026-12-14): BH 21.3 · BCH 21.5 · CHG 19.6 · PR9 18.7 · THG 28.4 · RAM 8.4 — in line · 52-week 17.40–22.40 → 70% of the range · a 20–30% fall = 16.72–14.63 baht → ordinary yield 4.5–5.1% ("20–30%" is our number) · broker targets (not Niwes): DBS 23, Morgan Stanley 25.50, InnovestX 25 (KH2, ISX) | FS A10 · Y · KH2 · ISX | number+person | high |
| D15 what do we want to believe? | Table 5A — 4 beliefs, each with counter-evidence + falsifier tied to a T flag | — | person | — |
| D16 "wrong-track" flags for this stock | Section 6 — T1–T6 defined for a hospital group, each mapped to a belief. Today with this book's scenarios on the ordinary base: T1 ✅ · **C2 ⛔ (4.6%)** · **T2 ⛔ at 7% line (year-10 5.8% of today's price)** · T3 watch (payout) · T4 ✅ full-year 2025, **9M26 below 1×** · T5 watch · T6 ✅ | section 6 | number+person | — |
| D17 good enough to add? what concentration grows? | Would be the only non-financial, non-cyclical name: AMATA (cyclical property) + BBL + TCAP (banks) → adds a health-care business with no lump revenue and no credit cycle; concentration by sector falls · what it does not add: yield — ordinary 3.6% is the lowest of the four (BBL 5.6%, TCAP 4.6%, AMATA 4.5%), and its mid-case DCA row is the lowest to year 15 on the ordinary base (M5) · shares the same C2 flag AMATA carries · reported as facts; the pick is Art's and the head's | M5 · candidates file | person | — |
| D18 (AMATA-specific question, applied here as "lump revenue + data check") | No lump revenue (2.3) · data checks done instead: (1) FY2025 dividend contains a special 0.25 the system does not know; (2) cache EPS FY2019 0.596 inconsistent with cache net profit (2.2 note); (3) FY2013 DPS 0.20 (IRD) vs 0.1814 (yahoo); (4) FS A3 5-year EPS CAGR 17.3% has a COVID base (FY2020) — not usable | ND · SC · IRD · FS | number | high |

---

## 4. Dividend vs cost — facts only (no verdict on the 7–12% direction)

### 4.1 Earnings-based growth scenarios (ours, not Niwes; for Art to confirm)

Rule (deep-dive.md): forward growth = normal EPS growth, payout held; payout widening not counted; abnormal base years excluded.

| Window | Base → end | CAGR | Base year normal? |
|---|---|---:|---|
| Reported EPS FY2015 → FY2025 (10 y) | 0.51 → 1.00 | 7.0% (7.2% to core 1.02) | normal year (payout 51%); core for 2015 not found |
| Core profit FY2017 → FY2025 (8 y) | 8,021 → 16,187 | 9.2% (per share ≈8.8%) | normal; core fell 2% that year (WS) — slightly low base |
| Core profit FY2018 → FY2025 (7 y) | 9,918 → 16,187 | 7.2% | normal |
| Core profit FY2019 → FY2025 (6 y) | 10,053 → 16,187 | 8.3% | normal, last pre-COVID year |
| Core profit FY2022 → FY2025 (3 y) | 12,606 → 16,187 | 8.7% | recovery year with COVID revenue — flatters |
| Core profit FY2023 → FY2025 (2 y) | 14,358 → 16,187 | 6.2% | normal |
| Core profit FY2024 → FY2025 | 15,814 → 16,187 | 2.4% | normal |
| 9M2026 vs 9M2025 | 12,155 → 11,843 | −2.6% | — |
| FS A3 5-year EPS | 0.45 → 1.00 | 17.3% | **COVID trough (FY2020) — not usable** |
| FS A3 15-year EPS | 0.19 → 1.00 | 11.6% | FY2010 is before the 2011 merger — different company |
| Total operating income FY2022 → FY2025 | 92,968 → 113,206 | 6.8% | FH |
| Industry revenue 2025 / listed peers | +7.2% / +2.7% | — | LH |

| Case | EPS growth | Why this number | What has to be true |
|---|---:|---|---|
| Bad | **2%** | The last two years as the new normal: FY2025 core +2.4%, 9M26 −3%, 2026 revenue guidance +2–4% with costs rising as fast | Thai volume stays flat, new supply keeps arriving, foreign-patient shocks recur every few years |
| Mid | **5%** | Between recent (0–2.5%) and the long run (7–9%); ≈ revenue +4–5% with the margin held at 24%; brokers' 2026 profit view +4% (KH1) and ex-Cambodia / Middle East revenue growth +5% (MD3) | Thai revenue +3–4%, international +7–10%, EBITDA margin ≈24%, capex 8–10% of revenue |
| Good | **8%** | The long-run core rate FY2017/18/19 → FY2025 (7.2–9.2%), inside the 10% ceiling | A return to 2022–24 conditions: insurance and international both growing near 10%, margin edging up |

Payout assumption: ordinary dividend ≈74% of normal EPS (base DPS 0.75). The alternative — 100% as paid for FY2025 (base 1.00) — is shown next to it everywhere; which one is right is not knowable until the FY2026 final dividend.

### 4.2 Lump at today's price — DPS of year N ÷ 20.90 (not held, so no cost column; price levels −20% / −40% as in FS A4)

| Case | g | Year 5 DPS | @20.90 | @16.72 | @12.54 | Year 10 DPS | @20.90 | Year 15 DPS | @20.90 | Year 20 DPS | @20.90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad — ordinary base 0.75 | 2% | 0.828 | 4.0% | 5.0% | 6.6% | 0.914 | 4.4% | 1.009 | 4.8% | 1.114 | 5.3% |
| Mid — ordinary base 0.75 | 5% | 0.957 | 4.6% | 5.7% | 7.6% | 1.222 | 5.8% | 1.559 | 7.5% | 1.990 | 9.5% |
| Good — ordinary base 0.75 | 8% | 1.102 | 5.3% | 6.6% | 8.8% | 1.619 | 7.7% | 2.379 | 11.4% | 3.496 | 16.7% |
| Bad — base 1.00 | 2% | 1.104 | 5.3% | 6.6% | 8.8% | 1.219 | 5.8% | 1.346 | 6.4% | 1.486 | 7.1% |
| Mid — base 1.00 | 5% | 1.276 | 6.1% | 7.6% | 10.2% | 1.629 | 7.8% | 2.079 | 9.9% | 2.653 | 12.7% |
| Good — base 1.00 | 8% | 1.469 | 7.0% | 8.8% | 11.7% | 2.159 | 10.3% | 3.172 | 15.2% | 4.661 | 22.3% |

### 4.3 Monthly DCA — table M5 above (10 / 15 / 20 years, price grows with DPS / price flat, bad / mid / good, both bases, both buying patterns).

### 4.4 Numbers still unknown that would move the answer
- FY2026 final dividend (board ~late Feb 2027): 0.40 again (ordinary 0.75) or another top-up → decides the base
- Q4/2026 profit: DBS and InnovestX expect YoY growth on a low 4Q25 base (416 million one-offs absent) (KH2, ISX); FY2026 normal EPS then ≈1.00–1.03 — a second flat year either way
- Core EPS for FY2015–16 from a company document (decks before 2021 not reachable)
- Outcome of the 2019 SEC civil case (D7)

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (all odds = `guess:`; "temporary" = dividend back within ≤3 years; "permanent" = X1)

| # | Cause | 5-yr odds | Damage to DPS | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | The 1.00 is not repeated: payout returns to ≈75% and the dividend prints 0.75–0.80 for FY2026 | guess: 50% | total DPS −20–25% vs 1.00; ordinary unchanged | not a business event — a reading error if 1.00 was taken as the base | special labelled as such (ND); interim unchanged at 0.35 (IRD); 9M26 dividends > free cash (MD3) |
| 2 | Low growth becomes normal: Thai volume flat, earnings +0–3% a year | guess: 40% | DPS grows 0–3%; C2 never clears on the ordinary base | permanent, gradual | OPD −1.8% twice (LH); guidance +2–4% (KH1); 9M26 profit −3% (MD3) |
| 3 | Foreign-patient shocks (border conflict, Middle East, airspace, a pandemic) | guess: 60% that one occurs | profit −3–10% for 1–2 years; −40% in a COVID-type event | temporary | Cambodia −66%, Middle East −13% (MD3); 2020 core −40% (AP21) |
| 4 | Oversupply and price competition in the mid market (Phyathai / Paolo tier) | guess: 35% | margin −1–2 points → profit −5–10% | slow, could be permanent | +18 hospitals, +896 beds in a year (LH); OR p.82 |
| 5 | Insurance design (co-payment) and insurer pushback on medical inflation — insurance is 38% of revenue | guess: 35% | slower revenue per visit; size not measurable yet | permanent if it spreads | co-payment since 2025 (OR p.60, LH); medical inflation ≈15% claim (NT2) |
| 6 | Government price regulation tightened beyond the 2019 display / control-list rules | guess: 15% | a cap on drug margins would hit all private hospitals | permanent | 2019 measures (WS); nothing new found |
| 7 | Capital allocation: large non-hospital projects (WellEra mixed-use, wellness resort, real estate for sale 1,002 million, biotech / AI stakes) earning less than hospitals | guess: 25% | ROE drifts down from 15% (already 16.8 → 15.3%, MD3) | gradual | MD3 p.6–7 |
| 8 | Governance: family control, the 2019 SEC sanction, related airline group | guess: 10% | price more than dividend | — | D7 |

Normal vs wrong track for a hospital group: normal = a year of flat or slightly lower profit from a named external shock while revenue ex-shock still grows (2025–26 so far) → Niwes "temporary, do nothing" (H2) · wrong track = normal EPS down two years running with Thai-patient revenue falling and margin shrinking, or the ordinary dividend cut two years running → X1.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "BDMS now yields 4.8%, close enough to 5%, and the dividend has grown 14% a year" | 0.25 of the 1.00 is a declared special dividend; ordinary 0.75 = 3.6%, flat vs FY2024 (ND 2026-04-20, FH); half of the 2018–25 dividend growth was payout widening, now exhausted at 100% (M2); FY2026 interim unchanged 0.35 (IRD) | FY2026 total DPS ≤0.80 → base is 0.75 and year-5 yield on today's price stays <5% in the mid case (**C2 / T2**) · if total DPS falls in FY2026 and again in FY2027 (**T1**) |
| B2 | "Hospitals are non-cyclical — ageing guarantees 7–9% earnings growth" | Core profit +2.4% in FY2025 and −3% in 9M26 (FH, MD3 2026-11-16); nationwide OPD visits −1.8% in 2025 and in 7M2026; listed hospitals' revenue +2.7% in 2025 while supply grew by 18 hospitals / 896 beds (LH 2026-08-18); 2020 core profit −40% (AP21) | Normal EPS down two years running, i.e. FY2026 < 1.02 **and** FY2027 < FY2026 (**T3**) · Thai-patient revenue growth <2% for two full years with nationwide OPD still falling (**T5**) |
| B3 | "The leader with AA+ and 0.2× debt can pay 100% of profit for ever" | 9M26: dividends paid 15,890 million vs cash after investment ≈12,518 million; net debt 3,158 → 7,279 million in nine months (Y, MD3); cash covers half a year of the 1.00 dividend (FS A5); capex guidance 8–10% of revenue (KH1) | Dividends paid > OCF − capex for two full years with net debt rising (**T4**) · interest-bearing debt / equity rising three years running and above the peer median (**T6**) |
| B4 | "Medical tourism is the growth engine (international +11% ex-shocks)" | International is 28% of revenue and grew only +1% in 9M26 after Cambodia −66% and Middle East −13% (MD3); the "ex-shock" number removes exactly the part that went wrong; BH, not BDMS, is the foreign-patient specialist (65.7% of revenue, NT1 2026-05-25) | International revenue growth (reported, not ex-items) <5% for two full years (**T5**) with normal EPS flat or down (**T3**) |

Risks that are nobody's belief (regulation, capital allocation, governance) stay in the table of section 5 (items 6–8).

---

## 6. "Wrong-track" flags T1–T6 for a hospital group (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS down how many years | Full-year DPS vs prior year, ordinary and total shown separately (never interim vs full year) | ND / IRD after the AGM (April) | FY2025 total 1.00 up, ordinary 0.75 flat ✅ (FS: not triggered) | ordinary DPS down 1 year >10% | down 2 years running (never happened in 25 years) | B1 |
| T2 yield on today's price at year 10 (mid case) | DPS FY2035 ÷ purchase price with the agreed mid growth | FS A4 after config entry | ordinary base 5.8% (<7% line of the system → ⛔) · base 1.00 7.8% ✅ · FS as printed (8.5%, base 1.00) 10.8% | <7% in the mid case (system line; the target itself is a direction) | <5% even in the good case | B1 |
| C2 year-5 yield on today's price | DPS FY2030 ÷ 20.90, mid case | FS A4 | **ordinary base 4.6% → ⛔** · base 1.00 6.1% ✅ | <5% in the mid case | <5% in the good case (today 5.3% — barely clear) | B1 |
| T3 why did the dividend fall | (a) normal EPS two years down (b) payout change (c) Thai / international revenue YoY (d) EBITDA margin | FH sheet, MD&A each quarter | normal EPS 1.02 (FY2025), TTM 1.00 · payout 74% ordinary / 100% total · 9M26 Thai +3%, international +1% · margin 24.0% (24.4%) | normal EPS down 1 year >10% · margin <23% | normal EPS down 2 years · payout >100% to hold the dividend | B2, B4 |
| T4 paid from real cash | dividends paid vs OCF − capex (full year) and net debt | Y annual / quarterly cash flow, MD&A | FY2024 1.0× · FY2025 1.0× ✅ (FS) · **9M26 0.8×, net debt +4.1 billion** | <1× for a full year with net debt up (FY2026 is likely to print this) | 2 years running | B3 |
| T5 industry | Thai-patient and international revenue growth (MD&A), nationwide OPD / IPD visits and private beds (LH / Ministry of Public Health), listed-hospital revenue | MD&A quarterly · LH annual note | Thai +3%, international +1% (9M26) · OPD −1.8% (7M26) · beds +896 · listed revenue +3.0% (1H26) | Thai-patient revenue <2% for a full year | 2 years of Thai revenue <2% with OPD falling and beds still rising; a real price cap | B2, B4 |
| T6 debt vs peers | interest-bearing debt / equity vs BH, BCH, CHG, PR9, RAM, THG; total liabilities / equity 3-year direction | Y quarterly balance sheet, FH | 0.21 (0.16 at Dec 2025) · liabilities / equity 0.45 → 0.51 · peers 0.003–0.37 ✅ | >0.4 or up 3 years running | >0.6 together with T4 | B3 |

Combination rule (niwes-principles section 4): T1 or T2 triggered **and** T3 / T4 / T5 pointing to permanent → review "adjust the portfolio" · triggered but T3–T5 say temporary → hold (H2) · no auto-sell. Every belief has a flag and every flag a belief: B1 ← T1 T2 C2 · B2 ← T3 T5 · B3 ← T4 T6 · B4 ← T5 T3.

Next dates: FY2026 results + dividend proposal (late Feb 2027; FY2025's was 25 Feb 2026) · AGM / final dividend (April 2027) · LH / Ministry of Public Health 2026 industry totals (mid-2027).

---

## 7. Is today's price cheap or expensive (for the cash-for-bargains pocket — not a quality judgement)

All history = actual year-end closes, not dividend-adjusted (FS A10).

| Measure | Today 20.90 (close 2026-12-11) | Own history | Reading |
|---|---:|---|---|
| PE on FY2025 EPS 1.00 / normal 1.02 | 20.9 / 20.5 | year-end PE 2016–25: 42.2 · 31.7 · 42.3 · 43.6 · 46.2 · 46.0 · 36.7 · 31.2 · 24.0 · 19.3 | near the bottom of its own 10 years; not <10 (P3, weak evidence) |
| PE TTM (EPS 0.98) | 21.4 (FS; yahoo 21.2) | — | same |
| PBV | 3.25 (BVPS 6.43 at 30 Sep 2026, Y) | 3.06–6.14 | near the bottom |
| Yield, total FY2025 DPS 1.00 | 4.8% | 1.3–5.2% | FS label "cheap vs itself" (90th percentile) — includes the special |
| Yield, ordinary 0.75 | 3.6% | same history | still higher than every year-end before 2025 (max 3.1% in 2024); below the 5% rule |
| 3-year average yield | 3.9% (FS) / 3.5% ordinary | — | below "about 5% on a 3–4-year average" (C6) |
| 52-week position | 17.40–22.40 → 70% | — | upper part of a narrow range |
| Peers PE / PBV / yahoo yield (Y 2026-12-14) | 21.2 / 3.23 / 3.6% | BH 21.3 / 5.67 / 4.3% · BCH 21.5 / 2.28 / 3.9% · CHG 19.6 / 2.47 / 4.0% · PR9 18.7 / 2.53 / 2.6% · THG 28.4 / 1.04 / 1.8% · RAM 8.4 / 1.07 / 0.5% | in line with the sector — the whole sector has de-rated |
| Broker targets (not Niwes) | — | DBS 23 · Morgan Stanley 25.50 · InnovestX 25 (mid-2027) | KH2, ISX 2026-11-17 |

A 20–30% drop (our number) = 16.72–14.63 baht: ordinary yield 4.5–5.1%, PE 16.4–14.3 on normal EPS. The monthly buying continues regardless of price under F4; this section only serves the separate bargain pocket.

---

## 8. As the 4th stock next to AMATA · BBL · TCAP (facts for the pick; weights are the head's later step)

| | BDMS | AMATA | BBL | TCAP |
|---|---|---|---|---|
| Business | hospitals — repeat service, no lump revenue, no credit cycle | industrial land — cyclical | bank | bank holding |
| Yield today | 3.6% ordinary (4.8% with special) | 4.5% | 5.6% | 4.6% |
| Cuts ≥10% in the data | 2 (2018, 2021 — both after one-off-gain dividends) | 6 (per its 2026-10-19 book) | — (candidates table) | — |
| Mid growth used | 5% | 5% | 2.5% | 4% |
| Year-10 DCA, mid (grows / flat) | 4.6 / 5.8% (6.2 / 7.8% on base 1.00) | 5.8 / 7.3% | 6.3 / 7.2% | 5.6 / 6.8% |
| Worst normal-profit year | −40% (2020) | −45% (2015) | not in this book | not in this book |
| Leverage | 0.2× interest-bearing debt / equity, AA+ | 0.90× (its book) | bank | bank |

What changes in the portfolio if BDMS is the 4th: sector spread widens (two banks + one cyclical → plus one defensive service); average starting yield falls; two of four names (AMATA, BDMS) would carry the C2 flag in their mid case. A single-name shock table like AMATA's section 8 is not built because no weight has been proposed.

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | Special dividend FY2025 0.25 | ND, FH note 4 | `special_dividends` BDMS 2025 = 0.25 → A1 base 0.75, yield 3.6%, gate and C2 / T2 flags recomputed | set.or.th / yahoo carry no ordinary / special tag (DC-2); the growth-exception pass was built on the 1.00 |
| 2 | Normal EPS | FH, OR p.98, AP21 | `normal_eps` below; the company publishes "core profit" every quarter in the Financial Highlights sheet | 2017–19 only at search-summary level |
| 3 | Cache EPS FY2019 0.596 | SC | check EPS × shares ≈ net profit ±10% per year; 2019 fails (0.98 expected) | A12 shows 92% payout for 2019; company basis 56% |
| 4 | FY2013 DPS | IRD vs yahoo | flag years where IRD ÷ split factor ≠ yahoo (0.20 vs 0.1814) | IRD table is in old par before FY2014 |
| 5 | "Profit can fall X% before payout hits 100%" | FS A5 tail prints "no data" | print it when payout ≤100% (26% ordinary / 2% total) | — |
| 6 | Year-to-date T4 | MD3, Y quarterly | print dividends vs OCF − capex for the latest 9M next to the annual line | annual T4 is fine while 9M26 is 0.8× |
| 7 | DCA horizon | F4 (10–20 years) | add year 20 and a "keep buying to year N" variant to `dca_report_years` | the current rule stops buying after year 10 |
| 8 | Patient-mix fields | MD&A | manual yearly fields: Thai / international growth, payor mix, occupancy | "ex Cambodia + Middle East" growth is the company's framing, not the reported number |

---

## 10. Where this book differs from the fact sheet and the candidates table (no older BDMS book exists)

| # | Fact sheet / candidates table (2026-12-14) | This book | Type |
|---|---|---|---|
| 1 | FY2025 DPS 1.00, yield 4.8%, "+33%" | ordinary 0.75 + special 0.25; ordinary yield 3.6%, ordinary growth 0% | data (special not tagged) |
| 2 | Gate PASS via growth: g = 7.0%, year-5 yield 6.7% | on the ordinary base the mid case gives 4.6%; 5% is reached only at ≥6.9%/yr. Whether the gate's own exception rule ("≥2% + rising 3 years running" — our number) still passes with ordinary DPS 0.60 / 0.70 / 0.75 / 0.75 depends on how the script treats a flat year — **not tested here** (config.json not edited) | method |
| 3 | Scenarios 7 / 8.5 / 10% (mechanical: min / mean / max of EPS windows incl. a COVID-base 17.3%) | 2 / 5 / 8% (section 4.1) | method |
| 4 | Candidates table: DCA year-10 mid 7.4 / 10.8% | 4.6 / 5.8% (ordinary base) or 6.2 / 7.8% (base 1.00) | method |
| 5 | "Dividend up 4 years running" | true for the total; ordinary flat in FY2025 | reading |
| 6 | A12 payout FY2019 92% | 56% of reported profit (cache EPS error); 87% of core | data |
| 7 | T4 ✅ | ✅ for FY2024–25; 9M26 0.8× with debt up | timing |
| 8 | "Cuts ≥10%: 2" | confirmed; both follow one-off-gain dividends, neither a fall in normal earnings (M3) | context |

---

## ค่าที่ต้องจดลง config

Head writes these into config.json; this job did not edit config.json. BDMS is not a holding — the scenarios block is given in the `{bad, mid, good, source, as_of}` shape asked for; place it where the script reads candidates' scenarios. After entry run `py C:\WORKSPACE\projects\4-MaxMahon\scripts\fact_sheet.py BDMS --refresh --out <path>` so A1 / A3 / A4 / A12 and the flags pick them up.

```json
{
  "normal_eps": {
    "BDMS": {
      "2025": 1.02,
      "2024": 1.00,
      "2023": 0.90,
      "2022": 0.79,
      "2021": 0.50,
      "2020": 0.38,
      "_source": "research/bdms-deep-dive-2026-12-14.md D1 + section 2.2: company core profit (excluding non-recurring items) / 15,892.0 M shares. FY2025 16,187 M = reported 15,848 M + 339 M after-tax special items (Hat Yai flood 75, life-long medical care provision 229, long-service award provision 40, write-off of unused assets 72 = 416 pre-tax; One Report 2025 PDF p.95 and p.98; company prints EPS* 1.02). FY2024 15,814 M = reported 15,987 M - 173 M net special gain (One Report 2025 p.98; EPS* 1.00). FY2023 14,358 M and FY2022 12,606 M: core = reported (Financial Highlights 3Q2026 sheet). FY2021 7,936 M core = reported; FY2020 6,045 M = reported 7,214 M - 1,169 M gain on divestment of Bumrungrad (analyst presentation 4Q2021 p.6). Not entered, search-summary level only: FY2019 core 10,053 M (about 0.63), FY2018 9,918 M (about 0.63), FY2017 8,021 M (about 0.52)",
      "_as_of": "2026-12-14"
    }
  },
  "growth_scenarios": {
    "BDMS": {
      "bad": 0.02,
      "mid": 0.05,
      "good": 0.08,
      "source": "research/bdms-deep-dive-2026-12-14.md section 4.1 - earnings-based: core profit CAGR FY2017-25 9.2%, FY2018-25 7.2%, FY2019-25 8.3%; reported EPS FY2015-25 7.0%; recent FY2024-25 +2.4%, 9M2026 -2.6% YoY, 2026 revenue guidance +2-4%. Payout held at about 74% of normal EPS (ordinary DPS 0.75); the FY2025 special 0.25 is not in the base. 5-year EPS window (base FY2020, COVID) rejected. Inside the 10% ceiling",
      "as_of": "2026-12-14"
    }
  },
  "special_dividends": {
    "BDMS": {
      "2025": 0.25,
      "_source": "Notice of Dividend Payment 20 Apr 2026 (investor.bdms.co.th): final 0.65 = normal 0.40 + special 0.25; Financial Highlights 4Q2025 note 4; One Report 2025 p.13",
      "_as_of": "2026-12-14"
    }
  }
}
```

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows, each with source codes dated in the source table
- D1 normal EPS FY2025 with what was removed and why: 1.02 — 339 million after-tax special items added back (flood, actuarial provisions, write-off), named one by one
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: FY2030 0.83 / 0.96 / 1.10 at 2 / 5 / 8% (ordinary base) and 1.10 / 1.28 / 1.47 (base 1.00); obstacles listed in D2 and section 5
- D15 ≥2 beliefs with sourced counter-evidence and a falsifier tied to a T flag: 4 beliefs in 5A; D16 mapping in section 6
- Must-answer items: M1 (C3 year-5 test) · M2 (payout trend) · M3 (2018 and 2021 cuts) · M4 (industry) · M5 (DCA 10 / 15 / 20 side by side) — each has its own heading and table with source + date; "not found" written for the medical-tourist count, the 2026 price-regulation status, the SEC case outcome and FY2015–16 core profit
- DCA 10 / 15 / 20-year table (price grows / price flat) for bad / mid / good: M5; config JSON block above parses as JSON (checked with `json.loads`)
- Owner's 7–12% direction: numbers reported only; no sentence says the target is or is not reached
- Files written: research/bdms-deep-dive-2026-12-14.md (this file) · data/manual_facts/BDMS.json (git-ignored via the `data/` rule) · closing-price date used: 2026-12-11 (20.90)
