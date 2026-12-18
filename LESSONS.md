# LESSONS — กล่องจด 4-MaxMahon
กล่องจดรอย่อย · ต่อท้ายด้วย `ws.mjs pass` เท่านั้น · ห้ามอ่านเพื่อใช้งาน — ความรู้ที่ใช้ได้อยู่ใน knowledge · ย่อยเมื่อ อาร์ท สั่ง


## 2026-10-19 job-13-dd-bbl (desk maxmahon/z79h)
<!-- z79h/job-13-dd-bbl -->
- bangkokbank.com unreachable by every route (curl: connection reset / 90 s timeout x3; WebFetch 60 s timeout x3) — but the bank's year-end press release is mirrored word-for-word on thaipr.net (?p=3146796 / 3293129 / 3563659) and thaitabloid.com (274317) with ECL, NPL, coverage, CET1/Tier1/CAR, NIM, loans · why: IR deck is the only place with the per-year bank table, mirrors carry the same numbers · evidence: table 2.2 of the book, all five FY rows filled from mirrors 2026-10-19.
- WebFetch's summariser mislabels dates on paywalled or Thai-calendar pages (marketscreener headline item summarised as "April 17, 2025" for a "Q1 2026" story; panphol sholder record "September 10, 2024" where the page is in B.E. years) · why: the small model guesses when the text is thin · evidence: both fetches 2026-10-19; book section 10 #8 flags the ambiguity. Treat any date from a fetch summary as unverified unless the article text was quoted.
- Normal EPS for a bank cannot be read from yfinance's "Gain On Sale Of Security" (FY2025 +12,473 m but Q4/25 −7,169 m, Q3/25 +9,223 m — inconsistent with UOBKH's quarterly FVPL/investment gains) · why: yahoo maps bank P&L lines inconsistently · evidence: files/bbl_yf_out.json vs utrade note 22 Oct 2025. Used total revenue − NII delta vs 2024 instead (book 2.3) — the bank's own gain table is still the thing to get.


## 2026-10-19 job-12-dd-amata (desk maxmahon/z79h)
<!-- z79h/job-12-dd-amata -->
- thaifin/SETSMART `diluted_eps` in `yearly_metrics` is unreliable before 2019 for AMATA (2011 0.45 / 2012 1.49 / 2015 0.47 / 2017 1.52 vs attributable profit ÷ shares 0.87 / 1.35 / 1.14 / 1.32) · why: probably separate-statement EPS in some years; the `net_income` column IS attributable (company FY2017 deck matches 1,198 / 1,409 exactly) · evidence: `data/screener_cache/2026-10-19/AMATA.BK.json` vs `_desk/maxmahon/z79h/files/sa_23416.txt` lines 266-267 → any EPS CAGR whose base-year EPS × shares ≠ net profit ±10% is suspect
- investor.amata.com document pages (annual-reports / presentations / company-profile) return 500/404 while the dividend-information and financial-highlights pages work; the 2025 One Report is on amata.listedcompany.com (curl 24 MB, pypdf 306 pages in 9 s) and the 9M-2025 deck on api.lcp.setgroup.or.th/file/presentation/8951 · why: SET-hosted mirrors are the reliable primary sources for this stock · evidence: fetch log in this job
- Brokers and news quote three different AMATA "net profit" figures for one quarter (Q2/2026: 1,795 incl. minorities / 1,584 attributable / 1,286 normalized) and mix presale with transfers (594 rai transfers vs 378 rai presale 1H2026) · why: industrial-estate reporting has two volume measures and a large minority line · evidence: PR vs R1 vs PI in the book's source table


## 2026-10-19 job-14-dd-tcap (desk maxmahon/z79h)
<!-- z79h/job-14-dd-tcap -->
- SEC One Report zip: plain `curl` returned http 000; adding `-e <SEC page URL> --tlsv1.2` and a browser UA made it download (43.6 MB, 506-page PDF inside). The zip also carries `FINANCIAL_STATEMENTS.XLS` — old BIFF format, needs `xlrd` (installed this job), and it holds the **separate** (parent-only) statements that the One Report text search could not isolate.
- The SET-hosted "MDA_TH_Final_20200219.pdf" that search returns for TCAP FY2019 is the Stock Exchange's own MD&A, not TCAP's — check the first page before trusting a search hit.
- FS cache EPS disagrees with the company for FY2019 (7.03 vs 9.43) and FY2020 (6.12 vs 6.26); yfinance quarterly EPS matched the MD&A exactly (2.52 / 2.02) — DC-3 applies to yearly_metrics EPS, not only to liabilities.
- WebFetch's summariser can misread a table cell (TCAP IR dividend table FY2020 net profit came back as "3,124" while EPS 6.26 × 1,049 mn ≈ 6,567) — cross-foot every table the tool reproduces.


