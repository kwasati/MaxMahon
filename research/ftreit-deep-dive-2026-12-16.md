# FTREIT deep dive 2026-12-16 — "buy this every month for 10–20 years as the 4th dividend stock: is it on the right track?"

- Created 2026-12-16 · job job-04-dd-ftreit (desk 5s3t) · candidate for the 4th stock, **not held** (no cost basis; every "cost" below = today's price)
- Reference price **12.90 baht = close of 2026-12-15** (fact sheet FS; yahoo closes 9 / 11 / 14 / 15 Dec 2026 all 12.90)
- **Fiscal year ends 30 September.** FY2026 = Oct 2025 – Sep 2026, audited (KPMG, signed 24 Nov 2026) and fully declared (last payment XD 9 Dec 2026). So the latest complete fiscal year is **FY2026**, not FY2025. The fact sheet labels years by calendar operating period (section 10 #1). FY2025 normal EPS is still given (D1). Latest quarter in the job brief ("Q3/2026") = the quarter to 30 Sep 2026, which is FY2026 Q4 and is inside the FY2026 audited statements
- Written under docs/deep-dive.md: growth rates are earnings-based (net investment income per unit = the REIT's normal profit) with the base year stated; D15 belief table with falsifiers. The owner's 7–12% target is a direction, not a cut-off: A4 / DCA numbers are reported as facts, no conclusion on whether the target is reached. No buy / sell order (R6)
- Format = layout of research/pttep-deep-dive-2026-12-14.md (layout only; no number carried over)
- Niwes references = docs/niwes-principles.md (C/Q/P/H/X codes · T1–T6 · D1–D18). Niwes is not on record about FTREIT or industrial REITs in that file; every judgement here is ours
- Labels: `number` = answered from figures · `person` = our judgement · `guess:` = not proven · `snippet` = search-result text, page not opened

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | Fact sheet `_desk/maxmahon/5s3t/files/facts/FTREIT_2026-12-16.md` (price 12.90 close 2026-12-15) — A1–A12, flags | calendar-labelled | 2026-12-16 |
| Y | yahoo via yfinance (`_desk/maxmahon/5s3t/files/ftreit/probe.py` → `probe_out.txt`) — annual FY2022–FY2025, quarterly to 30 Jun 2026, payments, closes | 30 Jun 2026 | 2026-12-16 |
| DP | FTREIT IR distribution table https://www.ftreit.co.th/en/investor-relations/distribution-payment (page undated) | XD 9 Dec 2026 | 2026-12-16 |
| CM | FTREIT IR capital movement https://www.ftreit.co.th/en/investor-relations/financial-information/capital-movement | Sep 2026 | 2026-12-16 |
| FS26 | FY2026 audited statements https://ftreit.listedcompany.com/misc/fs/20261125-ftreit-fs-fy2026-en.pdf (signed 24 Nov 2026) + SET filing zip 1232FIN241120261921030144E | 30 Sep 2026 | 2026-12-16 |
| FSxx | Older audited statements ftreit.listedcompany.com/misc/fs/: FS19 (14 Nov 2019), FS21 (8 Nov 2021), FS23 (6 Nov 2023), FS24 (28 Nov 2024) | as dated | 2026-12-16 |
| AM26 | FY2026 analyst-meeting slides https://ftreit.listedcompany.com/misc/presentation/20261127-ftreit-am-fy2026.pdf (27 Nov 2026); also 3Q26 (11 Aug 2026), 2Q26 (22 May 2026), 1Q26 (20 Feb 2026) decks | 30 Sep 2026 | 2026-12-16 |
| MDA26 · BOD26 · NAV26 | SET filings 24 Nov 2026: results clarification FIRM 021/2026, board resolutions 020/2026 (unitholder meeting 1/2027), NAV report 30 Sep 2026 (ftreit.listedcompany.com/newsroom/1232NWS2411202619…) | 30 Sep 2026 | 2026-12-16 |
| ACQ | Asset acquisition reports 16 Sep 2026 and 20 Nov 2026 (newsroom 1232NWS160920261710411430E, 1232NWS201120261852124130E) | as dated | 2026-12-16 |
| ARxx | Annual reports ftreit.listedcompany.com/misc/ar/: AR15 (11 Apr 2016), AR17 (29 Mar 2018), AR18, AR19 (2 Jan 2020), AR20 (29 Dec 2020), AR21–AR24, **AR25** (24 Dec 2025, data to 30 Sep 2025) | as dated | 2026-12-16 |
| BRK | Broker notes on ftreit.listedcompany.com/misc/analyst-research/: DBS (2019–2025), InnovestX (4 Dec 2024, 20 Jul 2026), Krungthai XSpring KS (19 Aug 2026) | as dated | 2026-12-16 |
| TRIS | TRIS Rating rationales via ryt9 mirrors (2018, 2019, 2021–2023); 2024–2026 dates only (AR24, AR25, BOD26) | as dated | 2026-12-16 |
| CW · KF | Cushman & Wakefield MarketBeat Thailand industrial Q4 2024 – Q3 2026 (Q3 2026 published 1 Dec 2026) · Knight Frank industrial H1 2026 (PDF stamped Jul 2026) | as dated | 2026-12-16 |
| BOI | BOI investment-promotion applications: 2025 full year (AR25, Nation Thailand); 9M 2026 (The Star 27 Oct 2026 citing BOI 26 Oct 2026) | as dated | 2026-12-16 |
| FPT | Frasers Property Thailand factsheet 1Q2026 fpt.listedcompany.com/misc/factsheet/20260227-fpt-factsheet-1q2026-en.pdf · Frasers Property Ltd AR2025 (SGX, 23 Dec 2025) · FPT release on unit sale 25 Feb 2020 (ryt9.com/en/prg/237850) | as dated | 2026-12-16 |
| SA | stockanalysis.com WHART market-cap page (`snippet`, 13 May 2026) | May 2026 | 2026-12-16 |
| CN | research/niwes-candidates-2026-12-14.md section 4 + research/pttep-deep-dive-2026-12-14.md section 4.3 + research/ktc-deep-dive-2026-12-14.md (same-function DCA numbers of AMATA / BBL / TCAP / PTTEP / KTC) | closes 2026-12-11 | 2026-12-16 |
| CALC | Our arithmetic: `_desk/maxmahon/5s3t/files/ftreit/calc.py` (imports `dca_yoc` from scripts/fact_sheet.py) | — | 2026-12-16 |

Raw downloads: `_desk/maxmahon/5s3t/files/ftreit/dl/`, `dl2/`, `dl3/` (PDF + .txt extract each).

Unreachable / not found this round: number of tenants · any statement on renewing the land leases · TRIS rationale texts 2024–2026 (site JS-rendered) · FY2026 average cost of debt and remaining tenor (FY2026 annual report due ~late Dec 2026) · per-deal appraisal comparisons for sponsor deals FY2023–FY2026 · unitholder list after 30 Sep 2025 · same-store rent growth · named competitor warehouse pipelines in sqm · history of the predecessor property funds (TFUND / TLOGIS / TGROWTH) before 2014, so 2008 / 2011 crisis behaviour is not covered · SEC Thailand sanction database (JS-rendered; search-level only) · Thai tax treatment of REIT distributions for individuals (not looked at).

---

## 1. One-page answer

**What the data says (no buy / sell order — R6; the 7–12% target is not judged):**

1. **Yield today clears the 5% rule on normal profit.** FY2026 DPU 0.7815 ÷ 12.90 = **6.06%** · 3-fiscal-year average (0.748 / 0.762 / 0.7815) 5.9% · net investment income (NII) per unit FY2026 **0.9031** → payout 86.5% of NII; FY2025 NII per unit **0.8497** (payout 89.7%). NII = net profit minus fair-value changes of the properties, which is also what the distribution policy pays from (≥90% of profit after removing unrealised revaluation gains — DP).
2. **DPU growth came from rent, not from dilution — but slowly, and units did grow.** FY2019 → FY2026: DPU +2.3%/yr, NII per unit +4.4%/yr, units +3.4%/yr (2,602 → 3,283 million), total NII +7.9%/yr. Per-unit income grew faster than units, so the raises were accretive on income. Payout fell from 100% (FY2019) to 86.5% (FY2026), so DPU grew *slower* than NII per unit (section 3A-1). One raise was below NAV: Dec 2023 at 9.50 vs NAV 11.02 (−14%).
3. **The quarterly distribution has not fallen since the 2017 fund conversion** — 0.160 (2017–18) → 0.167 (FY2019) → 0.1965 (Jul–Sep 2026), including through COVID 2020 (DP). The one ≥10% fall is the 2016 run-rate (0.180 → 0.160 per quarter, pre-conversion TREIT). The fact sheet's "2017 −17%" is a labelling artefact (section 10).
4. **Occupancy recovered 83% → 92%; that tailwind is mostly used up.** FY2019 average 83% → FY2026 92.1% (factory 97.1%, warehouse 88.5%); warehouses slipped from 91.3% (Q1) to 86.0% (Q4 FY2026). WALE 1.9 years; leases ≤3 years; renewal rate 81% (FY2026). Top-10 tenants 20.0% of rent; largest 5.65% (Sep 2025) (AM26, AR25).
5. **About a fifth of the portfolio is leasehold and runs out.** Leasehold = 26.5% of area, 19.4% of value (10,434.5 of 53,764 million); weighted remaining life 18.0 years; expiries 2039 (Bangplee 2), 2043–2048 (most), 2053 (TIP 9); buildings must be demolished at expiry except TIP 9 (AR25, FS26). The fair-value loss on leaseholds (−530 million in FY2026, ≈0.16 per unit) is not in NII.
6. **Debt is moderate and mostly fixed.** Borrowings 15,680 million = 28.8% of assets (cap 35%, or 60% with investment grade; TRIS A stable since 2018) · ≈94% fixed · interest 486.7 million (FY2026) · +1% on all debt = 157 million = 5.3% of FY2026 NII (CALC), reached over ~6 years as 2.1–3.5 billion a year matures.
7. **The sponsor feeds the growth and takes fees.** Frasers Property Thailand group holds 28.31% (Sep 2025) and sells it most new assets (1.3–1.7 billion a year since FY2022), manages the properties and the REIT (fees to the group 534.9 million in FY2026 = 18% of NII). FY2021–22 sponsor deals were priced 5.7–10% above the higher independent appraisal (AR21, AR22). Unitholders meet in Jan 2027 on raising the debenture cap 17 → 22 billion and a general mandate for up to **985 million new units** (30% of units) (BOD26).
8. **Earnings-based scenarios: −1 / 2 / 3%** (section 4.1), against the fact sheet's mechanical 10 / 10 / 10%. Year-5 DPU (FY2031): **0.743 / 0.863 / 0.906** = 5.8% / 6.7% / 7.0% of today's price. DCA year 10 mid: **6.7% / 7.4%** (price grows / flat).

**Decisions left to Art + head:** (a) accept −1 / 2 / 3% or set others; (b) base year — FY2026 fiscal (0.7815) as used here, or keep the system's calendar grouping (section 10 #1); (c) whether a lease-expiry runoff 13–27 years out matters for a 10–20 year plan; (d) FTREIT and AMATA both live on factory demand in the Eastern Seaboard (57% of FTREIT area is EEC/East) — a shared driver, though FTREIT did not cut in 2020 when AMATA and the banks did.

---

## 2. Fact sheet

### 2.1 Distribution per unit by fiscal year (Oct–Sep, by operating period) — company vs second source vs fact sheet

| FY | DPU company (DP) | 2nd source | Of which capital return | FS A1 (calendar label) | Note |
|---|---:|---|---:|---:|---|
| FY2015 (12 Dec 14 – Sep 15) | 0.6222 | FS19 per-unit table | 0.3677 | 0.3710 (2015) | 59% of FY2015 was return of capital |
| FY2016 | 0.6679 | AR17 | — | 0.6437 (2016) | quarterly 0.180 → 0.170 → 0.160 |
| FY2017 (13 months incl. Jul–Oct 2017) | 0.6828 | AR17 | — | 0.5345 (2017) | conversion of TFUND/TLOGIS/TGROWTH Dec 2017 |
| FY2018 (Nov 2017 – Sep 2018, 11 months) | 0.5900 | FS19 (0.3340 + 0.0960 CR for 9M) | 0.0960 | 0.6443 (2018) | fiscal year changed to Oct–Sep (AGM 5 Apr 2018) |
| FY2019 | 0.6680 | AR20 0.6680 · FS19 0.6610 by XD date | — | 0.6632 | 0.167 × 4 |
| FY2020 | 0.6690 | AR20 0.6690 | — | 0.6682 | COVID year — held |
| FY2021 | 0.6740 | DP | — | 0.6760 | |
| FY2022 | 0.7070 | DP | — | 0.7240 | |
| FY2023 | 0.7480 | AR25 | — | 0.7480 | |
| FY2024 | 0.7480 | AR25 + press release 28 Nov 2024 | — | 0.7490 | flat |
| FY2025 | 0.7620 | AR25 · AM26 | — | 0.7685 | |
| FY2026 | **0.7815** | AM26 · FS26 (approvals 2,554.5 M) | — | "0.587 incomplete" | 0.1945 + 0.195 + 0.1955 + 0.1965 |

Every quarterly amount on yahoo FY2024–FY2026 matches DP; two XD dates differ (DP shows "11 Nov 24", a typo — press release says 11 Dec 2024; May 2024 22 vs 23).

### 2.2 Normal profit = net investment income (NII), THB million

| FY | Net profit (Y / FS) | Net gain (loss) on investments (fair value + sale) | **NII** | Year-end units (M) | Weighted units (M, CALC) | **NII per unit** | DPU ÷ NII per unit |
|---|---:|---:|---:|---:|---:|---:|---:|
| FY2019 | 1,847.4 | +108.20 | 1,739.21 (AR20: 1,749.4) | 2,602.39 | 2,602.4 | 0.6683 (FS19) | 100% |
| FY2020 | 1,194.3 | (904.71) | 2,098.99 | 2,822.39 | 2,752.7 | 0.7625 | 88% |
| FY2021 | 2,152.3 | (218.70) | 2,370.98 | 3,063.39 | 2,986.1 | 0.7940 | 85% |
| FY2022 | 2,407.2 | (111.67) | 2,518.90 | 3,063.39 | 3,063.4 | 0.8223 | 86% |
| FY2023 | 2,852.0 | +358.51 | 2,493.52 | 3,063.39 | 3,063.4 | 0.8140 | 92% |
| FY2024 | 2,402.0 | (156.07) | 2,558.07 | 3,283.39 | 3,231.7 | 0.7916 | 94% |
| FY2025 | 3,464.3 | +674.43 | **2,789.92** | 3,283.39 | 3,283.4 | **0.8497** | 90% |
| FY2026 | 2,692.5 | (272.81) | **2,965.34** | 3,283.39 | 3,283.4 | **0.9031** | 86.5% |

Two sources each: FY2022–FY2025 net profit and the gain line = Y (`Net Income`, `Gain On Sale Of Security`) and FS23 / FS24 / FS26 / AR25; NII FY2025 3,464.35 − 674.43 = 2,789.92 both ways; FY2026 = FS26 and AM26 ("net profit on investment 2,965, +6.3%"). FY2020 / FY2021 net profit derived as NII + gain line (FS21). Yahoo's own "Normalized Income" (2,924.8 for FY2025) applies a 20% tax effect a REIT does not pay — not used.

### 2.3 Revenue, profit, cash (THB million)

| FY | Total income | NII | Distributions declared (DPU × units) | Distributions paid (cash flow, Y) | Cash at year-end | Interest expense |
|---|---:|---:|---:|---:|---:|---:|
| FY2022 | 3,623 | 2,519 | 2,166 | 2,111 | 331 | 361.1 |
| FY2023 | 3,779 | 2,494 | 2,291 | 2,291 | 280 | 400.0 |
| FY2024 | 3,955 | 2,558 | 2,456 | 2,415 | 351 | 439.6 |
| FY2025 | 4,218 (Y) / 4,243 incl. other | 2,790 | 2,502 | 2,482 | 562 | 454.3 |
| FY2026 | 4,463 (AM26, +5.2%) | 2,965 | 2,566 | 9M: 1,913 | 245 (30 Jun) | 486.7 |

Operating cash flow of a Thai REIT includes purchases of investment property (FY2023 OCF −169 in a 3.2-billion acquisition year), so "OCF − capex vs distributions" (FS A7) does not measure coverage here; NII vs distributions does (distributions 0.85–1.00× of NII, section 6 T4).

### 2.4 Debt (company figures; Y cross-check)

| FY | Borrowings | Debt / total assets | Fixed share | Avg cost | Avg tenor | Y total debt |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 9,740 | 25.3% | 86.6% | 3.2% | 3.8 y | — |
| 2020 | 11,494 | 26.8% | 100% | 3.25% | 3.3 y | — |
| 2021 | 11,582.7 | 25.1% | ≥78% | 3.2% | 4.0 y | — |
| 2022 | 12,092.0 | 25.8% | 85.5% | 3.02% | 3.4 y | 12,264 |
| 2023 | 14,889.7 | 29.5% | 100% | 3.23% | 2.5 y | 15,058 |
| 2024 | 13,568.0 | 26.5% | 97.4% | 3.31% | ~2.5 y | 13,658 |
| 2025 | 14,980.0 | 27.95% | 98.9% | 3.22% | 3.1 y | 14,905 |
| 2026 | **15,680** (debentures 14,780 + 900 short-term on THOR) | **28.8%** (AM26: 28.9%) | 94.3% | 3.18% (AM26) | not published | 14,721 (30 Jun) |

Sources: AR19–AR25, FS26, NAV26, AM26; Y includes lease liabilities (167 M) and is net of issuance costs. Unused credit lines 3,100 M (FS26).

---

## 3. D1–D18 one by one

| # | Answer | Figures, evidence, source + date | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? paid from normal profit? | **Yes: 6.06%** (FY2026 DPU 0.7815 ÷ 12.90) · fiscal FY2025 0.762 ÷ 12.90 = 5.9% · 3-year average 5.9% (FS A10 prints 5.9% on calendar labels) · **Normal EPS FY2025 = 0.8497** (NII 2,789.92 M ÷ 3,283.39 M units) vs reported 1.055: removed the net gain on investments +674.43 M (unrealised fair-value gain on the properties + 0.8 M gain on sale) because a revaluation is not rent, is not cash, and the trust deed excludes it from distributable profit · **FY2026 = 0.9031** (removed a fair-value loss of 272.81 M, so normal > reported 0.820) · DPU = 89.7% (FY2025) / 86.5% (FY2026) of NII → paid from normal profit · LOSS: no loss year (FS; FS19–FS26) | section 2.2 · FS26 (24 Nov 2026) · AR25 (24 Dec 2025) · Y · DP | number | high |
| D2 year-5 dividend ≥5% of today's price? | **Yes in mid and good; borderline above in bad.** Base FY2026 DPU 0.7815, payout held, NII-per-unit growth −1 / 2 / 3% (section 4.1) → FY2031 DPU **0.743 / 0.863 / 0.906** = 5.8% / **6.7%** / 7.0% of 12.90 (CALC) · DPU could fall 17.5% (to 0.645) and still be 5% · Confidence rests on: factory occupancy 97%, Thai RBF vacancy down to 9.95% (CW Q3 2026), BOI applications record 1.876 tn (2025) and +28% in 9M 2026, sponsor pipeline 3.85 M sqm under management (FPT), TRIS A, fixed-rate debt · **Obstacles:** (1) warehouse oversupply — warehouse occupancy 91.3% → 86.0% within FY2026, market vacancy 13.6% (CW); (2) leases ≤3 years, WALE 1.9 — 37.5% of rent was up for renewal in FY2026 (AR25); (3) leasehold runoff — 19.4% of value goes to zero 2039–2053; (4) growth needs new units/debt from the sponsor pipeline (general mandate 985 M units, Jan 2027); (5) rate refinancing 2.1–3.5 bn a year; (6) payout already 86.5% — little room to lift DPU faster than NII | CALC · AM26 · AR25 · CW · BOI · BOD26 | number+person | medium |
| D3 (only if yield 2–3%) | Not applicable — yield 6.06% enters through C1. Record: DPU did not fall in any fiscal year FY2019–FY2026 (flat FY2024); payout moved 100% → 86.5%, i.e. DPU growth was *not* from payout widening (A12 trap does not apply; the opposite) | section 2.2 | number | high |
| D4 if business dips, can the dividend hold? | **Some room.** NII per unit can fall 13.5% before a 0.7815 DPU equals 100% of NII (FY2026) · biggest NII-per-unit falls: FY2023 −1.0%, FY2024 −2.7% (the Dec 2023 raise at 9.50 diluted before the assets earned) · occupancy floor of the record: 79% (FY2018), 83% (FY2019); FY2020 COVID: DPU held, one quarter paid from retained earnings (DP) · cash is thin (245 M at 30 Jun 2026 ≈ 1 month of distributions) — a REIT keeps no cash pile; buffer = unused credit lines 3,100 M and the 10–14% of NII not paid out · Niwes C4 ("dividend level kept even if business falls somewhat"): record since 2019 = kept | section 2.2 · DP · FS26 · BRK | number+person | medium |
| D5 revenue / profit / dividend streaks, breaks, why | Total income up every fiscal year FY2019–FY2026 (+5.2% FY2026, AM26) · NII per unit up 5 of 7 years, breaks FY2023 (−1.0%, higher rates: cost of debt 3.02 → 3.23%) and FY2024 (−2.7%, Dec 2023 unit raise) — both temporary, recovered FY2025 · DPU: rose FY2019–23, flat FY2024, rose FY2025–26 · growth driver was occupancy 83 → 92% plus acquisitions; rent per sqm flat (blended 167–171 THB/sqm/month FY2020–FY2026, BRK KS 19 Aug 2026) | section 2.2 · AM26 · BRK · AR25 | number+person | high |
| D6 how old, how big | Trust registered **12 Dec 2014**; first trade on SET **9 Jan 2015** (FS26 note 1; AR25 p.16) → 12 years · renamed TREIT → FTREIT 28 Jan 2019 · distributions paid every quarter since the first period (DP) = 12 fiscal years without a gap · market cap 42.36 bn baht at 12.90 (Y) · assets 54.5 bn (FS26), 757 buildings, 2.41 M sqm (AM26) · written to manual_facts | FS26 · AR25 · DP · Y · AM26 | number | high |
| D7 does management look after unitholders? | Policy (DP, verbatim in manual_facts): ≥2 payments a year; "not less than 90% of the net profit after deducting unrealised gain on revaluation…" · paid: 85–100% of NII every year FY2019–FY2026, quarterly · **for:** sponsor group raised its stake 21.5% (FY2020) → 28.31% (Sep 2025), i.e. it subscribes to raises; ROFR to FTREIT on sponsor assets (AR25); TRIS A since 2018 · **against:** FY2021–22 sponsor deals priced 7–10% above the higher appraisal (FY2021: 360.0 vs 336.0, 440.0 vs 404.0; FY2022: 1,715.1 vs 1,622.5 / 1,559.2 — AR21, AR22); no per-deal appraisal comparison published FY2023–FY2026; Dec 2023 raise at 9.50 = 14% below NAV 11.02 (CM, CALC); fees to the FPT group 534.9 M (FY2026) = 18% of NII (FS26); FPT sold 61.2 M units at ≈15.41 in Feb 2020 (FPT release 25 Feb 2020) shortly after the Jan 2020 raise at 14.30 · SEC Thailand actions on the manager / FPT: none found (search level; database JS-rendered) | DP · AR21 · AR22 · AR25 · FS26 · CM · FPT | person | medium |
| D8 industry declining? what disrupts it? | Section 3A-5. **Factories: not declining** — RBF vacancy 16.5% (Q4 2024) → 9.95% (Q3 2026), almost no new supply, asking rent 192 → 196 (CW); BOI applications 0.85 tn (2023) → 1.14 → 1.876 tn (2025) → 1.71 tn 9M 2026 (BOI) — but ~two-thirds of 2026 application value is data centres (guess: overstates factory demand). **Warehouses: oversupplied** — stock 3.9 M sqm (2018) → 7.6 M (2025F) (AR25 citing Krungsri/JLL), vacancy 13.6% (CW Q3 2026). **Disruptors:** warehouse oversupply (happening) · US tariffs (Thailand 19% Aug 2025; short extensions given to tenants, AR25) · Chinese makers building their own plants (not measured) · short leases let tenants leave fast (structural) | CW · KF · BOI · AR25 | person | medium |
| D9 market leader? | **One of the two largest industrial REITs, not dominant.** FTREIT market cap ≈38.7 bn vs WHART ≈37.1 bn (13 May 2026, SA `snippet`); WHART total assets ≈54.5 bn (`snippet`, year unclear) vs FTREIT 54.5 bn (FS26) · in its market FTREIT is a landlord of small/standard units (757 buildings, avg 3,200 sqm) to many tenants — advantage = sponsor pipeline and 57% EEC location, not pricing power (rent per sqm flat 6 years, BRK) | SA · FS26 · AM26 · BRK | person | low |
| D10 cash ample? | **Not in the corporate sense — a REIT pays out.** Cash 245 M (30 Jun 2026, Y) vs ~640 M a quarter in distributions; liquidity = unused lines 3,100 M (FS26) and debenture market access (26 issues outstanding, FS26) · NII covers distributions 1.16× (FY2026), 1.11× (FY2025) · FS A5 "cash covers 0.2 years" is correct but not the right test for a REIT | Y · FS26 | number | high |
| D11 low debt vs industry? | **Moderate:** debt / assets 28.8% vs SEC cap 35% (60% with investment grade) and the REIT's own targets 30% (TRIS 2019) / 33% (DBS 31 Oct 2025) · debt / (NII + interest) = 15,680 / 3,452 = 4.5× vs TRIS downgrade trigger 5.5× (TRIS 2022) (CALC) · total liabilities / equity 0.46, T6 not flagged (FS A6) · peer comparison not done (WHART not opened) | section 2.4 · TRIS · FS A6 | number | medium |
| D12 crises: paid? cut? recovered? | 2008 / 2011: the REIT did not exist (predecessor funds not looked up) · **2020: paid, DPU +0.1%**, NII per unit +14% (acquisitions), occupancy 83–84%, one quarter paid from retained earnings (DP, AR20) · 2016 (TREIT pre-conversion): quarterly run-rate −11% (0.180 → 0.160), flat until 2018, above 0.160 from FY2019 | DP · AR20 | number | medium |
| D13 hidden assets? | **None found.** Properties are carried at appraised fair value (53,764 M, AM26); price 12.90 = 1.15× NAV 11.2546 (NAV26) — the market pays a premium, not a discount · freehold EEC land may appreciate (FY2025 +674 M revaluation) but leasehold value runs off (−530 M in FY2026) | NAV26 · FS26 | number+person | medium |
| D14 is today's price reasonable? | PBV 1.15 (NAV 11.2546) · yield 6.06% on FY2026 DPU · NII yield 7.0% (PE on NII 14.3) · FS label "middle vs itself" (yield 50th percentile of 10 year-ends, our rule) · 52-week range 10.40–13.60 → 78% of range (Y) · P3 "PE < 10" (weak evidence) is not a REIT measure; on NII it is 14.3 · P6 (niwes-principles D14 row): Niwes said property stocks pay 6–8% — 6.06% is at the low end · a 20–30% fall = 9.03–10.32 baht → yield 7.6–8.7%, PBV 0.80–0.92; year-end prices 2022–2024 were 10.26–10.70 (FS A10) | NAV26 · Y · FS A10 · CALC | number+person | high |
| D15 what do we want to believe? | Table in section 5A (4 beliefs, each with counter-evidence + falsifier tied to a T flag) | — | person | — |
| D16 "wrong-track" flags | Section 6: T1–T6 defined for a REIT; today: T1 ✅ · T2 7.4% mid ✅ · C2 6.7% ✅ · T3 watch (warehouse occupancy falling) · T4 ✅ (NII 1.16× distributions) · T5 watch (leasehold 18.0 y; warehouse market) · T6 ✅ (28.8%) | FS · CALC · AM26 | number+person | — |
| D17 good enough to add? what concentration grows? | Facts, no recommendation: a new asset class next to AMATA (industrial estates) and two banks (BBL, TCAP) · **did not cut in 2020**, the year AMATA, PTTEP and the banks cut (CN) · but its tenants are AMATA's kind of customer: 57% of area in EEC/East, tenants electronics 24% + automotive 19% + logistics 30% (AM26) — a downturn in Eastern-Seaboard manufacturing hits both · lowest growth of the candidates (mid 2% vs PTTEP 3%, KTC 4%) with a starting yield between PTTEP's and KTC's · Bangkok Bank is trustee (BBL AM) and a 3.76% unitholder — not a risk, a link · Art does not use the 5-stock / 5-industry rule (2026-10-19) | CN · AM26 · AR25 | person | — |
| D18 (AMATA-specific) lumpy revenue / suspicious cache EPS | REIT analogue run: reported EPS in the cache swings with revaluations (FY2018 1.33 includes +1,803.6 M fair-value gain at the conversion; FY2020 0.44 includes −904.7 M) — the fact sheet's EPS CAGR 18.7% / 10.9% measures revaluations, not rent (section 10) · rental revenue itself is not lumpy (quarterly 1,067–1,121 M over 5 quarters, Y) | FS A5 · FS19 · FS21 · Y | number | high |

---

## 3A. Must-answer items

### 3A-1. Does DPU grow from rent or from capital raises that dilute? (Must-answer 1)

**Units outstanding (CM, AR15, AR17, AR20, FS21, AR25; offer vs NAV = CALC on FS A6 equity):**

| Date | Event | New units (M) | Price | Raised (M) | NAV/unit before | Offer vs NAV | Assets bought / seller | Units after (M) |
|---|---|---:|---:|---:|---:|---:|---|---:|
| 12 Dec 2014 | IPO | 342.5 | 10.00 | 3,425 | — | — | 45 units from the TICON group | 342.5 |
| Dec 2015 | 1st raise | 224.3 | 10.00 | 2,243 | not computed | — | 53 units from the TICON group | 566.8 |
| 26 Dec 2017 | Conversion of TFUND / TLOGIS / TGROWTH (unit swap + cash) | 2,035.6 | swap | 19,881 booked | — | — | 392 buildings | 2,602.4 |
| 24 Jan 2020 | 2nd raise | 220.0 | 14.30 | 3,146 | 10.56 (FY2019) | **+35%** | Sahathai warehouses 2,050 (third party) + FPT group / third party package | 2,822.4 |
| 25 Jan 2021 | 3rd raise | 241.0 | 11.70 | 2,820 | 10.62 (FY2020) | +10% | rest of the 2020 package, incl. sponsor assets 343 / 381 / 360 / 440 | 3,063.4 |
| 25 Dec 2023 | 4th raise | 220.0 | 9.50 | 2,090 | 11.02 (FY2023) | **−14%** | repay loans used for FPT-group assets 1,549.9 (Sep 2023) | 3,283.4 |
| FY2024–FY2026 | none | 0 | — | — | — | — | acquisitions 874 / 1,467 / 1,327 M funded by debt | 3,283.4 |
| Jan 2027 (proposed) | general mandate | up to 985.0 | — | — | 11.25 (FY2026) | — | + up to 182 M units approved Aug 2026 for a 2,784 M package (11 units transferred Sep 2026, 10 due by 31 Jan 2027) | — |

**DPU vs units and per-unit income (section 2.2, CALC):**

| Window | DPU / yr | NII per unit / yr | Total NII / yr | Units / yr |
|---|---:|---:|---:|---:|
| FY2019 → FY2026 (7 y) | **2.3%** | **4.4%** | 7.9% | 3.4% |
| FY2021 → FY2026 (5 y) | 3.0% | 2.6% | 4.6% | 1.4% |
| FY2022 → FY2026 (4 y) | 2.5% | 2.4% | 4.2% | 1.7% |
| FY2023 → FY2026 (3 y) | 1.5% | 3.5% | 5.9% | 2.3% |

**Answer:** per-unit income grew faster than the unit count, so the raises were accretive on income overall; the Dec 2023 raise below NAV diluted NAV and dropped NII per unit 2.7% in FY2024 before recovering. Of FY2019–26 per-unit growth, a large part was occupancy (83% → 92%) on a flat rent per sqm (167–171) — guess: roughly 2 of the 4.4 points/yr; occupancy cannot repeat that rise from 92%. DPU grew slower than NII per unit because payout fell 100% → 86.5%. Since 2014 units are up 9.6× — the REIT grows by buying assets with new units and debt; without new acquisitions the record suggests rent growth alone ≈ 0–1.5%/yr (rent per sqm flat, reversions +0.5–1.6%, BRK).

### 3A-2. Occupancy, tenants, lease expiries, leasehold vs freehold (Must-answer 2)

**Occupancy (average; AM26, AR25, BRK, TRIS):**

| FY | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| Total | 79% | 83% | 83–84% | 85.4% | 86.4% | 86.2% | 85.8% | 90.6% | **92.1%** |
| Factory | — | — | 84.2% | 83.9% | 85.3% | 86.1% | 88.2% | 94.8% | 97.1% |
| Warehouse | — | — | 80.6% | 88.2% | 86.6% | 86.2% | 84.2% | 87.6% | 88.5% (Q1 91.3 → Q4 86.0) |

**Tenants and leases (30 Sep 2026 unless stated):**

| Item | Value | Source |
|---|---|---|
| Buildings / area | 757 (395 factories, 362 warehouses) / 2,411,658 sqm (factory 41%, warehouse 59%) | AM26 |
| Number of tenants | not found (AR25, decks, FS26, TRIS, broker notes) | — |
| Top-10 tenants | 20.0% of rent (27% in 2022, 55% before the 2017 conversion) | AM26 · TRIS |
| Largest tenant | 5.65% (German logistics company, 30 Sep 2025); 8 of top 10 are logistics | AR25 |
| Industry mix (% rent) | logistics 30 · electronics 24 · automotive 19 · e-commerce 3 · other 24 | AM26 |
| Nationality | Japan 34 · EU 17 · other Asia 15 · Thai 14 · China 14 · USA 6 | AM26 |
| WALE | 1.9 years (factory 1.8, warehouse 2.1) | AM26 |
| Lease expiry (as of Sep 2025) | FY2026 37.5% · FY2027 21.9% · later 40.6% (read from a chart) | AR25 |
| Lease length / renewal | ≤3 years fixed rent; renewal rate 81% (FY2026), 85.8% (FY2025), 59% (FY2020) | AR25 · AM26 · TRIS |

**Leasehold vs freehold — does the asset run out?** Yes for about a fifth of it.

| | Value |
|---|---|
| Leasehold share | 26.5% of area (639,815 sqm) · 19.4% of value (10,434.5 of 53,764 M) (FS26, AM26) |
| Weighted remaining life | 25 y (Nov 2019) → 21.2 (Nov 2022) → 19 (Sep 2025) → **18.0** (Sep 2026) (DBS, AR25, AM26) |
| Expiries | Bangplee 2 (124,634 sqm, 30 Nov 2039; value −16.4% in FY2026) · Bangplee 1 2043 · Amata/Hi-Tech/Pinthong factories 2043–2045 · Rojana/Navanakorn 2043 · Bangna 2043–2045 · Bangplee 3 2045 / 2048 · TIP 9 2053 (AR25, FS26) |
| At expiry | buildings demolished (except TIP 9); value "becomes zero when a lease ends" (AR25) · renewal statement: not found |
| Value runoff | −530.7 M in FY2026 (−4.8%) ≈ 0.16 per unit = 18% of NII per unit — booked as fair-value loss, outside NII (FS26, CALC) |

Reading: the NII that funds the DPU includes rent from assets that will be worth zero in 13–27 years; the REIT pays that rent out rather than reserving for it. In the owner's 20-year horizon (to FY2046) Bangplee 2 and most of the 2043–2045 leases expire.

### 3A-3. Debt / LTV and interest-rate sensitivity (Must-answer 3)

Table section 2.4. Maturities after 30 Sep 2026 (FS26 debenture table): FY2027 2,550 + 900 short-term · FY2028 2,610 · FY2029 2,700 · FY2030 2,100 · FY2031 2,050 · FY2032 1,370 · FY2033 900 · FY2036 500. Coupons 1.99–4.19%; rating TRIS A stable (latest 13 Jul 2026, BOD26).

| Sensitivity (CALC, FY2026 base) | THB M | % of NII | per unit |
|---|---:|---:|---:|
| +1% on all 15,680 M (fully repriced, ~6 years) | 156.8 | 5.3% | 0.048 |
| +1% on FY2027 maturities only (3,450 M) | 34.5 | 1.2% | 0.011 |
| Company statement | "mainly fixed… sensitivity impact… immaterial" (FS25, FS26 notes) | — | — |

Room: debt could rise from 28.8% to the 35% cap ≈ +3.4 bn at today's assets (guess: arithmetic on 54.5 bn); the Jan 2027 meeting asks to lift the debenture limit 17 → 22 bn (BOD26).

### 3A-4. Sponsor and related-party injections (Must-answer 4)

| Item | Fact | Source |
|---|---|---|
| Sponsor holding | Frasers Property Thailand + FPT (International) Pte: 21.5% (FY2020) → 26.62% (2021–23) → 26.83% (2024) → **28.31%** = 929.65 M units (30 Sep 2025) | AR20–AR25 |
| Other top holders (Sep 2025) | Social Security Office 11.27 · Bangkok Life 5.27 · Muang Thai Life 4.12 · Bangkok Bank 3.76 · foreign 24.49% | AR25 p.10 |
| Who owns the sponsor | FPT: Frasers Property Ltd (SGX) effective 59.6%; FPL 86.89% owned by TCC Assets (Sirivadhanabhakdi family) | FPT factsheet 1Q2026 · FPL AR2025 |
| REIT manager | Frasers Property Industrial REIT Management (Thailand) (FIRM), FPT-owned (AR25 says "approximately 70%" and "around 100%" in two places); SEC licence to 5 Aug 2029 | AR25 |
| Fees | base 0.25% of assets · property management 3% of net rent · incentive 5% of NOI · leasing up to 3 months' rent · buy/sell up to 3% of value → to the FPT group 534.9 M (FY2026), 507.4 M (FY2025) | FS26 |
| ROFR | sponsor must offer properties to FTREIT first; price >5% above the lowest appraisal must be explained | AR25 |
| Injections from sponsor | FY2021 1,524 of 3,586 M · FY2022 1,715 M (all) · FY2023 1,550 of 3,191 M · FY2024 874 · FY2025 1,467 · FY2026 1,327 · Sep–Nov 2026 873 + 218 (of a 2,784 M package approved 26 Aug 2026) | AR21–AR25 · FS26 · ACQ |
| Price vs appraisal | FY2021: 343.1 vs 315.4/369.2 · 380.9 vs 346.7/392.5 · 360.0 vs 325.6/336.0 (+7%) · 440.0 vs 397.9/404.0 (+9%) · FY2022: total +5.7% / +10.0% over the two appraisals · FY2023–26: not published per deal | AR21 · AR22 |
| Sponsor pipeline | industrial AUM 3.85 M sqm, ≈125k sqm pre-committed build-to-suit (31 Dec 2025) | FPT |
| Unit sale by sponsor | 61.2 M units for 943 M (≈15.41) on 25 Feb 2020 | FPT release |
| Merger plans | none found (FPL also holds 25.8% of GVREIT, a different manager) | search |

Reading: the sponsor is the growth engine and is aligned by a rising 28% stake, but it sells assets to the REIT, sets their price within a +5% band, and earns ≈18% of NII in fees. A related-party injection priced above appraisal lifts total NII but can lower NII per unit.

### 3A-5. D8 — industry numbers (CW, KF, BOI, AR25)

| Metric | Figures |
|---|---|
| RBF (factory) vacancy | 16.47% Q4 2024 → 13.66% Q2 2025 → 9.53% Q4 2025 → 10.57% Q1 2026 → 9.95% Q3 2026 (CW); Knight Frank occupancy 98.2% H1 2026 |
| RBF rent THB/sqm/month | 192 (2024–25) → 196 (Q3 2026); Eastern Seaboard 219 (CW); KF 203.4 (+1.5%) |
| RBF stock | 3.42 M sqm, no new supply 9M 2026 (CW) |
| RBW (warehouse) stock | 5.97 M sqm Q4 2024 → 6.05 M Q3 2026; 459–461k sqm pipeline 2025–28 (CW) · 3.9 M (2018) → 7.6 M (2025F) on Krungsri/JLL definition (AR25) |
| RBW vacancy | 21.5% → 15.23% (Q4 2025) → 13.55% (Q3 2026) (CW); JLL 11.8% 2025 |
| RBW rent | 155 → 160 (CW) |
| BOI applications | 0.85 tn (2023) · 1.14 tn (2024) · 1.876 tn (2025, record) · 1.71 tn 9M 2026 (+28%), of which digital/data centres 1.17 tn, electronics 189 bn (BOI via The Star 27 Oct 2026) |
| Approved FDI (KF) | Q1 2026 157.9 bn / 435 projects vs 162.5 bn / 511 in Q1 2025 |

Answer D8a: factory space is tightening (not declining); warehouse space is oversupplied but vacancy has been falling for two years. D8b: listed in D8 row.

---

## 4. Dividend vs cost — facts only (the 7–12% target is a direction; no verdict)

### 4.1 Earnings-based growth scenarios (ours, not Niwes; for Art to confirm → config)

Rule (deep-dive.md): forward growth = normal-EPS growth (NII per unit), payout held at the FY2026 level (86.5%); abnormal base years excluded (FY2018 conversion year; pre-2019 trust had 342–567 M units).

| Window | Base → end | CAGR | Base year normal? |
|---|---|---:|---|
| NII/unit FY2019 → FY2026 | 0.6683 → 0.9031 | 4.4% | yes, but includes occupancy 83 → 92% |
| NII/unit FY2021 → FY2026 | 0.7940 → 0.9031 | 2.6% | yes; occupancy 85 → 92% |
| NII/unit FY2022 → FY2026 | 0.8223 → 0.9031 | 2.4% | yes |
| DPU FY2019 → FY2026 | 0.668 → 0.7815 | 2.3% | payout fell 100 → 86.5% |
| Rent per sqm FY2020 → FY2026 | 167 → 169–171 | ≈0.3% | flat (BRK DBS/KS) |
| FS A3 as printed: EPS 5 y 18.7% · 10 y 10.9% | — | — | reported EPS includes revaluations — **not usable** |

| Case | NII/unit growth | Why | What has to be true |
|---|---:|---|---|
| Bad | **−1%** | occupancy slips back toward the 86% of FY2022–24 (warehouses already 86%), rent flat, refinancing at higher rates, and from FY2039 the leasehold assets start expiring without replacement — 19.4% of value gone by ~FY2048 ≈ −1%/yr spread over 20 years | sponsor pipeline only replaces, does not add |
| Mid | **2%** | rent reversion +0.5–1.6% + accretive sponsor acquisitions, minus leasehold runoff; below the 2.4–2.6% of FY2021/22–26 because occupancy (92%) has little room left | occupancy ~90–92%, raises at or above NAV, cost of debt ~3.2–3.5% |
| Good | **3%** | the FY2021–26 record (2.6% NII/unit, 3.0% DPU) repeats with factory rents +1.5–3% (InnovestX 20 Jul 2026) | factory demand from BOI pipeline turns into leases; leaseholds renewed or replaced |

All under our 10% ceiling. The fact sheet's mechanical 10 / 10 / 10% is replaced.

### 4.2 Lump at today's price (yield = DPU of that year ÷ cost; base FY2026 0.7815; year N = FY2026 + N; CALC)

| Case | g | Y5 DPU | @12.90 | @10.32 (−20%) | @7.74 (−40%) | Y10 DPU | @12.90 | Y15 DPU | @12.90 | Y20 DPU | @12.90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bad | −1% | 0.743 | 5.8% | 7.2% | 9.6% | 0.707 | 5.5% | 0.672 | 5.2% | 0.639 | 5.0% |
| Mid | 2% | 0.863 | 6.7% | 8.4% | 11.1% | 0.953 | 7.4% | 1.052 | 8.2% | 1.161 | 9.0% |
| Good | 3% | 0.906 | 7.0% | 8.8% | 11.7% | 1.050 | 8.1% | 1.218 | 9.4% | 1.412 | 10.9% |

### 4.3 Monthly DCA — 10 / 15 / 20-year yield on all money invested

Same function as the fact sheet (`dca_yoc`, scripts/fact_sheet.py). (A) buy 10 years, then hold · (B) keep buying every month through year N. Each cell = **price grows with DPU / price flat**. Uneven 1–2 buys a month are not modelled.

| Case | g | Year 5 | Year 10 (A = B) | Year 15 (A) | Year 15 (B) | Year 20 (A) | Year 20 (B) |
|---|---:|---|---|---|---|---|---|
| Bad | −1% | 5.9 / 5.8% | 5.8 / 5.5% | 5.5 / 5.2% | 5.6 / 5.2% | 5.2 / 5.0% | 5.5 / 5.0% |
| Mid | 2% | 6.4 / 6.7% | 6.7 / 7.4% | 7.4 / 8.2% | 7.1 / 8.2% | 8.2 / 9.0% | 7.4 / 9.0% |
| Good | 3% | 6.5 / 7.0% | 7.1 / 8.1% | 8.2 / 9.4% | 7.6 / 9.4% | 9.5 / 10.9% | 8.3 / 10.9% |

Base sensitivity: on the fiscal FY2025 DPU 0.762 the mid year-10 cell is 6.5 / 7.2%; on the fact sheet's 0.7685 it is 6.6 / 7.3% (CALC).

**Side by side — mid case of each (year 10 and 20 from CN section 4; year 15 = PTTEP book section 4.3 / KTC book, same function; columns A pattern):**

| | Close | Base DPS | Yield today | Mid growth (basis) | Year 10 | Year 15 | Year 20 |
|---|---:|---:|---:|---|---|---|---|
| **FTREIT** | 12.90 (15 Dec) | 0.7815 (FY2026) | 6.06% | 2% (this book) | **6.7 / 7.4%** | **7.4 / 8.2%** | **8.2 / 9.0%** |
| FTREIT bad / good | 12.90 | 0.7815 | 6.06% | −1% / 3% | 5.8 / 5.5% · 7.1 / 8.1% | 5.5 / 5.2% · 8.2 / 9.4% | 5.2 / 5.0% · 9.5 / 10.9% |
| PTTEP | 141.00 (11 Dec) | 8.75 | 6.2% | 3% | 7.2 / 8.3% | 8.4 / 9.7% | 9.7 / 11.2% |
| KTC | 35.20 | 1.77 | 5.03% | 4% | 6.2 / 7.4% | 7.5 / 9.1% | 9.1 / 11.0% |
| AMATA | 24.50 | 1.10 | 4.5% | 5% | 5.8 / 7.3% | 7.4 / 9.3% | 9.4 / 11.9% |
| BBL | 179.00 | 10.00 | 5.6% | 2.5% | 6.3 / 7.2% | 7.2 / 8.1% | 8.1 / 9.2% |
| TCAP | 76.75 | 3.50 | 4.6% | 4% | 5.6 / 6.8% | 6.8 / 8.2% | 8.3 / 10.0% |

Reading (facts): FTREIT starts high (6.06%) and grows slowest; at year 10 its mid figure sits above KTC / AMATA / TCAP / BBL on "price grows" and below PTTEP; by year 20 it is second-lowest on "price grows" (8.2% vs BBL 8.1%) and lowest on "price flat" (9.0%). Its bad case is the only one with a falling line. Its record is the smoothest of the six (no fiscal-year DPU fall since 2018).

### 4.4 What the smooth line hides — leasehold runoff and occupancy (stress, not a scenario)

| If… | DPU effect | % of 12.90 | Basis |
|---|---:|---:|---|
| occupancy falls back to FY2024's 85.8% (from 92.1%), rent flat | `guess:` −7% → ≈0.73 | 5.6% | proportional to occupied area |
| leasehold rent lost at expiry, not replaced (FY2039–2048) | `guess:` −19% to −26% → 0.58–0.63 on today's DPU | 4.5–4.9% | 19.4% of value / 26.5% of area |
| all debt reprices +1% | −5.3% → ≈0.74 | 5.7% | CALC |
| unit raise of 985 M at NAV 11.25 buying assets at a 6.5% NOI yield, funded half by debt | guess: roughly neutral | — | not modelled — depends on price vs NAV and cap rate |

### 4.5 Numbers still unknown that would move the answer
- FY2026 annual report (late Dec 2026): cost of debt, tenor, tenant count, lease expiry chart for FY2027
- What the Jan 2027 unitholder meeting approves (985 M unit mandate; debenture cap 22 bn) and at what price units are issued
- Whether the 2039–2045 land leases can be renewed (no statement found)
- Warehouse occupancy after the Q4 FY2026 3PL move-outs

---

## 5. What breaks it — ordered by likelihood × damage to the distribution (all odds = `guess:`; "temporary" = DPU back within ≤5 years; "permanent" = X1)

| # | Cause | 10-yr odds | Damage to DPU | Temp / perm | Evidence today |
|---|---|---|---|---|---|
| 1 | Warehouse oversupply and 3PL churn — short leases let tenants leave in a year | guess: 50% | −3% to −8% | temporary | warehouse occ. 91.3 → 86.0% in FY2026 (AM26); market vacancy 13.6% (CW) |
| 2 | Dilutive raises / sponsor deals priced above value — per-unit income lags total income | guess: 40% | −2% to −5% per event | permanent per event | Dec 2023 raise −14% vs NAV; FY2021–22 deals +5.7–10% over appraisal; 985 M unit mandate (BOD26) |
| 3 | Leasehold expiries FY2039–2053 without renewal | guess: certain in timing beyond year 13; replacement unknown | −19% to −26% cumulative | permanent | AR25, FS26 |
| 4 | Higher interest rates on refinancing 2.1–3.5 bn a year | guess: 30% | −1% to −5% | slow | section 3A-3 |
| 5 | Manufacturing shock in the Eastern Seaboard (tariffs, China relocation reverses, auto EV transition) | guess: 25% | −5% to −15% | temporary unless structural | automotive 19% + electronics 24% of rent; Thailand US tariff 19% (AR25) |
| 6 | Regulatory change to REIT rules / tax | guess: 10% | unknown | permanent | not looked at |
| 7 | Sponsor conflict: sponsor builds competing space or stops feeding the REIT | guess: 15% | growth → bad case | permanent | FPT AUM 3.85 M sqm vs REIT 2.41 M |

Normal cycle vs wrong track: normal = occupancy dips ≤5 points for a year, NII per unit −≤5%, DPU flat → H2 "temporary, do nothing" · wrong track = NII per unit down 2 fiscal years without a raise to explain it, or DPU paid above NII two years, or LTV > 35%, or leasehold expiries without replacement visible in NII → X1.

### 5A. D15 — what we want to believe, the strongest counter-evidence, and what would prove it wrong

| # | Belief (1 sentence) | Strongest counter-evidence + source + date | Falsifier (number / event → flag in section 6) |
|---|---|---|---|
| B1 | "A REIT that has not lowered its quarterly payout since 2018, even in 2020, is a steady 6% income." | WALE only 1.9 years, leases ≤3 years, warehouse occupancy fell 5 points in one year (AM26, 27 Nov 2026); 2016 run-rate was cut 11% (DP); payout already 86.5% of NII leaves little cushion beyond 13.5% | fiscal DPU down 2 years running (**T1**) · NII per unit below DPU (payout >100%) for a full year (**T3**) |
| B2 | "DPU grows from rent, so it will keep growing ~2–3% a year." | Rent per sqm flat 167–171 since FY2020 (BRK KS 19 Aug 2026); per-unit growth came from occupancy 83 → 92% and acquisitions; units up 9.6× since 2014; 985 M new units requested (BOD26, 24 Nov 2026) | NII per unit below FY2026's 0.9031 in FY2028 with no rate shock (**T3**) · year-10 mid yield recomputed under 7% (**T2**) · new units issued below NAV (**T4**-REIT) |
| B3 | "The properties are permanent, like land." | 19.4% of value is leasehold with 18.0 years weighted life; buildings demolished at expiry; Bangplee 2 value −16.4% in one year (AR25 24 Dec 2025; FS26 24 Nov 2026) | leasehold share of value not falling via replacement and life < 15 years (**T5**) · fair-value loss on leaseholds > 5% of NII per year without matching new freehold (**T5**) |
| B4 | "A strong sponsor (Frasers / TCC) protects minority unitholders." | Sponsor deals priced up to 10% above the higher appraisal (AR21, AR22); 18% of NII paid as fees to the group (FS26); sponsor sold units at ≈15.41 a month after a 14.30 raise (FPT 25 Feb 2020) | a sponsor deal priced >5% over the lowest appraisal without disclosed reason, or sponsor stake < 20% (**T4**-REIT / person check) · LTV > 35% to fund sponsor assets (**T6**) |

"Niwes holds it / a guru holds it": not claimed by any source used — nothing to test.

---

## 6. "Wrong-track" flags T1–T6 for a REIT (each flag → the D15 belief it watches)

| Flag | Measure | Where to read it | Value today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPU down how many years | fiscal-year DPU (Oct–Sep by operating period), never calendar grouping | DP / AM after Q4 (late Nov) | FY2026 0.7815 > 0.762 → ✅ | down 1 fiscal year > 5% | down 2 years with NII per unit down too | B1 |
| T2 yield on cost year 10 (mid) | DPU FY2036 ÷ cost at agreed mid | FS A4 after config entry | 0.953 ÷ 12.90 = 7.4% at 2% → ✅ | < 7% mid (system line) | < 5% good case | B2 |
| C2 year-5 yield on today's price | DPU FY2031 ÷ 12.90, mid | FS A4 | 6.7% → ✅ | < 5% mid | < 5% good | B2 |
| T3 why did the DPU fall | (a) NII per unit (b) payout on NII (c) occupancy factory / warehouse | quarterly decks + FS | NII/unit +6.3% · payout 86.5% · occupancy 92.1% (warehouse 86.0% in Q4) → watch | NII per unit −5% in a year · warehouse occ. < 82% | NII per unit down 2 years without a raise · payout > 100% | B1 B2 |
| T4 (REIT) paid from real income, growth not bought with dilution | distributions ÷ NII; new-unit price vs NAV; sponsor-deal price vs appraisal | FS, CM, circulars | 0.87× NII ✅ · last raise −14% vs NAV · FY2023–26 appraisal gaps not published → watch | distributions > NII for a year · any issue below NAV | 2 years > NII · repeated issues below NAV | B2 B4 |
| T5 industry / asset life | leasehold weighted life and share of value · RBF/RBW vacancy (CW) · renewal rate | AM, FS, CW | 18.0 y · 19.4% · RBF 9.95% · RBW 13.55% · renewal 81% | renewal < 70% · RBW vacancy > 18% · leasehold share not falling | leasehold life < 15 y without replacement · renewal < 60% two years | B1 B3 |
| T6 debt | debt / assets; debt / (NII + interest); TRIS rating | AM, FS, TRIS | 28.8% · 4.5× · A stable → ✅ | > 33% or rising 3 years · debt/EBITDA > 5.5× | > 35% or rating cut below A− | B4 |

Combination rule (niwes-principles section 4): T1 or T2 **and** T3 / T4 / T5 pointing to permanent → open an "adjust portfolio" review · triggered but temporary (one-year occupancy dip) → hold ("do nothing" — H2) · no auto-sell · every belief has a flag and every flag a belief (B1 ← T1 T3 T5 · B2 ← T2 C2 T3 T4 · B3 ← T5 · B4 ← T4 T6).

Next dates: FY2026 annual report (late Dec 2026) · unitholder meeting 1/2027 (Jan 2027: 985 M unit mandate, debenture cap) · remaining 10 sponsor units transfer by 31 Jan 2027 · Q1 FY2027 results (~Feb 2027).

---

## 7. Is today's price cheap or expensive (for the cash-for-bargains pocket — not a quality judgement)

| Measure | Today 12.90 (close 2026-12-15) | Own history | Reading |
|---|---:|---|---|
| Yield on FY2026 DPU | 6.06% | year-end 4.2–7.3% (2016–25, FS A10, calendar DPS) | middle (FS label "middle vs itself", our rule) |
| PBV on NAV 11.2546 | 1.15 | 0.88–1.48 (FS A10) | upper-middle (above 70% of past year-ends) |
| PE on NII 0.9031 | 14.3 | — | "PE < 10" (P3, weak) not met; not a REIT measure |
| NII yield | 7.0% | — | — |
| 52-week position | 10.40–13.60 → 78% | year-ends 2022–24 10.26–10.70 | upper part |
| Raise prices | 14.30 (2020), 11.70 (2021), 9.50 (2023) | — | — |

A 20–30% fall = 9.03–10.32 baht: yield 7.6–8.7%, PBV 0.80–0.92 — the zone of 2022–2024 year-ends. No "cheap" trigger today on the fact-sheet rule.

---

## 8. Weight — what a position would carry (not held; no weight proposed)

Per 100,000 baht at 12.90 (7,752 units): FY2026 distributions 6,058 baht/yr (CALC).

| If FTREIT … | Effect per 100,000 baht | Happened before? |
|---|---|---|
| quarterly run-rate −11% (as 2016) | 6,058 → 5,390/yr | yes — 2016 (pre-conversion) |
| occupancy back to 86% `guess:` −7% | → ≈5,630/yr | occupancy was 86% FY2022–24; DPU was not cut then |
| leasehold expiries unreplaced `guess:` −19 to −26% | → 4,480–4,900/yr from ~FY2045 | not yet |
| price −34% (15.64 year-end 2019 → 10.26 year-end 2022) | 100,000 → 66,000 | yes — 2019–2022 (FS A10) |

Cut years side by side (≥10%): FTREIT none since the 2017 conversion (2016 run-rate) · PTTEP 2009 2014 2015 2020 · AMATA 2009 2015 2018 2020 · banks 2020 (CN, PTTEP book section 8).

---

## 9. What the system should prepare next time (found by hand this round)

| # | Item | Found in | What the script should do | Trap |
|---|---|---|---|---|
| 1 | Fiscal year ≠ calendar year (FTREIT Oct–Sep) | FS26, DP | read the fiscal-year end from the statements; group DPU by fiscal operating period | FY2026 shown as "incomplete 0.587" while it was complete at 0.7815 |
| 2 | REIT normal profit = net investment income | FS26 | for `sector_profile: reit` take `Net Income − Gain On Sale Of Security` (yahoo) as normal EPS by default | EPS CAGR 18.7% / 10.9% measured revaluations |
| 3 | Capital returns inside distributions | DP | split dividend vs capital return in A1 | FY2015 0.62 was 59% capital return |
| 4 | REIT cash test | Y | replace A7 (OCF − capex) with distributions ÷ NII for REITs; OCF includes property purchases | A7 shows −0.6× to −1.2× for a REIT paying 87% of NII |
| 5 | Units outstanding history | CM | per-unit series on weighted units; flag issues below NAV | yahoo units 3,075.6 M (2022–23) wrong; true 3,063.4 M |
| 6 | Leasehold share and remaining life | AM decks | manual_facts fields for leasehold % of value and weighted life | asset runoff invisible in NII |
| 7 | DCA horizon | `dca_yoc` | year 20 and "keep buying" variant (as PTTEP book #8) | — |

---

## 10. Where the fact sheet / cache was wrong or has been replaced (no earlier FTREIT book exists)

| # | Fact sheet 2026-12-16 | This book | Type |
|---|---|---|---|
| 1 | A1 FY2025 = 0.7685; "FY2026 incomplete 0.587"; base FY2025 | fiscal FY2025 = 0.762, FY2026 = **0.7815** complete (DP, AM26); SET groups by calendar year of the operating period (0.7685 = Jan–Mar 25 + Apr–Jun 25 + Jul–Sep 25 + Oct–Dec 25 — `guess:` exact fit) | year labelling |
| 2 | A2: one cut 2017 (0.6437 → 0.5345, −17%) | no fiscal-year cut; the real fall is the 2016 quarterly run-rate 0.180 → 0.160 (−11%); FY2018 was an 11-month period (0.59) | labelling |
| 3 | A3 / A5: EPS 1.33 (2018), 0.44 (2020), 1.04 (2025); CAGR 18.7% / 10.9% → scenarios 10 / 10 / 10% | EPS includes revaluation gains/losses; NII per unit 0.6683 → 0.9031; scenarios **−1 / 2 / 3%** | method |
| 4 | A4 / DCA y10 mid 10.0% / 15.5%; T2 15.5% · C2 9.6% | 6.7 / 7.4% · T2 7.4% · C2 6.7% | method |
| 5 | A7 OCF − capex −0.6 to −1.2× | REIT OCF contains property purchases; distributions = 0.85–1.00× NII | definition |
| 6 | A1 2014 0.2129, 2015 0.3710 (yahoo-scaled) | FY2015 0.6222 incl. 0.3677 capital return (DP) | scaling / labelling |
| 7 | A12 payout 151% (2020), 102% (2024) on reported EPS | 88% / 94% on NII (section 2.2) | method |
| 8 | A10 PE 12.4 on EPS 1.04 | PE on NII 14.3 | method |
| 9 | Y shares 3,075.6 M (Sep 2022 / 2023) | 3,063,387,048 (FS23) | data error |
| 10 | Candidates round 2 (CN section 5): mechanical growth | earnings-based −1 / 2 / 3% | method |

---

## ค่าที่ต้องจดลง config

Head writes these into config.json (`normal_eps` and `holdings.growth_scenarios`); this job did not edit config.json. After entry run `fact_sheet.py FTREIT --refresh`. Keys are **fiscal years ending 30 September** (FY2026 = Oct 2025 – Sep 2026); the fact sheet's dividend columns use calendar-period grouping (section 10 #1), so the head should decide how the script aligns them before relying on A12. FY2018 and earlier are left out (conversion year, 342–567 M units).

```json
{
  "normal_eps": {
    "FTREIT": {
      "2026": 0.9031,
      "2025": 0.8497,
      "2024": 0.7916,
      "2023": 0.8140,
      "2022": 0.8223,
      "2021": 0.7940,
      "2020": 0.7625,
      "2019": 0.6683,
      "_source": "research/ftreit-deep-dive-2026-12-16.md section 2.2 - REIT normal profit = net investment income (net profit minus net gain/loss on investments, i.e. fair-value revaluation of properties + gain on sale) / weighted units; fiscal years end 30 Sep. FY2026 2,965.34 M / 3,283.39 M units (audited FS FY2026 signed 2026-11-24; removed fair-value loss -272.81 M); FY2025 2,789.92 M / 3,283.39 M (net profit 3,464.35 minus gain on investments +674.43 M; FS FY2026 comparatives, Annual Report 2025, yfinance); FY2024 2,558.07 / 3,231.7 weighted (raise 25 Dec 2023); FY2023 2,493.52 and FY2022 2,518.90 / 3,063.39; FY2021 2,370.98 / 2,986.1 weighted; FY2020 2,098.99 / 2,752.7 weighted; FY2019 0.6683 as published (FS FY2019)",
      "_as_of": "2026-12-16"
    }
  },
  "holdings": {
    "growth_scenarios": {
      "FTREIT": {
        "bad": -0.01,
        "mid": 0.02,
        "good": 0.03,
        "source": "research/ftreit-deep-dive-2026-12-16.md section 4.1 - earnings-based on NII per unit from the FY2026 base (DPU 0.7815, payout 86.5% of NII): NII/unit CAGR FY2019-26 4.4% (includes occupancy 83 -> 92%), FY2021-26 2.6%, FY2022-26 2.4%; DPU FY2019-26 2.3%; rent per sqm flat 167-171 since FY2020. bad = occupancy back to ~86% plus leasehold expiries 2039-2053 (19.4% of value) unreplaced; mid = rent reversion + accretive sponsor acquisitions minus leasehold runoff; good = FY2021-26 record repeats",
        "as_of": "2026-12-16"
      }
    }
  }
}
```

`special_dividends`: none — DP labels no payment as special; FY2015 and FY2018 include capital returns (0.3677, 0.0960), not specials. FTREIT is not held: `holdings.costs` has no entry and none is proposed.

---

## acceptance (checked line by line)
- D1–D18 all answered with a fact-sheet section or external source + date: section 3, 18 rows (D3 not applicable with the check done; D18 answered with the REIT analogue)
- D1 normal EPS of FY2025 with what was removed and why: 0.8497 vs reported 1.055 — removed +674.43 M net gain on investments (revaluation + 0.8 M sale gain) because it is not rent, not cash and excluded from distributable profit; FY2026 0.9031 also given
- D2 numeric year-5 DPS from an earnings-based rate + obstacles: 0.743 / 0.863 / 0.906 (FY2031) at −1 / 2 / 3%; six obstacles listed
- D15 ≥2 beliefs with sourced counter-evidence and a falsifier tied to a T flag: 4 beliefs in 5A
- Must-answer 1 (DPU from rent vs dilution): section 3A-1 — units table with offer vs NAV + DPU / NII-per-unit / units CAGR table
- Must-answer 2 (occupancy, tenants, expiries, leasehold): section 3A-2 — number of tenants and lease-renewal statement "not found" with where looked
- Must-answer 3 (debt / LTV / rate sensitivity): sections 2.4 and 3A-3
- Must-answer 4 (sponsor, related-party injections): section 3A-4
- DCA 10 / 15 / 20 years for bad / mid / good, price grows / flat, side by side with PTTEP, KTC, AMATA, BBL, TCAP mid: section 4.3
- Config JSON block above parses as JSON (checked with `json.loads` after writing)
- Owner's 7–12% target: numbers reported only; no sentence concludes whether it is reached
- Files written: research/ftreit-deep-dive-2026-12-16.md · data/manual_facts/FTREIT.json · closing-price date used: 2026-12-15 (12.90)
