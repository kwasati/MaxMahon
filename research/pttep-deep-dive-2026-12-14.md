# PTTEP deep dive 2026-12-14 — "buy this every month for 10–20 years as the 4th dividend stock: is it on the right track?"

- Created 2026-12-14/15 · job job-01-dd-pttep (desk xd73) · candidate for the 4th stock, **not held** (no cost basis; every "cost" below = today's price)
- Reference price **141.00 baht = close of 2026-12-11** (fact sheet FS; yahoo closes 8 / 9 / 11 Dec 2026: 143.00 / 144.00 / 141.00; 14 Dec 140.50 not used)
- Latest data: Q3/2026 statements (filed 30 Oct 2026) and FY2025 (filed 9 Feb 2026). Latest complete dividend year = FY2025 (8.75); FY2026 interim 4.50 is an incomplete year and is not compared with full years
- Written under docs/deep-dive.md: growth rates are earnings-based (normal EPS) with the base year stated, D15 belief table with falsifiers. The owner's 7–12% yield-on-cost target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether the target is reached. No buy / sell order (R6)
- Format = the 10-section layout of research/amata-deep-dive-2026-10-19.md (layout only; no number carried over)
- Every Niwes reference = docs/niwes-principles.md (codes C/Q/P/F/H/X · T1–T6 · D1–D18). Niwes is not on record about PTTEP or oil & gas in that file; every judgement here is ours, standing on his general rules
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · `snippet` = search-result text, page not opened · "not found" where a source was unreachable

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/xd73/facts/PTTEP_2026-12-14.md` (price 141.00 close 2026-12-11) — A1–A12, flags | FY2025 + FY2026 interim | 2026-12-14 |
| Y | yahoo via yfinance (`_desk/maxmahon/xd73/files/pttep/probe.py`, `probe2.py` → `probe_out.txt`) — annual 2022–2025, quarterly to Q3/2026, dividends, closes, BZ=F Brent futures | Q3/2026 (30 Sep 2026) | 2026-12-14 |
| SC | Screener cache `data/screener_cache/2026-12-14/PTTEP.BK.json` (`yearly_metrics`, thaifin/SETSMART) 2010–2025 | FY2025 | 2026-12-14 |
| MD25 | PTTEP MD&A FY2025 https://hub.optiwise.io/en/documents/205690/pttep-mdna-fy2025-en.pdf (local text `files/pttep/dl/mda_fy2025_en.txt`) + SET cover letter 9 Feb 2026 | FY2025 | 2026-12-14/15 |
| MD26 | PTTEP MD&A Q3/2026 https://hub.optiwise.io/en/documents/235467/pttep-mdna-3q2026-en.pdf (local `mda_q3_2026_en.txt`) + SET cover letter 30 Oct 2026 + Q3/2026 statement notes 13 and 16 | Q3/2026 | 2026-12-14/15 |
| DK | PTTEP analyst-meeting deck YE2025 (local `analyst_meeting_ye2025.txt`; source URL not recorded, text contains draft comments → lower confidence) | FY2025 | 2026-12-14 |
| OR25 | 56-1 One Report 2025 https://www.pttep.com/storage/document/annual-report/2025/pttep-2025-one-report-en.pdf | FY2025 | 2026-12-15 |
| OR22 | 56-1 One Report 2022 https://www.pttep.com/en/document/viewer/stream/87265/56-1-one-report-2022 | FY2022 | 2026-12-15 |
| AR19 | Annual Report 2019 https://www.pttep.com/en/document/viewer/stream/87268/annual-report-2019 (5-year table: EPS THB 2015–2019, volumes, unit cost) | FY2019 | 2026-12-15 |
| IR | PTTEP IR pages: dividend policy + payment table https://www.pttep.com/en/investor-relations/shareholder-information/dividend-policy-and-payments · major shareholders · credit ratings · "our journey" | Aug 2026 | 2026-12-15 |
| PR | PTTEP press releases https://www.pttep.com/en/newsroom/press-releases/{id} — 757 (FY2014) · 663 (FY2015) · 554 (FY2016) · 496 (FY2017) · 319 (FY2020) · 262 (FY2021) · 28 (FY2023) · 1147 (FY2025) · 1192 (1H2026) · 283 (G1/61 takeover, 25 Apr 2022) | as dated | 2026-12-15 |
| KI | Kaohoon International: 30 Apr 2026 (Q1/2026), 30 Oct 2026 (Q3/2026), https://www.kaohooninternational.com/markets/595680 (5-year plan 2027–2031, 30 Nov 2026), /markets/574470 (concession expiries) | as dated | 2026-12-15 |
| WB | World Bank Commodity Price Data: annual file `CMO-Historical-Data-Annual.xlsx` (thedocs.worldbank.org, to 2024) + Pink Sheet local copy with 2025 (Brent 69.04, Dubai 68.35) | 2024 / 2025 | 2026-12-14 |
| FR | FRED: DCOILBRENTEU (EIA Brent spot, daily) and POILDUBUSDM (IMF Dubai, monthly) via fredgraph.csv | 8 Dec 2026 / Oct 2026 | 2026-12-14 |
| EP | EPPO energy statistics tables 3.1-1Y / 3.1-1 (gas supply), 3.2-2Y (consumption), 5.2-2Y (generation by fuel) https://www.eppo.go.th/wp-content/uploads/2026/04/T03_01_01-2.xls (local `files/industry/`) | Sep 2026 | 2026-12-14/15 |
| DMF | Department of Mineral Fuels reserve workbooks (local `files/industry/dmf_gas_reserves.xlsx`, `dmf_p1_gas.xlsx`; original dmf.go.th URL not recorded) | 31 Dec 2025 | 2026-12-14 |
| NT | The Nation: 27 Aug 2026 https://www.nationthailand.com/business/economy/40070343 (reserve life, LNG share, licensing rounds) · 22 Sep 2026 /40071316 · 13 Dec 2018 /noname/30360356 (G1/G2 bid terms) · 9 Sep 2026 /news/policy/40070826 (draft PDP) · 4 Dec 2026 /40074259 | as dated | 2026-12-15 |
| IEA | IEA World Energy Outlook 2026 executive summary https://www.iea.org/reports/world-energy-outlook-2026/executive-summary (Nov 2026) + WEO 2025 (12 Nov 2025), local text extracts | 2025 base | 2026-12-15 |
| OP | OPEC World Oil Outlook 2026 press release 18 Jun 2026 https://www.opec.org/pr-detail/1854607-18-june-2026.html (`snippet`) | 2025 base | 2026-12-15 |
| EIA | EIA Short-Term Energy Outlook 8 Dec 2026 https://www.eia.gov/outlooks/steo/report/global_oil.php | 3 Dec 2026 | 2026-12-15 |
| WBO | World Bank Commodity Markets Outlook 28 Oct 2026 (press coverage of https://www.worldbank.org/en/news/press-release/2026/10/28/commodity-markets-outlook-october-2026) | Oct 2026 | 2026-12-15 |
| KR | Krungsri Research EV outlook 2026–28 (`snippet`) · EY tax alert 2025-0433 (carbon tax) | 2025–26 | 2026-12-15 |
| CN | research/niwes-candidates-2026-12-14.md section 2 (AMATA / BBL / TCAP same-day DCA numbers) | 2026-12-11 closes | 2026-12-14 |
| CALC | Our arithmetic: `_desk/maxmahon/xd73/files/pttep/calc.py` (uses `dca_yoc` from scripts/fact_sheet.py), `oil.py`, `oil2.py` | — | 2026-12-15 |

Unreachable / not found this round: FY2008–FY2011 and FY2013–14 EPS in baht from the company (old financial page 404, highlights page shows 2023–2025 only) · FY2023 normal / non-operating split · Arthit, Yadana, Zawtika expiry years · exact G1/61–G2/61 PSC term and price-formula weights · PDP gas share for 2037 (PDP not approved) · any SEC Thailand case (search level only; sec.or.th not queried) · share of PTTEP revenue sold to PTT (not extracted) · set.or.th (JS), bangkokpost / kaohoon.com / prachachat (blocked).

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% target is not judged):**

1. **Yield today clears the 5% rule on normal profit.** FY2025 DPS 8.75 ÷ 141.00 = **6.2%** · 3-year average 6.6% (FS A10). FY2025 reported EPS 15.18; **normal EPS 14.00** after removing USD 143 million of non-operating gains (MD25) → payout 62.5% of normal profit (company's own figure: 64%).
2. **The dividend follows the oil price — closely in direction, and every big oil fall was a dividend cut.** 2009 Dubai −34% → DPS −51% · 2014–15 Dubai −8% / −47% → DPS −25% / −33% · 2020 Dubai −33% → DPS −29%. Year-on-year correlation 2009–2025 = 0.71; DPS and Dubai moved the same way in 12 of 17 years (section 2.2). Recovery took 3 / 5 / 2 years. Dividends were paid every year including the FY2015 loss year (EPS −8.24, DPS 3.00).
3. **FY2025 is a usable base year; 2026 is not.** Dubai averaged 69.4 in 2025 against 76.0 for 2008–2025 and 66.6 for 2016–2025 (WB, FR). 2026 is a war-spike year (Dubai 92.25 in 9M; Brent monthly 66 → 124 → 96, EIA): 9M/2026 normal profit USD 2,104 million vs 1,287 a year earlier (MD26). EIA sees Brent 85 in 2027 and 77 by Q4/2027; the World Bank 79; the pre-war EIA forecast for 2026 was 56.
4. **Earnings growth at a constant oil price was 4.4–5.8%/yr, bought with volume.** Normal EPS FY2018 9.43 → FY2025 14.00 at the same Dubai price (69.2 vs 69.4) = 5.8%/yr; FY2019 → FY2025 = 4.4%/yr. Sales volume over 2018–2025 rose 7.6%/yr (305,522 → 509,906 BOED) while the price per barrel fell 6% — growth came from acquisitions and the Erawan/Bongkot takeover, not margin. The company's own plan is +3.4%/yr volume to 2031 and was cut for 2027–28 in the Nov 2026 update. Scenarios proposed: **0 / 3 / 5%** (section 4.1), against the fact sheet's mechanical 1.5 / 5.8 / 10%.
5. **Year-5 dividend (FY2030): 8.75 / 10.14 / 11.17 baht** = 6.2% / 7.2% / 7.9% of today's price — C2 flag clear in all three cases. These are trend lines; an oil year like 2015–16 or 2020 would put the actual DPS at 3.0–4.25 in history, `guess:` 3.7–4.4 at Dubai 55 on today's volume (section 4.4).
6. **D8 — the industry is not shrinking in demand terms, but the home resource is short-lived and must be replaced constantly.** Thai gas consumption 2025 = 4,422 MMSCFD, 7% below the 2015 peak; domestic production 28% below its 2014 peak; LNG went from 0 to 27% of supply (EP). Thai proved gas reserves cover 4.5–4.6 years, proved + probable 8.3–8.6 (DMF, NT). PTTEP's own reserve life is 6.9 years (1,838 MMBOE, MD25). Erawan/Bongkot PSCs started Apr 2022 with a 10-year production period on record (NT 2018; full term not confirmed). Global outlook: IEA STEPS has oil peaking around 2030 (96 mb/d in 2050), gas flat from the mid-2030s; IEA CPS and OPEC have no peak (section 3A).
7. **Balance sheet is light on debt, heavy on decommissioning.** Interest-bearing debt / equity 0.25 (Q3/2026, Y) · ratings Baa1 / BBB+ / BBB+ / AAA(tha) · but long-term provisions are 141,850 million baht, as large as total debt 143,379 (Y). Cash fell from 133,850 (2024) to 73,075 million (2025) after 31.6 bn of acquisitions; in 9M/2026, with oil at 92, free cash flow 37,678 million only just covered dividends paid 36,325 million (Y).
8. **Concentration fact for the 4-stock plan:** PTTEP's cut years (2009, 2015, 2020) are the same years AMATA cut (research/amata-deep-dive-2026-10-19.md section 2.5), and 2020 is also the Bank of Thailand cut year for banks.

**Decisions left to Art + head:** (a) accept 0 / 3 / 5% as the earnings-based scenarios or set others; (b) whether a dividend that has been cut 25–51% four times in 18 years fits "paid every month for 10–20 years regardless of price" — the DCA table treats it as a smooth line, the history is not; (c) whether the overlap of cut years with AMATA matters for a 4-name portfolio; (d) the cache has two wrong EPS years (2015, 2017 — section 10) that hide a LOSS flag.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year — company table (IR) vs yahoo (FS A1) + company EPS

Method: interim (XD Aug of year N) + final (XD Feb–Mar of N+1) = FY N. yahoo values before FY2013 are scaled (e.g. 5.2826 for 5.42) — percentage changes agree. No payment is labelled special in the IR table. Par 1 baht since 2006.

| FY | DPS (IR) | Interim + final | yahoo (FS A1) | YoY | EPS reported, baht | Payout on reported EPS | Company's payout (USD basis, IR / AR19) |
|---|---:|---|---:|---:|---:|---:|---|
| 2008 | 5.42 | 2.86 + 2.56 | 5.2826 | +65% | not found | — | — |
| 2009 | 2.68 | 1.48 + 1.20 | 2.6121 | **−51%** | not found | — | — |
| 2010 | 5.03 | 2.55 + 2.48 | 4.9026 | +88% | 11.93 (SC only) | 42% | — |
| 2011 | 5.40 | 2.61 + 2.79 | 5.2632 | +7% | 13.50 (SC only) | 40% | — |
| 2012 | 5.80 | 2.80 + 3.00 | 5.7290 | +7% | 17.08 (AR2012 `snippet`; SC 16.72) | 34% | — |
| 2013 | 6.00 | 3.00 + 3.00 | 6.00 ✓ | +3% | 14.07 (SC only) | 43% | — |
| 2014 | 4.50 | 3.00 + 1.50 | 4.50 ✓ | **−25%** | 5.19 (SC only) | 87% | — |
| 2015 | 3.00 | 1.00 + 2.00 | 3.00 ✓ | **−33%** | **−8.24** (AR19; SC wrongly 4.77) | loss | N/A (loss) |
| 2016 | 3.25 | 0.75 + 2.50 | 3.25 ✓ | +8% | 2.76 (AR19; SC 2.56) | 118% | 98% |
| 2017 | 4.25 | 1.50 + 2.75 | 4.25 ✓ | +31% | **4.54** (AR19; SC wrongly 9.27) | 94% | 90% |
| 2018 | 5.00 | 1.75 + 3.25 | 5.00 ✓ | +18% | 8.69 (AR19) | 58% | 55% |
| 2019 | 6.00 | 2.25 + 3.75 | 6.00 ✓ | +20% | 11.72 (AR19) | 51% | 49% |
| 2020 | 4.25 | 1.50 + 2.75 | 4.25 ✓ | **−29%** | 5.65 (OR22) | 75% | 77% |
| 2021 | 5.00 | 2.00 + 3.00 | 5.00 ✓ | +18% | 9.70 (OR22) | 52% | 50% |
| 2022 | 9.25 | 4.25 + 5.00 | 9.25 ✓ | +85% | 17.94 (OR22; SC 18.41) | 52% | 53% |
| 2023 | 9.50 | 4.25 + 5.25 | 9.50 ✓ | +3% | 18.89 (PR 28 / OR25; SC 19.49) | 50% | 49% |
| 2024 | 9.625 | 4.50 + 5.125 | 9.625 ✓ | +1% | 19.86 (MD25; SC 19.78) | 48% | 49% |
| 2025 | **8.75** | 4.10 + 4.65 | 8.75 ✓ | −9% | 15.18 (MD25; SC 14.97) | 58% | 59% of net · 64% of normal |
| 2026 interim | 4.50 | XD 14 Aug 2026 | 4.50 ✓ | interim +10% vs 4.10 | 9M 13.54 (Y) | — | 44% of 1H net · 39% of 1H normal · **incomplete year** |

Reading: every year agrees on two sources (IR + yahoo, DC-1). Four cuts ≥10% (2009, 2014, 2015, 2020) + one −9% (2025). Two consecutive cuts once (2014–15 = the T1 condition). Dividend paid in the FY2015 loss year and at 118% / 94% of baht EPS in 2016–17 — the board supported the dividend through the trough from cash. Of the 4.65 final for FY2025, 0.65 carries no dividend tax credit (petroleum-income-taxed earnings; SET filing 9 Feb 2026).

Dividend CAGR by window (FS A3): 5y 15.5% (base FY2020 = COVID/oil trough, not usable) · 10y 11.3% (base FY2015 = trough and loss year, not usable) · 15y 3.9% (base FY2010, Dubai 78) · 20y 6.2%. From the FY2008 peak (5.42, Dubai 94) to FY2025 (8.75, Dubai 69): 2.9%/yr over 17 years.

### 2.2 How much of the dividend follows the oil price — DPS vs average Dubai / Brent, 2008–2025

Dubai and Brent = World Bank annual averages (WB) for 2008–2024, cross-checked with FRED (FR): largest gap Dubai 2022 97.05 (WB) vs 95.29 (FR); all other years within 0.6. 2025: Dubai 69.39 (FR) / 69.36 (PTTEP's own MD25) / 68.35 (WB Pink Sheet) · Brent 69.14 (FR) / 69.04 (WB) / 68.10 (BZ=F futures, Y).

| FY | Dubai $/bbl | Brent $/bbl | Dubai YoY | DPS | DPS YoY | Baht of DPS per $ of Dubai | Note |
|---|---:|---:|---:|---:|---:|---:|---|
| 2008 | 93.78 | 97.64 | — | 5.42 | +65% | 0.058 | record then |
| 2009 | 61.75 | 61.86 | −34% | 2.68 | **−51%** | 0.043 | **cut 1** — global crisis |
| 2010 | 78.06 | 79.64 | +26% | 5.03 | +88% | 0.064 | |
| 2011 | 106.03 | 110.94 | +36% | 5.40 | +7% | 0.051 | |
| 2012 | 108.90 | 111.97 | +3% | 5.80 | +7% | 0.053 | |
| 2013 | 105.43 | 108.86 | −3% | 6.00 | +3% | 0.057 | |
| 2014 | 96.66 | 98.94 | −8% | 4.50 | **−25%** | 0.047 | **cut 2** — oil collapsed in H2; impairment USD 997 m (PR 757) |
| 2015 | 51.18 | 52.37 | −47% | 3.00 | **−33%** | 0.059 | **cut 3** — net loss USD 854 m, impairment USD 1,385 m (PR 663) |
| 2016 | 41.20 | 44.05 | −19% | 3.25 | +8% | 0.079 | paid 118% of EPS |
| 2017 | 53.12 | 54.39 | +29% | 4.25 | +31% | 0.080 | impairment USD 558 m (PR 496) |
| 2018 | 69.15 | 71.07 | +30% | 5.00 | +18% | 0.072 | |
| 2019 | 63.18 | 64.03 | −9% | 6.00 | +20% | 0.095 | sales volume +15% (305,522 → 350,651 BOED, AR19) |
| 2020 | 42.17 | 42.30 | −33% | 4.25 | **−29%** | 0.101 | **cut 4** — COVID |
| 2021 | 68.81 | 70.44 | +63% | 5.00 | +18% | 0.073 | |
| 2022 | 97.05 | 99.82 | +41% | 9.25 | +85% | 0.095 | Erawan/Bongkot taken over Apr 2022 |
| 2023 | 81.98 | 82.62 | −16% | 9.50 | +3% | 0.116 | |
| 2024 | 79.66 | 80.70 | −3% | 9.625 | +1% | 0.121 | |
| 2025 | 69.39 | 69.14 | −13% | 8.75 | −9% | 0.126 | |
| 9M 2026 | 92.25 (MD26) | 96.4 YTD (FR) | +29% vs 9M25 | interim 4.50 | — | — | war spike; incomplete year |

**The four cuts ≥10% (FS A2, IR):**

| Cut year | DPS before → after | Cut | Dubai that year | Back to the old level | Years |
|---|---|---:|---|---|---|
| 2009 | 5.42 → 2.68 | −50.6% | 93.8 → 61.8 (−34%) | FY2012 (5.80) | 3 |
| 2014 | 6.00 → 4.50 | −25.0% | 105.4 → 96.7 (−8%; H2 collapse) | FY2019 (6.00) | 5 |
| 2015 | 4.50 → 3.00 | −33.3% | 96.7 → 51.2 (−47%) | FY2017 partly (4.25), FY2019 fully | 3 (FS) |
| 2020 | 6.00 → 4.25 | −29.2% | 63.2 → 42.2 (−33%) | FY2022 (9.25) | 2 |

Measures (CALC, 17 year-on-year pairs 2009–2025): correlation of DPS change with Dubai change **0.71** · fitted slope 0.85 (a 10% move in Dubai went with an 8.5% move in DPS, plus ~6%/yr drift) · same direction in 12 of 17 years · the 5 opposite years (2013, 2016, 2019, 2023, 2024) were all small Dubai moves or years when the board held the dividend against a falling price. Level correlation is lower (0.43 for 2008–2025; 0.68 for 2008–2021) because the dividend per dollar of oil roughly doubled, 0.05 (2009–2015) → 0.12 (2023–2025): volume doubled (305,522 BOED in 2018 → 509,906 in 2025, AR19 / MD25) and payout sits near 50–60% instead of 35–45%.

What damps the link: 72% of sales volume is gas (MD25), priced by formula with a partial, lagged oil link (broker notes: 6–12 month lag on >70% of volume — `snippet`); the realised gas price moved only 5.80–6.39 $/MMBTU while Dubai moved 70 → 96 (MD26). Liquids (28% of volume, 42% of revenue) carry the direct oil exposure: 67.13 $/BOE in 2025 → 89.30 in 9M/2026.

### 2.3 Normal EPS — reported profit minus the company's "non-operating items"

PTTEP's MD&A splits net profit into "profit from normal operations" and "non-operating items" (impairment, oil-price hedging gain/loss, FX and its tax effect, bargain-purchase gains, exploration write-offs). Normal EPS here = reported baht EPS × normal profit ÷ net profit (both USD); shares 3,970 million throughout.

| FY | Net profit USD m | Normal operations USD m | Non-operating USD m | What was removed (source) | Reported EPS | **Normal EPS** | Dubai |
|---|---:|---:|---:|---|---:|---:|---:|
| 2014 | 677 | 1,538 | −861 | impairment 997 (PTTEP Australasia, Mariana Oil Sands), hedging gain 197 (PR 757) | 5.19 (SC) | ≈12.3 (derived at the year's implied FX; baht EPS not from company) | 96.7 |
| 2015 | −854 | 718 | −1,572 | impairment 1,385 + deferred tax from baht depreciation; hedging gain 120 (PR 663, 554) | −8.24 | `guess:` ≈6.2 (718 × 34.25 ÷ 3,970; FX assumed) | 51.2 |
| 2016 | 372 | ≈464 (derived: 836 = "+80%") | ≈−92 | impairment 47 (PR 554) | 2.76 | ≈3.44 (derived) | 41.2 |
| 2017 | 594 | 836 | −242 | impairment 558 Mariana Oil Sands (PR 496) | 4.54 | 6.39 | 53.1 |
| 2018 | 1,120 | 1,215 | −95 | Montara divestment loss 58, Australian deferred-tax write-off 54 (AR19) | 8.69 | **9.43** | 69.2 |
| 2019 | 1,569 | 1,445 | +124 | FX and tax gains (AR19) | 11.72 | **10.79** | 63.2 |
| 2020 | 720 | 781 (`snippet`) | −61 | impairment 91 (Mariana, Yetagun) (PR 319) | 5.65 | ≈6.13 (snippet-level) | 42.2 |
| 2021 | 1,211 | 1,479 | −268 | Oman Block 61 bargain purchase +342, Brazil write-off −145, impairment −183, hedging losses (OR22) | 9.70 | 11.85 | 68.8 |
| 2022 | 1,999 | 2,647 | −648 | Montara settlement provision 129, impairment 300 (Mozambique incl. goodwill, Brazil), hedging losses (OR22) | 17.94 | 23.76 | 97.1 |
| 2023 | 2,208 | not found (≈2,302 derived from payout 49% of net / 47% of normal, IR) | ≈−94 | — | 18.89 | ≈19.7 (derived) | 82.0 |
| 2024 | 2,227 | 2,262 | −35 | exploration write-off 58, hedging −9, FX +32 (MD25, DK) | 19.86 | **20.17** | 79.7 |
| **2025** | **1,830** | **1,687** | **+143** | **+96 bargain-purchase gain on Algeria Touat · +57 oil-price hedging gain · +18 tax effect of FX · +11 FX and others · −39 exploration write-off (AC/RL12, Mexico Block 29)** (MD25 lines 241–259; item split from DK) | **15.18** | **14.00** | 69.4 |
| 9M 2026 | 1,653 | 2,104 | −451 | goodwill impairment USD 200 m = 6,642 M baht on Malaysia Block K (Kikeh / SNP fields shut for FPSO restoration; statement note 16) + oil-price hedging losses (Q1 ≈ −253, MD26 / KI) | 13.54 | ≈17.2 (same ratio method) | 92.3 |

Why remove them: none of these items recurs from operations — a bargain-purchase gain is an accounting gain on an acquisition, hedging results reverse with the oil price, impairments are write-downs of past investment. Check: 1,687 ÷ 1,830 × 15.18 = 13.99; alternative 1,687 × (60,273 ÷ 1,830) ÷ 3,970 = 14.00 (CALC).

The more important "abnormal" in this business is not the one-off line but the oil price itself: normal EPS ran from ≈3.4 (2016, Dubai 41) to 23.8 (2022, Dubai 97). A normal EPS is only comparable with another at a similar oil price — used that way in section 4.1.

### 2.4 Revenue, profit, cash (million baht; Y for 2022–2026, SC earlier)

| Year | Revenue | Net profit | OCF | Capex | OCF − capex | Dividends paid | Cash at year-end | Note |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2014 | 247,817 | 21,490 | 140,209 | 97,633 | 42,576 | ~17,865 (est.) | 129,740 | impairment year |
| 2015 | 185,771 | −31,590 | 98,754 | 73,029 | 25,725 | ~11,910 (est.) | 108,100 | loss year, dividend paid |
| 2020 | 160,401 | 22,664 | 86,674 | 33,515 | 53,159 | ~16,872 (est.) | 111,257 | capex cut by two-thirds |
| 2022 | 331,350 | 70,901 | 165,442 | 66,179 | 99,263 | 28,780 | 122,324 | |
| 2023 | 300,694 | 76,706 | 151,851 | 83,184 | 68,667 | 36,720 | 137,542 | |
| 2024 | 312,310 | 78,824 | 202,301 | 106,438 | 95,863 | 38,705 | 133,850 | |
| 2025 | 281,449 | 60,273 | 150,401 (Y) / 146,940 (SC) | 120,980 | 29,421 / 25,960 | 36,622 | **73,075** | + 31,590 paid for acquisitions |
| 9M 2026 | 261,620 | 53,741 | 143,432 | 105,754 | **37,678** | 36,325 | 76,879 | Dubai 92; capex running 141 bn/yr annualised |

Reading: in trough years the company protected cash by cutting capex (2020: 33.5 bn vs 103.8 bn in 2019) and the dividend together. 2025–2026 is the opposite phase — capex at a record (5-year plan USD 33–34 bn), so even at 92-dollar oil the dividend took all free cash flow in 9M/2026.

### 2.5 Debt and liabilities (million baht, Y)

| | 31 Dec 2024 | 31 Dec 2025 | 30 Sep 2026 |
|---|---:|---:|---:|
| Interest-bearing debt incl. leases | 127,834 | 126,774 | 143,379 |
| of which leases | 32,826 | 36,178 | 33,621 |
| Equity (parent) | 535,595 | 519,305 | 569,769 |
| Debt / equity | 0.24 | 0.24 | **0.25** (company: 0.25×, MD26) |
| Cash + short-term investments | 143,741 | 77,927 | 87,660 |
| Net debt | net cash | 17,520 | 32,879 |
| Long-term provisions (mostly decommissioning) | 149,553 | 134,467 | **141,850** |
| Total liabilities / equity (FS A6) | 0.80 | 0.80 | 0.81 |
| Goodwill | 45,992 | 43,544 | 39,552 (after the 6,642 impairment) |

FS A6 identity check FY2025: 414,369 liabilities + 519,305 parent equity + 263 minorities = 933,937 = total assets (Y) — no ⛔ row. Ratings: Moody's Baa1 · S&P BBB+ · Fitch BBB+ · TRIS AAA, all stable (IR; OR25 dates them Feb–Jul 2025). Peer D/E on yahoo's definition: PTTEP 25% · PTT 57% · TOP 46% · BANPU 159% (Y, 2026-12-14).

---

## 3. D1–D18 one by one

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **Yes: 6.2%** (8.75 ÷ 141.00) · 3-year average 6.6% · trailing two payments (4.65 + 4.50 = 9.15) 6.5% · **Normal EPS FY2025 = 14.00** vs reported 15.18: removed USD +143 m of non-operating items — Algeria Touat bargain-purchase gain +96, oil-price hedging gain +57, FX tax effect +18, FX/others +11, exploration write-off −39 — because none comes from producing and selling petroleum (section 2.3) · DPS 8.75 = 62.5% of normal EPS → paid from normal profit · LOSS check: the fact sheet says "no loss year in 10 years" — **wrong**: FY2015 was a loss (EPS −8.24, AR19) and 3.00 was paid; the cache carries 4.77 (section 10), so the flag could not light whichever 10-year window the script uses | FS A10 A12 · MD25 (9 Feb 2026) · DK · AR19 | number+person | high |
| D2 year-5 dividend ≥5% of today's price? | **Yes in all three cases — as a trend line.** Base FY2025 DPS 8.75 (Dubai 69.4, a mid-cycle year), payout held at the FY2025 level, normal-EPS growth 0 / 3 / 5% (section 4.1) → FY2030 DPS **8.75 / 10.14 / 11.17** = 6.2% / **7.2%** / 7.9% of 141.00 (CALC) · DPS could fall 19% (to 7.05) and still be 5% of today's price · Confidence rests on: volume plan 510 → 624–649 KBOED by 2030–31 (KI 30 Nov 2026), Contract 4 extended to 2038 (PR 1147), new MTJDA A-18 PSC from 1 Jan 2026 (MD26), unit cost 28–31 $/BOE · **Obstacles:** (1) oil price — at Dubai 41–53 (2016–17, 2020) the DPS was 3.00–4.25 = 2.1–3.0% of today's price; (2) reserve life 6.9 years means growth must be bought or found every year; (3) the plan volumes for 2027 and 2028 were cut from 587 / 625 to 570 / 582 in one year (MD25 vs KI); (4) capex at record absorbs free cash flow (section 2.4); (5) Erawan/Bongkot PSC terms (section 3A) | CALC · MD25 · MD26 · KI | number+person | medium |
| D3 (only if yield 2–3%) | Not applicable — yield is 6.2%, PTTEP enters through C1, not the growth exception C3. Fact for the record: dividend streak = 0 years (FY2025 −9%); payout moved 34–43% (2010–13) → 49–59% (2022–25), so part of the long-run DPS growth is payout widening (A12) | FS A1 A12 · IR | number | high |
| D4 if business dips, can the dividend hold? | **History says no — it is cut, but never to zero.** EPS can fall 41.5% before payout hits 100% (FS A5 tail; 37.5% on normal EPS 14.00) · real falls were bigger: 2014 −63% (FS), 2015 a loss, 2020 −52% (11.72 → 5.65) · the board paid 118% / 94% of EPS in 2016–17 and paid in the loss year, i.e. it leans on cash in a trough but still cut 25–51% each time · cash at end-2025 covers 2.0 years of the FY2025 dividend (FS); Q3/2026 cash + short-term investments 87,660 M = 2.4 years (Y) · Niwes C4 asks "even if business falls somewhat, the dividend level is kept" — for PTTEP the record is four cuts ≥25% in 18 years | FS A2 A5 · IR · AR19 · Y | number+person | high |
| D5 revenue / profit / dividend streaks, breaks, why | Revenue up 9 of 15 years; streak 0 (2025 −10%: selling price 46.78 → 43.82 $/BOE, MD25) · EPS streak 0 (2025 −24% reported, −31% normal) · dividend streak 0 (FY2025 −9%) · every break in 2009 / 2014–15 / 2020 / 2025 = an oil-price fall; each was temporary (2–5 years) · 2026 is up again on price (9M net profit +28%, MD26) · the pattern is "follows the commodity", not "rises every year" (C7 not met, and C7 itself is unconfirmed) | FS A1 A5 · MD25 · MD26 | number+person | high |
| D6 how old, how big | Established **20 June 1985**; listed on SET **10 June 1993** (IR "our journey": "On June 10, 1993, PTTEP became a listed company on the Stock Exchange of Thailand"; OR25 marks the 40th anniversary in 2025) → 41 years / 33 years listed · dividend paid 27 years without a gap (FS A1, 1999–2025; IR table goes back further) · market cap 557.8–559.8 bn baht at 141.00 (Y, SC) — among the largest on the SET · written to manual_facts | IR · OR25 · FS · Y | number | high |
| D7 does management look after shareholders? | Policy: "…an annual dividend payout of not less than 30% of net income after tax" (IR; same wording AR19, OR22, OR25; approval date not found) · paid vs policy: 48–118% of reported EPS every year 2014–2025 (section 2.1), never below the floor, paid in the loss year · no share issuance since at least 2022 (3,970 M shares, Y); no buyback either · **Controlling shareholder:** PTT 63.79% + its wholly-owned Siam Management Holding 1.50% (17 Aug 2026), free float 34.70% (IR) — PTT is state-controlled and is also the buyer of most of PTTEP's gas (share of revenue not extracted this round) · the 2018 Erawan/Bongkot bids were won with a price constant of 116 baht/MMBtu, described then as a ~550 bn baht discount to consumers over the contract (NT 13 Dec 2018) — an example of national-energy priorities setting the price · Montara (2009 spill): class action settled AUD 192.5 M, USD 129 M provision in 2022, concluded 30 Apr 2025 (OR22, OR25) · SEC Thailand cases on PTTEP or executives: none found (search level; sec.or.th not queried — DC-4 not fully met) · CEO: Montri Rawanchaikul signed the 9 Feb 2026 letter; the 30 Oct 2026 signatory name did not extract — not verified whether it changed | IR · OR25 · OR22 · NT | person | medium |
| D8a is the industry declining? | **Demand: no, flat at home and still growing in two of three global outlooks. Home resource: mature and short-lived.** Numbers in section 3A | EP · DMF · IEA · OP · NT | person | medium |
| D8b what disrupts it easily, already happening? | Section 3A table: oil-price shocks (happening — 2026 war spike both ways) · PSC expiry / state terms (happened 2022; next 2029–2038) · LNG displacing Gulf gas (happening since 2011, but LNG was the dearer source in 2026) · renewables in the draft PDP "no new large gas plants 2026–2037" (draft, not approved) · EVs (Thailand 21.9% of new passenger registrations 2025, 35% in Aug 2026 — `snippet`) hit liquids demand, 28% of PTTEP volume · carbon tax 200 baht/tCO2e in oil excise (Cabinet 21 Jan 2025), Climate Change Act expected 2027 | section 3A | person | medium |
| D9 market leader? why can't rivals catch up? | **In Thailand, yes.** Erawan (G1/61) 816 + Bongkot (G2/61) 788 MMSCFD in 2025 = 55% of Thai domestic gas production 2,936 (EP field columns; both PTTEP-operated since Apr 2022), plus Arthit, S1, Sinphuhorm 90%, MTJDA, and Myanmar Zawtika / Yadana 62.96% · 69% of PTTEP sales volume comes from Thailand + MTJDA (DK) · advantage = operatorship of the national fields, infrastructure in place, state parent, unit cost 28–31 $/BOE · but it is a **price-taker**: oil is a world price and Thai gas terms are set in state PSCs — a Niwes-style "No. 1 that competitors cannot fight" (Q2, unconfirmed wording) only in volume, not in pricing power · globally small (550 KBOED) | EP · DK · MD25 · PR 283 | person | medium |
| D10 cash ample? | **Adequate; thinner than two years ago.** Cash 76,879 + short-term investments 10,781 M (30 Sep 2026) vs current debt 40,478 M and annual dividend ~36,600 M (Y) · cash 133,850 (2024) → 73,075 (2025) after capex 120,980 + acquisitions 31,590 · OCF − capex 2022–24 = 263,793 M vs dividends 104,205 M = 2.5× · 2025: 29,421 vs 36,622 = **0.8×** · 9M/2026: 37,678 vs 36,325 = 1.04× at Dubai 92 · A7 (FS): 2011, 2012, 2016, 2021 were negative years, 2017, 2019, 2025 below 1× | Y · FS A7 | number | high |
| D11 low debt vs industry? | **Yes on interest-bearing debt:** 0.25× equity (Q3/2026) vs PTT 0.57, TOP 0.46, BANPU 1.59 (yahoo definition) · investment-grade ratings · total liabilities / equity 0.80–0.81, flat four years, T6 not flagged (FS) · not in the debt line: decommissioning provisions 141,850 M (section 2.5) | Y · IR · FS A6 | number | high |
| D12 crises 2008 / 2020: paid? cut? recovered? | Paid every year · FY2008 raised (+65%, record oil in H1) → FY2009 cut 51%, back in 3 years · FY2020 cut 29%, back in 2 years · the worst episode was not a "crisis year" of the checklist but the 2014–16 oil slump: two cuts running (−25%, −33%), a loss year, 5 years to regain 6.00 | IR · FS A2 | number | high |
| D13 hidden assets? | **None found that the market ignores.** The asset is reserves: proved 1,838 MMBOE (31 Dec 2025, MD25) · enterprise value ≈ 557.8 bn + net debt 32.9 bn = 590.7 bn baht = ≈321 baht per proved BOE (CALC) · Mozambique LNG: 8.5% of Moz LNG1 HoldCo carried at USD 808.7 M after a July 2026 restructuring with "no gain or loss"; force majeure lifted per OR25 — optionality, not hidden value · price ≈ book (PBV 0.98 on Q3/2026 BVPS 143.7, Y) | MD25 · MD26 note 13 · Y | number+person | medium |
| D14 is today's price reasonable? | PE 9.3 on FY2025 reported EPS 15.18 · **10.1 on normal EPS 14.00** · 7.9 on trailing-12-month EPS 17.95 (Y) — the trailing figure is earned at Dubai ≈90 · PBV 0.98 · yield 6.2% = 70th percentile of its own 10 year-end yields, FS label "middle vs itself" (our rule) · 52-week range 107.00–167.00 → 57% of the range · P3 "PE < 10" (weak evidence): passes on reported and trailing, borderline on normal · a 20–30% fall = 98.7–112.8 baht → 7.8–8.9% on the FY2025 dividend; the share traded 94.75–130 during 2025 (Y) | FS A10 · Y · section 7 | number+person | high |
| D15 what do we want to believe? | Table in section 5A (4 beliefs, each with counter-evidence + falsifier tied to a T flag) | — | person | — |
| D16 "wrong-track" flags | Section 6: T1–T6 defined for an oil & gas producer, each mapped to a D15 belief; state today: T1 ✅ (one year down, −9%) · T2 ✅ · C2 ✅ · T3 watch (normal EPS −31% in FY2025, up in 9M/2026) · T4 watch (2025 below 1×) · T5 watch · T6 ✅ | FS · CALC | number+person | — |
| D17 good enough to add? what concentration grows? | Facts, no recommendation: it would be the only energy / commodity name next to AMATA (industrial estates) and two banks (BBL, TCAP) — a new sector, a state-controlled issuer, the highest starting yield of the four (6.2% vs 4.5 / 5.6 / 4.6%, CN) · but its dividend-cut years 2009, 2015, 2020 coincide with AMATA's cut years 2009, 2015, 2020, and 2020 with the banks' — the four names would not have diversified the income in those years · its cuts are deeper than the banks' (−25 to −51%) · Art does not use the 5-stock / 5-industry rule (2026-10-19) | CN · AMATA book section 2.5 · IR | person | — |
| D18 (AMATA-specific) lumpy revenue / suspicious cache EPS | Not an AMATA question, but the same check was run: the cache EPS column is wrong for PTTEP in **FY2015 (4.77 vs −8.24 reported)** and **FY2017 (9.27 vs 4.54)**; smaller gaps 2016, 2022–2025 (section 10). Effect: the fact sheet's 10-year EPS CAGR 12.1% uses base 4.77 for a loss year → not usable; the LOSS flag is missed. The PTTEP analogue of "lumpy land sales" is the oil price: answered in 2.2 and D5 | SC · AR19 · OR22 | number | high |

---

## 3A. D8 — is oil & gas exploration and production an industry in long decline? (Must-answer 1)

### Thailand natural gas, MMSCFD (EP — EPPO tables 3.1-1Y, 3.2-2Y, 5.2-2Y; data to Sep 2026)

| Year | Domestic production (incl. MTJDA) | Myanmar pipeline | LNG | Total supply | Consumption | Gas share of power generation |
|---|---:|---:|---:|---:|---:|---:|
| 2010 | 3,506 | 853 | 0 | 4,359 | 4,039 | 71.9% |
| 2014 | **4,073 (peak)** | 843 | 182 | 5,098 | 4,669 | 64.7% |
| 2015 | 3,850 | 923 | 339 | 5,112 | **4,764 (peak)** | 66.9% |
| 2019 | 3,623 | 737 | 657 | 5,017 | 4,762 | 57.5% |
| 2020 | 3,261 | 694 | 743 | 4,699 | 4,368 | 55.3% |
| 2022 | 2,620 (trough — Erawan handover) | 684 | 942 | 4,246 | 4,151 | 53.1% |
| 2023 | 2,654 | 555 | 1,455 | 4,664 | 4,410 | 58.0% |
| 2024 | 2,889 | 495 | 1,386 | 4,770 | 4,596 | 57.9% |
| 2025 | 2,936 | 422 | 1,230 | 4,588 | 4,422 | 54.2% |
| 9M 2026 | 2,974 | 413 | 1,574 | 4,961 | 4,844 | not parsed |

Reading: Thai gas demand has been flat for a decade (2025 = 7% below the 2015 peak; 9M/2026 is higher but covers the hot season). Domestic production is 28% below its 2014 peak and Myanmar supply is down 54% from 2015; LNG filled the gap (0 → 27% of supply in 2025, 32% in 9M/2026). Source disagreement: NT (27 Aug 2026) says LNG meets "about 46%" of demand — different basis, not reconciled.

### Gulf of Thailand reserves and concession terms

| Item | Figure | Source + date |
|---|---|---|
| Thai proved (P1) gas reserves | 6,410 Bcf (2017) → 3,445 (2021) → 4,819 (2025) | DMF workbook, year-end 2025 (2010 / 2015 not found) |
| Reserve life | proved 4.5 years (4,819 ÷ 2,936 × 365, CALC); DMF via NT: 4.6 years proved, 8.6 years proved + probable | DMF · NT 27 Aug 2026 |
| P1 by block, end-2025 (Bcf) | Bongkot G2/61 1,581 · Erawan G1/61 984 · Contract 4 (B12/27) 779 · Arthit 684 · MTJDA B-17-01 406 · MTJDA A-18 129 · Sinphuhorm 107 · S1 23 | DMF |
| PTTEP's own reserves | proved 1,838 MMBOE, +12% YoY; reserve life 6.9 years (6.4 in 2024); 5-year reserve replacement 1.7× | MD25 · DK |
| G1/61 Erawan, G2/61 Bongkot | PSC day one 24 Apr 2022; commitments 800 / 700 MMSCFD; "10-year production period" (NT 2018 — may describe the volume commitment; full term **not confirmed**, PSC page 404). Erawan actual: 311 (2022) · 323 (2023) · 716 (2024; 800 reached 20 Mar 2024) · 816 (2025) · 822 (9M 2026) — about two years below commitment | PR 283 · NT 13 Dec 2018 · EP |
| Contract 4 (Pailin) | extended 10 years, 2028 → 2038 | PR 1147 |
| S1 (Sirikit) | expires 2031 | KI |
| Sinphuhorm | two blocks expire 2029 and 2031; PTTEP at 90% | KI · PR |
| MTJDA | A-18: new PSC and gas agreement effective 1 Jan 2026 (booked Q3/2026); old term to 2029 | MD26 · KI |
| Arthit, Yadana, Zawtika expiry | not found | — |
| Petroleum Act amendment | DMF preparing to replace "one 10-year extension" with block-by-block extensions; needs Cabinet + Council of State | KI |
| Thailand–Cambodia overlapping claims area | Thai Cabinet scrapped MOU 44 on 5 May 2026; UNCLOS conciliation started, first meeting ended 16 Sep 2026 — no joint development in sight | Jakarta Post 5 May 2026 · The Star 17 Sep 2026 |
| New acreage | 25th round (9 onshore blocks) winners expected end-2026; 26th round (Andaman A1/68) planned; Andaman potential "could reach 10 Tcf" = resource, not reserves | NT 27 Aug 2026 |

### Global demand outlook

| Source (date) | 2025 | 2035 | 2050 | Peak |
|---|---:|---:|---:|---|
| IEA WEO 2026, oil, Current Policies (mb/d) | 102 | 106 | 114 | none to 2050 |
| IEA WEO 2026, oil, Stated Policies | 102 | 102 | 96 | around 2030 |
| OPEC WOO 2026, oil (18 Jun 2026, `snippet`) | 105.1 | 121.7 (2040) | 124.1 | "no peak on the horizon" |
| IEA WEO 2026, gas, Current Policies (bcm) | 4,300 | ≈ +20% | ≈5,800 | none |
| IEA WEO 2026, gas, Stated Policies | 4,300 | ≈4,800 | ≈4,800 | plateau from mid-2030s |
| IEA WEO 2026, gas, Announced Pledges | 4,300 | — | 4,100 | early 2030s |
| IEA: Southeast Asia | net LNG importer by 2030; LNG imports 100 bcm by 2035 (35 bcm in 2024, WEO 2025) | | | |

The outlooks disagree by 28 mb/d on 2050 oil demand (OPEC 124 vs IEA Stated Policies 96). 2026 itself: IEA says world oil demand fell ≈2.7 mb/d, the first fall since 2020, because of the supply shock.

### What happened to the oil price in 2026 (context for "base year")

Brent monthly average (FR): Jan 66.6 · Feb 70.9 · Mar 103.1 · Apr 117.3 · May 107.1 · Jun 85.4 · Jul 83.8 · Aug 91.1 · Sep 114.2 · Oct 123.9 · Nov 95.7 · Dec to 8th 98.8. Cause per EIA STEO (8 Dec 2026) and IEA: a US/Israel–Iran war from about 1 March 2026 that closed or constrained the Strait of Hormuz; Middle East shut-ins peaked at 10.9 mb/d in May, 3.2 mb/d in November. Forecasts: EIA Brent 96 (2026) → 85 (2027), 77 in Q4/2027 · World Bank 91 → 79 (adverse case 105) · EIA's January 2026 pre-war forecast: 56 for 2026.

### D8a answer

- **Not "an industry that is shrinking in demand"**: Thai gas demand flat for ten years; world oil and gas demand flat-to-rising to 2035 in every IEA scenario except the pledge / net-zero ones; LNG trade growing ~4%/yr.
- **But a depleting, state-licensed resource**: Thai proved reserves 4.5 years, PTTEP 6.9 years; domestic output 28% under its peak; the company must replace about one-seventh of its reserves every year through capex (USD 33–34 bn over five years) or acquisitions (USD 1,166 M in 2025) to stand still. C6 "not in a declining industry" is therefore **not a clean pass and not a fail** — `person` judgement: mature and capital-hungry rather than declining, with a long-dated policy risk after 2035.

### D8b — what disrupts this business easily, and is it happening?

| Disruptor | Happening now? | Evidence |
|---|---|---|
| Oil-price collapse | recurring — 2009, 2014–16, 2020; 2026 is the opposite (spike) | section 2.2 |
| PSC expiry / state resets of terms | happened 2022 (Erawan/Bongkot re-bid at a lower price); next dates 2029–2038 | NT 2018 · PR 1147 · KI |
| Operational outage | happening: Malaysia Block K fields shut for FPSO restoration, restart expected Q1/2027, goodwill impairment USD 200 M | MD26 |
| LNG replacing Gulf gas | long-run trend (27–32% of supply); in 2026 spot LNG was 23.5–28 $/MMBtu vs PTTEP's realised ≈6 — domestic gas is the cheap source | EP · NT 22 Sep 2026 · MD26 |
| Renewables in power | draft PDP 2026: no new large gas plants 2026–2037, clean energy 50% within the first decade — **draft, not approved** (hearing 8 Sep 2026); gas share of generation 71.9% (2010) → 54.2% (2025) | NT 9 Sep / 4 Dec 2026 · EP |
| EVs (liquids = 28% of volume) | Thailand BEV 21.9% of new passenger registrations 2025, 35.2% in Aug 2026 (`snippet`, KR); world 25% of car sales 2025 (IEA GEVO 2026) | KR · IEA |
| Carbon cost | carbon tax 200 baht/tCO2e inside oil excise (Cabinet 21 Jan 2025); Climate Change Act expected in force 2027; Thailand net zero moved to 2050 (NDC 3.0, 4 Nov 2025); PTTEP net zero 2050 for Scope 1–2, Arthit CCS from 2028 | EY · NT · MD25 |
| Geopolitics of assets | Myanmar (≈8% of Thai gas Jan–Jul 2026), Mozambique LNG restart, Algeria, UAE | MD26 · OR25 |

---

## 4. Dividend vs cost — facts only (the 7–12% target is a direction; no verdict)

### 4.1 Earnings-based growth scenarios (ours, not Niwes; for Art to confirm → config)

Rule applied (deep-dive.md): forward growth = normal-EPS growth, payout held at the FY2025 level; dividend growth from payout widening does not count; abnormal base years excluded. For an oil producer "abnormal" includes the oil price, so windows are compared at a like-for-like Dubai price.

| Window | Base → end | CAGR | Base year normal? |
|---|---|---:|---|
| Normal EPS FY2018 → FY2025 (7 y) | 9.43 → 14.00 | **5.8%** | yes for comparison — Dubai 69.2 vs 69.4 |
| Normal EPS FY2019 → FY2025 (6 y) | 10.79 → 14.00 | **4.4%** | close — Dubai 63.2 vs 69.4 (slightly flatters) |
| Normal profit in USD FY2018 → FY2025 | 1,215 → 1,687 M | 4.8% | same |
| Sales volume FY2018 → FY2025 | 305,522 → 509,906 BOED | 7.6% | acquisitions + Erawan/Bongkot takeover; selling price 46.66 → 43.82 $/BOE (−6%), unit cost 31.69 → 31.42 |
| Normal EPS FY2014 → FY2025 (11 y) | ≈12.3 → 14.00 | 1.2% | base at Dubai 96.7 — peak base, understates |
| Reported EPS FY2012 → FY2025 (13 y) | 17.08 → 15.18 | −0.9% | base at Dubai 108.9 — peak base |
| Fact sheet A3 as printed: 5 y 21.6% · 10 y 12.1% · 15 y 1.5% | — | — | 5 y base FY2020 (Dubai 42) · 10 y base FY2015 = loss year with a wrong cache EPS · 15 y base FY2010 (Dubai 78) — **none usable as printed** |
| Company plan: sales volume 2025 → 2031 | 510 → 624 KBOED | 3.4% | plan of 30 Nov 2026 (KI); 2026 → 2031 from 550 = 2.6% |

Scenarios (per year, FY2025 base, 5–20 years):

| Case | Normal-EPS growth | Why this number | What has to be true |
|---|---:|---|---|
| Bad | **0%** | Volume growth is offset by lower realised prices / higher cost per barrel, or the oil price averages below 69; history at peak bases is −0.9% to +1.2% | Dubai averages ≈60–70 and reserves are only just replaced |
| Mid | **3%** | The company's own volume plan (+3.4%/yr to 2031, already trimmed once) at a flat real price; below the 4.4–5.8% like-for-like record because that record included the Erawan/Bongkot takeover and acquisitions, and capex is now at a record | Dubai ≈70, plan volumes delivered, Erawan/Bongkot terms unchanged |
| Good | **5%** | The 2018–2025 like-for-like record (4.4–5.8%) repeats | new projects (Mozambique LNG, Ghasha, SK405B, Bussabong) arrive on time and Dubai holds ≥70 |

All three sit under our 10% ceiling. The fact sheet's mechanical 1.5 / 5.8 / 10% (used in the candidates table CN) is replaced. None of these rates captures the cycle: the realistic path is the trend line ± 25–50% (section 4.4).

### 4.2 Lump at today's price (yield = DPS of that year ÷ cost; CALC)

| Case | g | Year 5 (FY2030) DPS | @141.00 | @112.80 (−20%) | @84.60 (−40%) | Year 10 DPS | @141.00 | Year 15 DPS | @141.00 | Year 20 DPS | @141.00 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad | 0% | 8.750 | 6.2% | 7.8% | 10.3% | 8.750 | 6.2% | 8.750 | 6.2% | 8.750 | 6.2% |
| Mid | 3% | 10.144 | 7.2% | 9.0% | 12.0% | 11.759 | 8.3% | 13.632 | 9.7% | 15.803 | 11.2% |
| Good | 5% | 11.167 | 7.9% | 9.9% | 13.2% | 14.253 | 10.1% | 18.191 | 12.9% | 23.216 | 16.5% |

### 4.3 Monthly DCA — 10 / 15 / 20-year yield on all money invested (Must-answer 4)

Same function as the fact sheet (`dca_yoc`, scripts/fact_sheet.py): equal money every month; yield = dividend received in year N ÷ all money put in by then. Two buying patterns: (A) the fact-sheet rule — buy for 10 years, then hold; (B) keep buying every month through year N (the owner's 10–20-year plan, F4). Each cell = **price grows with DPS / price flat**. The owner's real pattern (1–2 uneven buys a month) falls between; uneven amounts are not modelled.

| Case | g | Year 10 (A = B) | Year 15 (A: stop at 10) | Year 15 (B: buy 15 y) | Year 20 (A: stop at 10) | Year 20 (B: buy 20 y) |
|---|---:|---|---|---|---|---|
| Bad | 0% | 6.2% / 6.2% | 6.2% / 6.2% | 6.2% / 6.2% | 6.2% / 6.2% | 6.2% / 6.2% |
| Mid | 3% | 7.2% / 8.3% | 8.4% / 9.7% | 7.8% / 9.7% | 9.7% / 11.2% | 8.5% / 11.2% |
| Good | 5% | 8.0% / 10.1% | 10.2% / 12.9% | 9.2% / 12.9% | 13.1% / 16.5% | 10.5% / 16.5% |

Year 5 for reference: bad 6.2 / 6.2 · mid 6.7 / 7.2 · good 7.0 / 7.9.

**Side by side with the holdings — mid case of each (closes 2026-12-11; year-10 figures = CN section 2, reproduced exactly by CALC; years 15 / 20 computed here with the same function and each stock's config mid rate):**

| | Price | Base DPS FY2025 | Yield today | Mid growth (basis) | Year 10 | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---:|---:|---|---|---|---|---|---|
| **PTTEP** | 141.00 | 8.75 | 6.2% | 3% (this book) | 7.2% / 8.3% | 8.4% / 9.7% | 7.8% / 9.7% | 9.7% / 11.2% | 8.5% / 11.2% |
| PTTEP on the mechanical rule (CN) | 141.00 | 8.75 | 6.2% | 5.8% (fact sheet) | 8.3% / 10.9% | — | — | — | — |
| AMATA | 24.50 | 1.10 | 4.5% | 5% (deep dive) | 5.8% / 7.3% | 7.4% / 9.3% | 6.6% / 9.3% | 9.4% / 11.9% | 7.6% / 11.9% |
| BBL | 179.00 | 10.00 | 5.6% | 2.5% (deep dive) | 6.3% / 7.2% | 7.2% / 8.1% | 6.8% / 8.1% | 8.1% / 9.2% | 7.2% / 9.2% |
| TCAP | 76.75 | 3.50 | 4.6% | 4% (deep dive) | 5.6% / 6.8% | 6.8% / 8.2% | 6.2% / 8.2% | 8.3% / 10.0% | 6.9% / 10.0% |

Reading (facts): moving PTTEP from the mechanical 5.8% to the earnings-based 3% lowers its year-10 DCA figure from 8.3 / 10.9% to 7.2 / 8.3%; on the same earnings-based footing its figures are the highest of the four at year 10 and 15, mainly because the starting yield is the highest. The table assumes a smooth dividend; PTTEP's record is the least smooth of the four.

### 4.4 What the smooth line hides — the oil cycle (stress, not a scenario)

| If the year looks like… | DPS then | % of 141.00 | Basis |
|---|---:|---:|---|
| FY2020 (Dubai 42) | 4.25 | 3.0% | actual (volume then not looked up) |
| FY2015–16 (Dubai 41–51) | 3.00–3.25 | 2.1–2.3% | actual; FY2015 was a loss year; volume 299,206 BOED in 2017 (AR19) |
| `guess:` Dubai 55 on today's volume | 3.7–4.4 | 2.6–3.1% | normal profit moved ≈USD 56 M per $1 of Dubai between 2024 and 2025 (2,262 → 1,687 M for 79.6 → 69.4; two-point slope, includes cost and volume effects) → ≈USD 880 M ≈ 7.3 baht EPS at payout 50–60% |
| FY2022–24 (Dubai 80–97) | 9.25–9.625 | 6.6–6.8% | actual |
| FY2026 `guess:` | ≥9.0 | ≥6.4% | interim 4.50 already paid; 9M reported EPS 13.54; final decided Feb 2027 |

In 18 fiscal years (2008–2025) the DPS was below the previous year's 5 times and at least 25% below the prior peak in 6 years (2009, 2014, 2015, 2016, 2017, 2020).

### 4.5 Numbers still unknown that would move the answer
- FY2026 final dividend and FY2026 normal profit (results ~late Jan / Feb 2027) — whether the board passes the war-spike profit through or holds back for capex
- Full term and price formula of the G1/61–G2/61 PSCs (primary document not opened)
- Whether the draft PDP 2026 is approved with "no new large gas plants"
- 2027 oil price after the Hormuz disruption ends (EIA 85, World Bank 79, pre-war view 56)

---

## 5. What breaks it — ordered by likelihood × damage to the dividend (all odds = `guess:`; "temporary" = dividend back within ≤5 years as PTTEP has done; "permanent" = X1)

| # | Cause | 10-yr odds | Damage to DPS | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | Oil price falls back sharply after the 2026 spike (stock build 3.4 mb/d forecast for 1H27, EIA) | guess: high — some cut ≥25% within 10 years ≈80% (4 in the last 18 years) | −25% to −50% for 2–5 years | temporary each time so far | section 2.2 · EIA 8 Dec 2026 |
| 2 | Reserve replacement falls short: reserve life 6.9 years, Thai P1 4.5 years; plan volumes for 2027–28 already trimmed | guess: 35% | flat-to-falling volume → the bad case (0%) or worse | permanent if it persists | MD25 · DMF · KI |
| 3 | Capex squeeze: record 5-year spend USD 33–34 bn; FCF barely covered dividends at 92-dollar oil in 9M/2026; cash halved in 2025 | guess: 40% | payout held near the 30–50% end instead of 60% | temporary | section 2.4 |
| 4 | State terms: PSC re-bids / extensions at lower prices (2022 precedent), gas-pool restructuring, windfall measures in a high-price year; PTT 65% decides | guess: 30% | 5–15% of normal profit per event | permanent | NT 2018 · KI · IR |
| 5 | Large impairment or project failure (Mariana Oil Sands USD 558 M in 2017; Mozambique 2021–22; Block K USD 200 M in 2026) | guess: 60% (impairments or write-downs in 8 of the 13 years 2014–2026: 2014, 2015, 2016, 2017, 2020, 2021, 2022, 2026) | hits reported EPS; the board has paid through it (2015–17) | temporary | section 2.3 |
| 6 | Structural demand shift after 2035 (IEA Stated Policies: oil peak ~2030, gas plateau mid-2030s; Thai PDP draft) | guess: slow, 10–20 y | lower long-run price deck; stranded late-life fields | permanent, gradual | section 3A |
| 7 | Decommissioning cash-out (provisions 141,850 M) as Gulf fields age | guess: certain in amount, timing 10–20 y | competes with dividends for cash | permanent | section 2.5 |
| 8 | Country risk in Myanmar / Mozambique / Algeria / UAE | guess: 20% | 5–10% of volume | temporary | MD26 · OR25 |

Normal cycle vs wrong track: normal = DPS cut 25–50% in a year when Dubai fell ≥25%, normal profit still positive, volume steady, debt/equity < 0.5 → Niwes "temporary, do nothing" (H2) · wrong track = DPS down with oil flat or up, or down two years running while volume and reserve life fall, or free cash flow below dividends two years with net debt rising → X1.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "A 6.2% yield from a 560-billion state energy champion with 27 unbroken years of dividends is a safe income" | Four cuts of 25–51% in 18 years, each in an oil-down year; a loss year (FY2015, EPS −8.24, AR19); correlation of DPS change with Dubai change 0.71 (section 2.2, WB / IR, 2026-12-15) | FY DPS down 2 years running (**T1**, as 2014–15) · DPS falls in a year when Dubai did not fall ≥10% (**T3** — cause is not the oil price) |
| B2 | "FY2025 is a trough, and the 2026 profit (9M normal profit +63%) shows the earning power — the dividend will grow from here" | 2026 is a war spike: Dubai 92 in 9M vs 69 in 2025; EIA expects 85 in 2027 and 77 by Q4/2027, the pre-war forecast was 56 (EIA 8 Dec 2026); at the same oil price normal EPS grew only 4.4–5.8%/yr and needed volume +7.6%/yr (section 4.1); 2027–28 plan volumes were cut (KI 30 Nov 2026) | Normal EPS in the next year with Dubai 65–75 is below 14.00 (**T3**) · year-10 mid-case yield recomputed on that base falls under the system line (**T2 / C2**) |
| B3 | "Thailand will need Gulf gas for decades, so PTTEP's volumes are secured" | Thai proved reserves 4.5–4.6 years, proved + probable 8.3–8.6 (DMF / NT 27 Aug 2026); domestic production −28% from the 2014 peak while LNG went 0 → 27% (EP); Erawan ran ~2 years under its 800 MMSCFD commitment; draft PDP: no new large gas plants 2026–37 (NT 9 Sep 2026) | PTTEP reserve life < 5 years or 5-year reserve replacement < 1.0 (**T5**) · sales volume below the prior year two years running without a disposal (**T5**) · Thai gas consumption < 4,000 MMSCFD (**T5**) |
| B4 | "Low debt (0.25×) and strong cash flow mean the dividend is covered with room to spare" | OCF − capex was 0.8× dividends in 2025 and 1.04× in 9M/2026 at 92-dollar oil (Y); cash fell 133,850 → 73,075 M in 2025; decommissioning provisions 141,850 M sit outside the debt ratio; 5-year budget USD 34.1 bn (KI) | OCF − capex below dividends paid two full years running with net debt rising (**T4**) · interest-bearing debt / equity > 0.5 or rising 3 years (**T6**) |

"Niwes holds it / a guru holds it": not claimed by anyone in our sources — nothing to test.

---

## 6. "Wrong-track" flags T1–T6 for an oil & gas producer (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS down how many years | Full-year DPS vs prior year (never interim vs full) | IR dividend table after the final (~Feb) | FY2025 −9% (1 year); FY2026 interim 4.50 > 4.10 → ✅ (FS) | down 1 year > 25% | down 2 years running **and** Dubai not down ≥25% over the same period (2014–15 was oil-driven and recovered) | B1 |
| T2 yield on cost year 10 (mid case) | DPS FY2035 ÷ cost with the agreed mid growth | FS A4 after config entry | 11.759 ÷ 141.00 = 8.3% at 3% → ✅ (FS prints 10.9% at the mechanical 5.8%) | < 7% in the mid case (system line; target is a direction) | < 5% in the good case | B2 |
| C2 year-5 yield on today's price | DPS FY2030 ÷ 141.00, mid case | FS A4 | 7.2% → ✅ | < 5% in the mid case | < 5% in the good case | B2 |
| T3 why did the dividend fall | (a) normal profit (MD&A "profit from normal operations") vs Dubai average (b) payout on normal profit (c) non-operating items | MD&A each quarter | FY2025 normal EPS 14.00 (−31%) with Dubai −13% · payout 62.5% · 9M/2026 normal profit +63% with Dubai +29% | normal profit down > 30% in a year when Dubai fell < 10% | normal EPS below 14.00 at Dubai ≥ 65–75 two years · payout > 100% of normal profit to hold DPS | B1, B2 |
| T4 paid from real cash | dividends paid vs OCF − capex (full year) + net debt | Y annual / quarterly cash flow | 2024 2.5× ✅ · **2025 0.8×** · 9M/2026 1.04× → flag off (needs 2 years), watch | < 1× for a full year with net debt up | 2 years running | B4 |
| T5 industry / resource | PTTEP reserve life and 5-year replacement ratio · sales volume vs plan · Thai gas consumption and domestic production (EPPO) · PDP status | MD&A, One Report, EPPO table 3.1 | reserve life 6.9 y · RRR 1.7× · volume 510 → 549 KBOED (9M26) · Thai consumption 4,422 (2025) | reserve life < 6 y · volume guidance cut two years running (2027–28 cut once already) | reserve life < 5 y or RRR < 1.0 · Thai consumption < 4,000 MMSCFD · PSC renewal on worse terms | B3 |
| T6 debt vs peers | interest-bearing debt / equity (Y) vs PTT, TOP; total liabilities / equity (FS A6) | Y quarterly balance sheet | 0.25 vs PTT 0.57, TOP 0.46 · A6 0.80 flat → ✅ | > 0.5 or rising 3 years | > 0.8 together with T4 | B4 |

Combination rule (niwes-principles section 4): T1 or T2 triggered **and** T3 / T4 / T5 pointing to permanent → open an "adjust portfolio" review · triggered but T3–T5 say temporary (oil-price year) → hold ("do nothing" — H2) · no auto-sell · every belief has a flag and every flag a belief (B1 ← T1 T3 · B2 ← T2 C2 T3 · B3 ← T5 · B4 ← T4 T6).

Next dates: FY2026 results, final dividend and reserves (late Jan – Feb 2027) · EPPO full-year 2026 tables (Q1–Q2 2027) · PDP 2026 approval ("early 2027", NT) · 5-year plan update (Dec 2027).

---

## 7. Is today's price cheap or expensive (for the cash-for-bargains pocket — not a quality judgement)

History = actual year-end closes, not dividend-adjusted (FS A10, Y).

| Measure | Today 141.00 (close 2026-12-11) | Own history | Reading |
|---|---:|---|---|
| PE on FY2025 reported EPS 15.18 | 9.3 (FS prints 9.4 on cache EPS 14.97) | year-end PE 2016–25: 37.6 · 10.8 · 12.9 · 10.6 · 17.4 · 12.2 · 9.6 · 7.7 · 6.0 · 7.5 (FS; 2016–17 rows use cache EPS that differ from company EPS) | lower half |
| PE on normal EPS 14.00 | 10.1 | — | borderline for P3 "PE < 10" (weak evidence) |
| PE on trailing-12-month EPS 17.95 | 7.9 | — | earned at Dubai ≈90; not a normal year |
| PBV | 0.98 (BVPS 143.7 at Q3/2026, Y) · 1.13 on FY2025 BVPS (FS) | 0.91–1.42 excluding the two wrong cache rows 2023–24 (42.12, 31.15 — data error, section 10) | middle |
| Yield on FY2025 DPS | 6.2% | year-end 3.4–8.1% (2016–25) | 70th percentile → FS label "middle vs itself" (our rule) |
| 3-year average yield | 6.6% | — | above Niwes' 5% average (C6) |
| 52-week position | 107.00–167.00 → 57% | 2025 range 94.75–130; 2026 high 166.50 (Y) | mid-range after the spike |
| Peers (Y, 2026-12-14) | PE 7.8 · PBV 0.98 · yield 6.5% | PTT PE 7.4 · PBV 0.89 · yield 7.4% — TOP PE 2.4 · PBV 0.54 · yield 5.4% | in line with the parent |

A 20–30% fall = 98.7–112.8 baht: yield 7.8–8.9% on the FY2025 dividend, PBV ≈0.7–0.8; the share was in that zone for most of 2025 (year-end 113.00) with Dubai at 69. The fact-sheet rule gives no "cheap" trigger today.

---

## 8. Weight — what a position would carry (not held; no weight proposed)

Per 100,000 baht bought at 141.00 (709 shares): FY2025 dividend 6,204 baht/yr.

| If PTTEP … | Effect per 100,000 baht | Happened before? |
|---|---|---|
| DPS −29% (as 2020) | 6,204 → 4,400/yr | yes — 2020 |
| DPS −51% (as 2009) | 6,204 → 3,070/yr | yes — 2009 |
| DPS −50% over two years (as 2013 → 2015) | 6,204 → 3,100/yr, 5 years to recover | yes — 2014–15 |
| price −49% within a year (as 2015: 112.00 → 57.25 year-end) | 100,000 → 51,000 | yes — 2015; 2008 high-to-low 202.73 → 73.10 (yahoo-adjusted) |

Cut years of the four names side by side (≥10%): PTTEP 2009, 2014, 2015, 2020 · AMATA 2009, 2015, 2018, 2020 (AMATA book) · banks 2020 (Bank of Thailand order — BBL/TCAP books). A world shock (2009, 2020) or an EM / commodity slump (2015) cut PTTEP and AMATA together. Niwes F1 (≥5 stocks, 5 industries) is not applied by Art; reported for weighing only.

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | EPS FY2015 and FY2017 in `yearly_metrics` | SC vs AR19 | check `diluted_eps` sign against `net_income`; if net income < 0 and EPS > 0 → mark the row ⛔ and exclude it from CAGR and LOSS logic | FY2015 4.77 for a 31.6 bn loss year hid the LOSS flag and fed the 10-year CAGR 12.1% |
| 2 | BVPS FY2023 / FY2024 (3.549 / 3.82 — USD per share, not baht) | SC | unit check: BVPS × shares ≈ equity ±10% | produced PBV 42.12 / 31.15 in A10 and a wrong PBV range |
| 3 | Normal EPS for companies that publish "profit from normal operations" | MD&A | `normal_eps` entries below | for a commodity producer the bigger distortion is the commodity price, not one-offs |
| 4 | Commodity price next to DPS | WB / FRED | optional A1 column for commodity names: yearly average Dubai / Brent (FRED POILDUBUSDM, DCOILBRENTEU) | the World Bank annual file at the old URL stops at 2024 |
| 5 | A3 windows with commodity bases | — | print the base-year oil price beside each window for energy names | 5 y base 2020 and 10 y base 2015 are both troughs |
| 6 | Functional currency USD | Y `financialCurrency` | note on the sheet: baht figures move with FX; company payout % is USD-based and differs from baht EPS payout (98% vs 118% in 2016) | two "payout" figures for the same year |
| 7 | Provisions for decommissioning | Y balance sheet | print long-term provisions beside interest-bearing debt in A6 for resource names | D/E 0.25 looks cleaner than the liability side is |
| 8 | DCA horizon | fact_sheet `dca_yoc` | add year 20 and a "keep buying" variant (owner plan is 10–20 years) | A4 DCA stops buying at year 10 |

---

## 10. Where the fact sheet / cache was wrong or has been replaced (no earlier PTTEP book exists)

| # | Fact sheet / cache of 2026-12-14 | This book | Type |
|---|---|---|---|
| 1 | A5: FY2015 EPS 4.77, "loss years in 10 years: none", LOSS flag ✅ | FY2015 EPS **−8.24** (AR19 5-year table; net loss USD 854 M, PR 663); 3.00 was paid in a loss year | data error |
| 2 | A5: FY2017 EPS 9.27 | **4.54** (AR19) — payout 94%, not 46% | data error |
| 3 | A5 / A12: FY2016 EPS 2.56 → payout 127% | 2.76 (AR19) → 118%; company's USD-basis payout 98% | data gap |
| 4 | A5: EPS 2022–2025 = 18.41 / 19.49 / 19.78 / 14.97 | company: 17.94 / 18.89 / 19.86 / 15.18 (OR22, PR 28, MD25) — differences 0.4–3%, cause not established | data gap |
| 5 | A10: PBV 42.12 (2023) and 31.15 (2024); "PBV range 0.91–42.12" | BVPS in the cache for those two years is in USD (3.549 / 3.82); real PBV ≈1.19 / 0.88 (price ÷ equity per share from Y: 125.8 / 134.9) | unit error |
| 6 | A3: EPS growth 5 y 21.6% · 10 y 12.1% · 15 y 1.5% → scenarios 1.5 / 5.8 / 10% | bases are oil troughs / a loss year with a wrong EPS; like-for-like normal-EPS growth 4.4–5.8% (2018/19 → 2025); scenarios **0 / 3 / 5%** | method |
| 7 | A1: FY2008–2012 DPS 5.2826 … 5.7290 (yahoo-scaled) | company-declared 5.42 / 2.68 / 5.03 / 5.40 / 5.80 (IR); percentage changes unaffected | scaling |
| 8 | A7: FY2025 OCF 146,940 → OCF − capex 25,960 | yahoo 150,401 → 29,421; both below dividends 36,622 | minor |
| 9 | "Worst EPS year 2014 (−63.1%)" | worst = FY2015 (loss) | follows from #1 |
| 10 | Candidates table CN: PTTEP DCA year-10 mid 8.3 / 10.9% (mechanical 5.8%) | 7.2 / 8.3% at the earnings-based 3% | method |

---

## ค่าที่ต้องจดลง config

Head writes these into config.json (`normal_eps` and `holdings.growth_scenarios`); this job did not edit config.json. After entry run `fact_sheet.py PTTEP --refresh` so A3 / A4 / A12 pick them up. Years 2014–2016, 2020 and 2023 are left out of the block because their normal profit is derived or snippet-level (section 2.3); note that the cache EPS for FY2015 (4.77) and FY2017 (9.27) is wrong — a `normal_eps` entry for 2017 corrects that year, FY2015 (reported −8.24) needs a cache fix, not a normal-EPS entry.

```json
{
  "normal_eps": {
    "PTTEP": {
      "2025": 14.0,
      "2024": 20.17,
      "2022": 23.76,
      "2021": 11.85,
      "2019": 10.79,
      "2018": 9.43,
      "2017": 6.39,
      "_source": "research/pttep-deep-dive-2026-12-14.md section 2.3 — reported baht EPS x (profit from normal operations / net profit, both USD million): FY2025 15.18 x 1,687/1,830 = 14.00 (MD&A FY2025 filed 2026-02-09: removed +143 non-operating = Algeria Touat bargain-purchase gain +96, oil-price hedging gain +57, FX tax effect +18, FX/others +11, exploration write-off -39) · FY2024 19.86 x 2,262/2,227 (MD&A FY2025) · FY2022 17.94 x 2,647/1,999 and FY2021 9.70 x 1,479/1,211 (One Report 2022) · FY2019 11.72 x 1,445/1,569, FY2018 8.69 x 1,215/1,120, FY2017 4.54 x 836/594 (Annual Report 2019 + press release 496). Oil-price level is NOT normalised: Dubai averaged 69.4 (2025), 79.7 (2024), 97.1 (2022), 68.8 (2021), 63.2 (2019), 69.2 (2018), 53.1 (2017)",
      "_as_of": "2026-12-14"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "PTTEP": {
        "bad": 0.0,
        "mid": 0.03,
        "good": 0.05,
        "source": "research/pttep-deep-dive-2026-12-14.md section 4.1 — earnings-based from the FY2025 base (Dubai 69.4, mid-cycle): like-for-like normal-EPS CAGR FY2018-25 5.8% (same Dubai price) and FY2019-25 4.4%, achieved with sales volume +7.6%/yr; company plan volume +3.4%/yr 2025-2031 (plan of 2026-11-30, trimmed for 2027-28); peak-base windows -0.9% to +1.2%. bad = volume growth offset by price/cost; mid = plan volume at flat price; good = 2018-25 record repeats. Smooth rates - the oil cycle moves DPS -25% to -51% in down years (section 4.4)",
        "as_of": "2026-12-14"
      }
    }
  }
}
```

`special_dividends`: none — the IR table labels no payment as special. PTTEP is not held: `holdings.costs` has no entry and none is proposed.

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows (D3 and D18 answered as "not applicable to PTTEP" with the equivalent check done), D8 expanded in section 3A
- D1 normal EPS of FY2025 with what was removed and why: 14.00 vs reported 15.18 — USD +143 M non-operating items listed one by one (section 2.3, D1)
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: 8.75 / 10.14 / 11.17 (FY2030) at 0 / 3 / 5%; five obstacles listed
- D15 ≥2 beliefs with sourced counter-evidence and a falsifier tied to a T flag: 4 beliefs in 5A
- Must-answer 1 (D8, industry decline): section 3A — Thai gas table, reserves / concession table, global outlook table, each with source + date; "not found" written for Arthit / Yadana / Zawtika expiry, 2010 / 2015 reserves, PDP 2037 gas share
- Must-answer 2 (dividend vs oil price): section 2.2 — DPS vs Dubai / Brent 2008–2025 and the four cuts table
- Must-answer 3 (normal EPS): section 2.3
- Must-answer 4 (DCA 10 / 15 / 20 years, bad / mid / good, price grows / price flat, side by side with AMATA / BBL / TCAP mid): section 4.3
- Config JSON block: above, parses as JSON (checked with `json.loads` after writing)
- Owner's 7–12% target: numbers reported only; no sentence concludes whether it is reached
- Files written: research/pttep-deep-dive-2026-12-14.md (this file) · data/manual_facts/PTTEP.json · closing-price date used: 2026-12-11 (141.00)