## 2026-12-14 job-03-dd-ktc (desk maxmahon/xd73)
<!-- xd73/job-03-dd-ktc -->
- Net-profit growth of a lender can be a tax-rate change: KTC 9M26 net +14.3% but pretax +10.0% (Q3: +8.9% vs +3.8%). / Why: the October book read only net profit and cost lines. / Evidence: yfinance quarterly `Tax Provision` ÷ `Pretax Income` = 24.7% (9M25), 35.1% (Q4/25), 20.1% (each 2026 quarter).
- A job premise can expire between writing and running: "BOT minimum payment 10% from 1 Jan 2027" was deferred on 23 Nov 2026 to after 31 Dec 2028. / Why: regulator decisions land in late Nov–Dec. / Evidence: fintechnews.sg/142224 (24 Nov 2026), pattayamail 572979 (25 Nov 2026).
- KTC publishes two MD&A files per quarter; the reviewed one (`04-MDA-TH-3Q26-Reviewed.pdf`, same folder) adds post-period events and next-year targets that the unreviewed one (`05-…-Unreviewed.pdf`) lacks. / Why: the October book stopped at the unreviewed file. / Evidence: number diff of the two PDFs — no changed figure, added KTAH deal + 2027 targets.


## 2026-12-15 job-02-dd-bdms (desk maxmahon/xd73)
<!-- xd73/job-02-dd-bdms -->
- Special dividend hidden inside a "growth exception" pass. What: BDMS FY2025 DPS 1.00 = ordinary 0.75 + special 0.25, so the scan's yield 4.8% / PASSED_VIA_GROWTH is really 3.6% with the ordinary dividend flat vs FY2024. Why: set.or.th / yahoo carry no ordinary/special tag and `special_dividends` in config had no BDMS entry (same class as DC-2).
  Evidence: Notice of Dividend Payment 20 Apr 2026 ("normal dividend 0.40 + special dividend 0.25"); yahoo `dividendRate` 0.75. Advice: for every candidate, open the company's latest dividend notice before trusting a one-year DPS jump ≥25%.
- Company "core profit" is published every quarter. What: investor.bdms.co.th Financial Highlights sheet (1-page PDF, `storage/downloads/financial-highlights/financial-highlights-<q>q<yyyy>-en.pdf`) gives core vs net profit and payout for 5 years — normal EPS without reading the One Report. Why it matters: saved the D1 work; curl + pypdf reads it.
  Evidence: files in `_desk/maxmahon/xd73/files/bdms_dl/`.
- Cache EPS can be core in one year and reported in the others. What: `yearly_metrics` BDMS FY2019 `diluted_eps` 0.596 vs its own net profit 15,517 M ÷ ~15.8 bn shares ≈ 0.98 (0.60–0.63 is the core figure). Why: unknown (`guess:` thaifin source field). Evidence: `data/screener_cache/2026-12-14/BDMS.BK.json`; effect = FS A12 payout 2019 shows 92% (company basis 56%).


## 2026-12-15 job-04-dd-amata (desk maxmahon/xd73)
<!-- xd73/job-04-dd-amata -->
- AMATA's English press release labels land transfers as "pre-sales" / why: Q3/2026 release (thaipr 2026-11-24) says "pre-sales 258 rai (197 TH, 61 VN)", while the Thai SET summary and Pi / KGI / Krungsri give 258 rai as transfers and presale as 228 rai / evidence: book section 2.6 last paragraph — always cross-check presale vs transfer with a Thai broker note.
- `fact_sheet.py --out <path>` treats the path as a directory / why: the sheet is written to `<out>/AMATA_2026-12-14.md`, so a path ending in .md becomes a folder / evidence: `_desk/maxmahon/xd73/files/amata/AMATA_fs_cost2630_2026-12-14.md/AMATA_2026-12-14.md`. Also `ws.mjs file --job job-04-dd-amata` answered "cannot resolve job" and, given a path, printed `files/--job` — the command in the brief does not work as written.
- FY2026 will be a peak dividend base for AMATA (record margin + 478 M disposal gains) / why: a lower FY2027 DPS will show as "down 1 year" on the F3 counter although normal EPS may stay above FY2025 / evidence: book section 2.9 — judge FY2027 against normal EPS 2.73, not against FY2026.


## 2026-12-15 job-05-dd-bbl (desk maxmahon/xd73)
<!-- xd73/job-05-dd-bbl -->
- yfinance "Net Interest Income" for a Thai bank is not the bank's reported NII. What: BBL Q3/2026 shows 32,223 m on yfinance vs 29,041 m in the bank's release. Why it matters: the October book derived non-interest income as revenue minus that line, so its levels were mislabelled. Evidence: kaohooninternational.com/markets/592969 vs `files/bbl/bbl_yf_out.json`; pre-tax and net profit do match (12,148 vs 12,149).
- yfinance line "Gain On Sale Of Security" equals a bank's FVTPL + investment gains, so normal EPS for a bank can be scripted. What: 9M/2025 19,642 m vs UOB Kay Hian 19.63 bn; Q3/2026 3,404 m vs 829 + 2,575. Why: it replaces the hand search for the gains table when the IR site is blocked. Evidence: book section 2.3.
- Broker credit-cost figures taken from a search summary did not reproduce. What: DBS "1.52% FY2025 / 1.48% 1H26" vs ECL / average loans 1.36% / 1.32%, while InnovestX's Q3 1.19% reproduces exactly. Why: DC-3 again — a snippet number entered `manual_facts` in October. Evidence: book section 10 #1.
- bangkokbank.com now answers HTTP 403 (not a timeout) to curl; the bank's quarterly release is mirrored in English on thaipr.net within a day (thaipr.net/en/finance_en/3770511). Listed banks publish Q3 around 20 Oct, not mid-November.
- This harness refuses `py -I` without `-X utf8`, `&` background jobs in Bash, and heredocs over 50 lines; sequential curl with `-m 30` worked.


## 2026-12-15 job-06-dd-tcap (desk maxmahon/xd73)
<!-- xd73/job-06-dd-tcap -->
- A holding's "free" gain from its associate's buyback may not show in booked profit: ttb's treasury stock rose from 2.8% to 10.3% of issued shares, yet TCAP's booked share of ttb profit stayed 24.8-24.9% (Q3/2026 note 6.2 / ttb profit) / why: the pick-up tracks the stated stake on issued shares (cause not stated in the notes - guess) / evidence: book section 2.2, 2.6.
- Read a bank's PRE-TAX profit when it has a tax shield: ttb 9M/2026 net 16,139 mn includes a tax credit of 723 mn on pre-tax 15,412 mn, and only 2.0 bn of benefit is left / why: net profit can fall while the business grows / evidence: ttb 3Q26 MD&A (12 Nov 2026), book section 2.6.
- yfinance sharesOutstanding lags a live buyback: it implied ~9.35 mn TCAP shares bought, the SET daily report of 11 Dec 2026 says 19,612,500 / why: yahoo updates late / evidence: files/job06/a/dl/ts_2638267.txt.


## 2026-12-15 job-01-dd-pttep (desk maxmahon/xd73)
<!-- xd73/job-01-dd-pttep -->
- Cache EPS can have the wrong sign in a loss year: PTTEP FY2015 `diluted_eps` 4.77 while `net_income` is −31,590 M (company EPS −8.24, Annual Report 2019 5-year table); FY2017 9.27 vs 4.54.
  Why it matters: the fact sheet's LOSS flag stayed off, the 10-year EPS CAGR (12.1%) used a loss year as base, and A12 payout for 2017 showed 46% instead of 94%.
  Evidence: `data/screener_cache/2026-12-14/PTTEP.BK.json` vs `_desk/maxmahon/xd73/files/pttep/dl/ar2019.txt` line 4332 → check EPS sign against net income before trusting A3 / LOSS.
- Cache `bvps` can be in the reporting currency: PTTEP FY2023 / FY2024 bvps 3.549 / 3.82 (USD) → fact sheet A10 printed PBV 42.12 / 31.15.
  Why: the company's functional currency is USD (yahoo `financialCurrency` USD); two rows came through unconverted.
  Evidence: equity 499,327 / 535,595 M ÷ 3,970 M shares = 125.8 / 134.9 baht → real PBV 1.19 / 0.88.
- For a commodity producer the "abnormal base year" is the commodity price, not only one-offs: compare normal EPS only between years with a similar oil price (PTTEP FY2018 vs FY2025, Dubai 69.2 vs 69.4 → 5.8%/yr; the mechanical windows gave 1.5–21.6%).
  Why: fact-sheet windows 5 y / 10 y start at 2020 / 2015, both oil troughs.
  Evidence: book section 4.1; FRED POILDUBUSDM + World Bank annual file give yearly Dubai in one curl each (the World Bank annual xlsx at the old thedocs URL stops at 2024).


## 2026-12-16 job-05-ktc-history (desk maxmahon/5s3t)
<!-- 5s3t/job-05-ktc-history -->
- A big price low can come from a shareholder's margin call, not from the company. KTC's 2025 low of 24.00 came from the No. 2 holder's pledged shares (16.3% of KTC pledged in May 2025). Evidence: OR24 p126, kaohooninternational 559986, smartkarma.
- Year-end PE hides the peak multiple. KTC's year-end PE max was 28.6 (2020), but the daily-close peak was 40x (25 May 2021). Evidence: yfinance daily closes and FS A5 EPS.


## 2026-12-16 job-03-dd-sis (desk maxmahon/5s3t)
<!-- 5s3t/job-03-dd-sis -->
- what: fact sheet A1 skips a fiscal year with no dividend (SIS FY2012 = 0, loss 738.7 m), so A2 printed "2 cuts" and missed a -100% year
- why: A1 is built from paid dividends only; a year with no XD has no row, and A2 compares consecutive rows
- evidence: SIS IR dividend table "2012 No Dividend" (sis.listedcompany.com/dividend_policy.html) vs FS A1 2011 -> 2013; book section 10 row 1 and section 9 row 1


## 2026-12-16 job-02-dd-sappe (desk maxmahon/5s3t)
<!-- 5s3t/job-02-dd-sappe -->
- What: the fact sheet's T4 flag and its "cash covers 1.0 year" line for SAPPE both ignore money-market funds (Other Short Term Investments 535-620 m) and the one-off factory build (capex 1,418 m in 2024 vs 316 m in 2022).
- Why: A5/A7 read cash only and print no capex baseline, so a funded one-off build looks like an operating cash failure.
- Evidence: yfinance balance sheet 2023-2026 (cash + funds 2,532 -> 1,218 -> 1,300 m) and One Report 2025 s1.1.2 board approvals 1,630 m + 750 m; book section 3A and section 9 items 1-2.


## 2026-12-16 job-04-dd-ftreit (desk maxmahon/5s3t)
<!-- 5s3t/job-04-dd-ftreit -->
- FTREIT fiscal year ends 30 Sep, but the fact sheet groups REIT DPS by calendar year of the operating period: it showed FY2026 as 'incomplete 0.587' when FY2026 was complete (0.7815) and audited.
  why: set.or.th grouping + yahoo payment dates; the script has no fiscal-year-end field. evidence: DP table vs FS A1 (0.7685 = Jan-Mar 25 + Apr-Jun 25 + Jul-Sep 25 + Oct-Dec 25).
- For REITs, reported EPS includes property revaluations (FTREIT FY2018 +1,803.6 M) and OCF includes property purchases, so A3/A4 growth and A7 coverage are meaningless; normal EPS = NII (Net Income - Gain On Sale Of Security on yahoo). evidence: book sections 2.2, 10.


## 2026-12-16 job-01-dd-stanly (desk maxmahon/5s3t)
<!-- 5s3t/job-01-dd-stanly -->
- What: fact sheet groups dividends by "XD before July = previous year", so for a March fiscal year (STANLY) FY "2025" = 12.00 final of FY Mar-2025 + 8.00 interim of FY Mar-2026; the FY Mar-2012 −54% cut was merged away and "paid 13 years" should be 26.
- Why: fact_sheet.py assumes December year-ends; cache EPS column also does not match cache net profit for STANLY (25.04 vs 1,388 m / 76.625 m = 18.11).
- Evidence: yahoo dividends with XD dates + company dividend table (thaistanley.com IR) + yfinance lastFiscalYearEnd 2026-03-31; book section 9 items 1–3, section 10.


## 2026-12-17 job-06-code-drop-hong-leg (desk maxmahon/5s3t)
<!-- 5s3t/job-06-code-drop-hong-leg -->
Docs: ws.mjs file --job needs the full job file path, not the slug (ws ERROR cannot resolve job).


## 2026-12-17 job-07-code-targets-pttep (desk maxmahon/5s3t)
<!-- 5s3t/job-07-code-targets-pttep -->
ws.mjs file --job <job-file-stem> fails with "cannot resolve job"; and fact_sheet.py --out takes a directory, not a file path.
