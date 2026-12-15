# TCAP deep dive — "keep buying this every month for 10–20 years: still on track?"

- Created 2026-12-14 · job job-06-dd-tcap (desk xd73) · reference price **76.75 = close 2026-12-11** (fact sheet FS and yahoo Y agree) · holding cost 59.80 (`config.json` holdings.costs)
- New dated book. It starts from `research/tcap-deep-dive-2026-10-19.md` (OLD) but every number that matters was re-checked against Q3/2026 statements (TCAP filed 10 Nov 2026, ttb 20 Oct / 12 Nov 2026) and 11 Dec 2026 prices. Where OLD is now wrong or stale, see section 10.
- knowledge: `knowledge/domain/data-cross-check.md` → every DPS year agrees across FS (set.or.th + yahoo) and the company table / annual report; FY2019 special 4.00 kept apart; cache EPS cells that disagree with the company are flagged; numbers seen only in a snippet are labelled; investor material (MD&A, ttb deck, SET filings) opened first; SEC search on top holders repeated · `knowledge/domain/growth-metric-traps.md` → every growth rate states its base year; TTM EPS checked from quarterly data; FY2026 is running ahead of trend for non-repeatable reasons and is **not** used as a base · `knowledge/domain/thai-data-sources.md` → quarterly numbers from yfinance, cross-checked to the MD&A; PDFs by curl + pypdf; kaohoon / set.or.th not used.
- Ruler: `docs/niwes-principles.md` (C/Q/P/H/X principles section 1 · T1–T6 section 4 · D1–D18 section 5). Dr Niwes said nothing about TCAP that we can quote verbatim (C8 / P1 are a third party's interpretation) — every opinion about TCAP here is ours. Numbers we set ourselves are marked "ours".
- The owner's 7–12% is a direction, not a cut-off: section 4 reports the numbers as facts and gives no verdict on the target. No buy / sell order anywhere (R6).
- Working files: desk `xd73/files/job06/` — `tcap_q.py` + `tcap_q_out.txt` (yahoo), `dca.py`, `a/dl/` (TCAP Q3 MD&A, reviewed statements, buyback reports, TRIS, InnovestX), `b/dl/` (ttb deck, MD&A, SET filings, BoT brief), `c/` (annual report 2019 TH + EN text).

## 0. Keep or cut

**Verdict: KEEP** (same as 2026-10-28). F3 evidence: the sell rule opens a review only when DPS falls 2 years running — TCAP's regular DPS has risen 4 fiscal years in a row (3.00 → 3.10 → 3.20 → 3.30 → 3.50, FS A1) and the FY2026 interim is 1.50 vs 1.30 (+15%); T1 is clear, 0 cuts in 24 fiscal years (FS A2).

1. **The dividend is covered and the cover improved**: payout 48% of normal EPS 7.32 (FY2025); 9M/2026 profit 6,953 mn (+18.7%); the parent received 5,435 mn of dividends in 9M/2026 and paid 3,880 mn (1.40x) (Q3 separate statements).
2. **The engine (ttb) has not turned down yet, but its tax shield ends in 2027–28**: ttb 9M/2026 profit 16,139 mn (+4.8%), pre-tax 15,412 mn (+5.4%), interim DPS 0.081 (+23%), 35 bn buyback finished 27 Nov 2026 (15.81% of shares). Net profit still contains a tax credit; only 2.0 bn of tax benefit is left → this is the first thing to watch (section 2.6, flag T3).
3. **No flag says "wrong track"; the only issue is price**: yield 4.56% at 76.75 is below Niwes' 5% (C1) and TCAP passes through C2/C3 (year-5 DPS ÷ today's price: bad 4.9% / mid 5.5% / good 6.4%). Price is a cash-plan matter (F5), not a reason to stop under F3/F4.

---

## Source codes (used throughout)

| Code | Source | Data as of | Fetched |
|---|---|---|---|
| FS | System fact sheet `_desk/maxmahon/xd73/facts/TCAP_2026-12-14.md` (`fact_sheet.py TCAP --refresh`) — A1 DPS, A2 cuts, A3 growth, A4 lump + DCA, A5 EPS/ROE, A10 year-end PE/PBV/yield, A12 payout, flags | FY2025 + close 2026-12-11 | 2026-12-14 |
| Y | yahoo via yfinance `files/job06/tcap_q.py` → `tcap_q_out.txt` — unadjusted closes, quarterly statements to Q3/2026, raw ex-dividend rows for TCAP TTB THANI MBK PRG | close 2026-12-11 | 2026-12-14 |
| Q3 | TCAP Q3/2026 MD&A (SET 0083NWS101120262024493480E, 10 Nov 2026) + reviewed statements XLSX with notes (0083FIN101120261729440054E; consolidated + separate) — opened | 30 Sep 2026 | 2026-12-14 |
| TS | TCAP daily share-repurchase reports (SET, via thanachart.co.th set-announcement list); latest 0083NWS111220261753460270E | 11 Dec 2026 | 2026-12-14 |
| TTB-D | ttb 3Q26 investor presentation (media.ttbbank.com ir_investor_presentations/8355-en.pdf, 20 Oct 2026) | 30 Sep 2026 | 2026-12-14 |
| TTB-M | ttb 3Q26 MD&A (ir_mda/8441-en.pdf, 12 Nov 2026) | 30 Sep 2026 | 2026-12-14 |
| TTB-S | ttb SET filings: 8358 (22 Oct 2026, 5th buyback + form TS-1.2 + holder list of 8 Sep 2026) · 8450 (1 Dec 2026, buyback completed) · 8452 (3 Dec 2026, ING) · 8074 (19 May 2026, merger denial) · 7891 (17 Feb 2026, FY2025 dividend) | Dec 2026 | 2026-12-14 |
| IVX | InnovestX: TCAP note 11 Nov 2026 (opened) · ttb notes 21 Oct and 2 Dec 2026 (read through a page summariser) | Nov–Dec 2026 | 2026-12-14 |
| BOT | Bank of Thailand Banking Sector Quarterly Brief Q3/2026 (news-20261117-2.pdf, 17 Nov 2026) · policy-rate page | Q3/2026 | 2026-12-14 |
| TRIS | TRIS Credit News 268/2026, 28 Sep 2026 (PDF on thanachart.co.th) | Jun 2026 | 2026-12-14 |
| THANI | THANI Q3/2026 in TCAP analyst-meeting deck 13 Nov 2026 (tcap.listedcompany.com misc/PRESN/20261113-tcap-analyst-meeting-3q2026.pdf) | 30 Sep 2026 | 2026-12-14 |
| AR19 | TCAP annual report 2019, Thai + English PDFs (tcap.listedcompany.com misc/ar/20200312-tcap-ar2019-th.pdf) — income statement p195–197, note 11 p241, note 17.2 p262, note 43 p287, note 52 p318–319, 5-yr summary p4, board message p13–14 | FY2019 | 2026-12-14 |
| OLD | `research/tcap-deep-dive-2026-10-19.md` and its sources (One Report 2568 "OR", company dividend table "IR-DIV", snapshot "SN", holder list of 14 Sep 2026 "IR-SH") — used only where nothing newer exists; each use is marked | FY2025 / Sep 2026 | 2026-10-19 |
| ST | settrade company-profile page (first trading day) | — | 2026-12-14 |

Not reachable / not found this round: set.or.th and sec.or.th profile pages (403) · trisrating.com (403) · ttb filing 8452 has no text layer on re-check (content taken from the fetch tool's reading, one source) · no ttb shareholder register after the November buyback · no FY2027 targets from ttb (normally given in January) · no TCAP management statement on the FY2026 final dividend · no post-Q3 TCAP broker note other than InnovestX.

---

## 1. One-page answer

**Answer: still on track by every flag we can measure; the open question is not "is the dividend safe" but "how much of 2026's jump repeats".**

What TCAP is today (Q3 · TTB-S · TS):
1. **A leveraged holding company living on ttb.** 9M/2026 profit 6,953 mn: share of profit from associates 4,651 mn (67%), of which ttb 4,010 mn (**58%** of TCAP profit; 66% in 9M/2025). The "ttb ≈ 70%" shorthand is now high: dividend income, insurance and lower provisions grew faster this year. Stakes at 30 Sep 2026: ttb 24.54% consolidated (24.11% parent-only) · THANI 67.50% · Thanachart Insurance (TNI) **89.96%** · MBK 24.69% · PRG 24.80% (Q3 notes).
2. **Dividend record unchanged and extended**: 24 fiscal years paid, 0 cuts, up 4 years (FS A1/A2); FY2026 interim 1.50 (+15%).
3. **2026 is a boosted year**: 9M EPS 6.63 (+18.7%), TTM EPS 8.44 (Y). Of the +1,097 mn YoY: dividend income +610, expected credit loss −533, share of associates +397, insurance +186, investment gains +170, net interest income −262 (Q3 MD&A). The repeatable core (share of associates) grew **+9.3%** in 9M and only **+2.5%** in Q3 (1,542 vs 1,505).
4. **Two things changed since October**: (a) TCAP's own buyback is real — 19,612,500 shares (1.87%) for 1,525 mn by 11 Dec 2026, vs 1,066,600 at 30 Sep (TS · Q3); (b) ttb finished its 35 bn buyback two years early — treasury shares 15.81% of issued — and ING left the register (TTB-S).
5. **Two things to know that OLD did not have**: TCAP **sold 377 mn ttb shares** in 9M/2026 (stake 24.93% → 24.54%; cash 1,149 mn, Q3 note 6) — reason not stated in the notes; and ttb's net profit carries a **tax credit** (9M tax −723 mn on pre-tax 15,412 mn) with only 2.0 bn of tax benefit left "to be recognised within 2028" (TTB-M).
6. **Price**: 76.75 = yield 4.56% on FY2025 DPS, PE 10.5 on normal EPS 7.32 (9.1 on TTM), PBV 0.95 on book 80.57 (Q3) — still labelled "expensive vs itself" by our 25% rule (FS A10), down 14% from the 89.25 high of 11 Aug 2026 (Y).

Confidence: high on dividend history, Q3/9M numbers, both buybacks, FY2019 normal EPS (primary documents opened) · medium on FY2026 DPS (no company statement) and on the scenarios (depend on ttb after the tax shield).

For Art and the head to decide (not decided here): (a) adopt "ttb DPS + ttb pre-tax profit" as TCAP's lead flag (section 2.6); (b) write `normal_eps` 2019 = 5.36 (now resolved) and keep scenarios 1.5 / 4 / 7% with the new source text (last section); (c) nothing else changes in the plan.

---

## 2. Fact sheet

### 2.1 Dividend per share by fiscal year

Rule: interim (XD Sep of year N) + final (XD Apr of N+1) = FY N. FS A1 (set.or.th + yahoo) agrees with the company table for every FY2008–FY2025 (OLD: IR-DIV, 19 Oct 2026) and with AR19 p4 for 2015–2018 (1.80 / 2.00 / 2.20 / 2.60); Y raw ex-dates agree for 2024–2026.

| FY | Interim | Final | Regular DPS | Special | EPS (company) | Payout | Year-end close (unadjusted) | Yield | Sources |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2008 | 0.30 | 0.60 | 0.90 | — | 2.08 | 42% | — | — | FS · IR-DIV |
| 2009 | 0.35 | 0.60 | 0.95 | — | 3.99 | 24% | 22.10 | 4.3% | FS · IR-DIV |
| 2010 | 0.50 | 0.70 | 1.20 | — | 4.41 | 27% | 36.00 | 3.3% | FS · IR-DIV |
| 2011 | 0.50 | 0.70 | 1.20 | — | 3.91 | 31% | 26.75 | 4.5% | FS · IR-DIV |
| 2012 | 0.50 | 0.90 | 1.40 | — | 4.31 | 32% | 37.75 | 3.7% | FS · IR-DIV |
| 2013 | 0.60 | 1.00 | 1.60 | — | 7.49 (spike year) | 21% | 32.25 | 5.0% | FS · IR-DIV |
| 2014 | 0.60 | 1.00 | 1.60 | — | 4.24 | 38% | 31.75 | 5.0% | FS · IR-DIV |
| 2015 | 0.70 | 1.10 | 1.80 | — | 4.61 | 39% | 36.50 | 4.9% | FS · AR19 p4 |
| 2016 | 0.80 | 1.20 | 2.00 | — | 5.16 | 39% | 44.00 | 4.5% | FS · AR19 p4 |
| 2017 | 0.90 | 1.30 | 2.20 | — | 6.01 | 37% | 56.25 | 3.9% | FS · AR19 p4 |
| 2018 | 1.00 | 1.60 | 2.60 | — | 6.74 | 39% | 49.75 | 5.2% | FS · AR19 p4 |
| 2019 | 1.20 | 1.80 | **3.00** | **4.00** (paid Jan 2020, AR19 p13–14) | 9.43 reported · **5.36 normal** (2.7) | 56% of normal | 53.50 | 5.6% | FS · AR19 |
| 2020 | 1.20 | 1.80 | 3.00 | — | 6.26 (cache 6.12) | 48% | 34.50 | 8.7% | FS · IR-DIV |
| 2021 | 1.20 | 1.80 | 3.00 | — | 5.04 | 60% | 37.75 | 7.9% | FS · IR-DIV |
| 2022 | 1.20 | 1.90 | 3.10 | — | 4.98 | 62% | 42.50 | 7.3% | FS · IR-DIV |
| 2023 | 1.20 | 2.00 | 3.20 | — | 6.30 | 51% | 49.50 | 6.5% | FS · IR-DIV |
| 2024 | 1.25 | 2.05 | 3.30 | — | 6.35 | 52% | 50.50 | 6.5% | FS · Y |
| 2025 | 1.30 | 2.20 | **3.50** | — | 7.39 reported · 7.32 normal | 48% of normal | 58.25 | 6.0% | FS · Y |
| 2026 (open) | **1.50** (XD 11 Sep 2026) | — | — | — | 9M 6.63 | — | 76.75 (11 Dec) | trailing 12 m 3.70 = 4.8% | Y · Q3 |

- Cuts of the regular DPS in 24 years: **0**; flat years 2006 2008 2011 2014 2020 2021 (FS A1/A2).
- Growth, base year stated (FS A3): DPS 5 y (2020→25) 3.1% · 10 y (2015→25) 6.9% · 15 y 7.4% · 20 y 7.7% · EPS 5 y 3.6% (cache 6.12 → normal 7.32; company figures 6.26 → 7.32 give 3.2%) · 10 y 4.7% · 15 y 3.4%. The 10–20-year windows include the years TCAP consolidated Thanachart Bank (to 3 Dec 2019) — a different company; 2020→2025 is the honest window and 2020 is a normal-profit year for TCAP (the dividend-cap year for ttb, not a loss year).
- Cache cells that disagree with the company (flag for the head): EPS FY2019 7.03 vs 9.43 · FY2020 6.12 vs 6.26 · FY2013 7.60 vs 7.49 · FY2011 3.87 vs 3.91 (FS A5 vs IR-DIV / AR19).

### 2.2 Revenue, profit, cash (million baht) — where the profit comes from

| Consolidated | 2024 | 2025 | 9M/2025 | 9M/2026 | YoY | Q3/2026 (Q3/2025) | Source |
|---|---:|---:|---:|---:|---:|---|---|
| Share of profit from associates | 5,565 | 5,707 | 4,254 | **4,651** | +9.3% | 1,542 (1,505) | OLD (OR p145) · Q3 |
| — of which ttb | — | — | 3,839 | **4,010** | +4.5% | 1,347 (1,321) | Q3 note 6.2 |
| — MBK / PRG | — | — | 388 / 27 | 551 / 89 | | | Q3 note 6.2 |
| Net interest income (THANI + parent) | 2,809 | 2,622 | 1,998 | 1,736 | −13.1% | 551 (660) | Q3 · Y |
| Net insurance income | 590 | 1,118 | 853 | 1,039 | +21.8% | 229 (410, flood claims) | Q3 |
| Dividend income | 293 | 497 | 478 | **1,088** | +127.6% | 223 (118) | Q3 |
| Gains on investments | — | — | 67 | 237 | +254% | 226 (32) | Q3 |
| Expected credit loss | 1,003 | 738 | 623 | **90** | −85.6% | 7 (161) | Q3 |
| **Profit attributable to TCAP** | 6,655 | 7,750 | 5,856 | **6,953** | +18.7% | 2,188 (2,078; +5.3%) | Q3 · Y agree |
| EPS | 6.35 | 7.39 | 5.58 | **6.63** | | 2.09 (1.98) | Q3 |
| ROE (average equity) | 9.1% | 10.1% | 10.26% | 11.19% | | 10.37% | Q3 |

- Subsidiaries: THANI profit 9M 1,100 mn (+32%), Q3 400 mn; NPL 1.98% (2.56% end-2025, 3.31% end-2024), coverage 166%, loans 36,269 mn (−5.9% YTD) — profit up because provisions fell, the book is still shrinking (THANI). TNI profit 9M 1,096 mn (+27.9%), Q3 208 mn after flood claims (Q3).
- ttb's booked share ÷ ttb's own profit: 4,010 ÷ 16,139 = **24.8%** in 9M/2026 vs 24.9% in 9M/2025 (calc) — it tracks the stated stake on issued shares and did **not** rise while ttb's treasury stock went from 2.8% to 10.3% of issued. `guess:` the equity pick-up follows the stated percentage; the notes do not explain it.
- TTM profit 8,847 mn = EPS 8.44 (Y) > FY2025 7.39 — the trailing-year check passes, with the caveat in section 1 point 3.

### 2.3 Parent-only cash — dividends received vs paid (separate statements)

| | FY2024 | FY2025 | 9M/2026 | Source |
|---|---:|---:|---:|---|
| Dividends received by the parent | 4,090 | 4,384 | **5,435** (9M/2025: 2,718) | OLD (OR p260) · Q3 separate CF |
| — from associates: ttb / MBK / PRG | — | — | 3,523 / 547 / 144 | Q3 note 6.2 |
| Dividends paid to TCAP shareholders | 3,406 | 3,511 | **3,880** (final 2.20 + interim 1.50) | Q3 CF |
| Received ÷ paid | 1.20x | 1.25x | **1.40x** | calc |
| Cash-like: interbank + investments + FVTPL | — | 6,673 | 5,257 + 8,123 + 20 = **13,400** | Q3 separate BS |
| Debt securities issued and borrowings (+ interbank) | — | 26,642 | **27,697** (+ 0) | Q3 separate BS |
| Parent total liabilities / equity | — | 27,751 / 80,514 | 29,125 / 84,399 (**0.35x**) | Q3 separate BS |
| Cash from selling ttb shares | — | — | 794 parent (259 mn shares) · 1,149 group (377 mn shares) | Q3 CF · note 6 |
| Spent on own shares | — | — | 86.5 to 30 Sep · **1,525 to 11 Dec** | Q3 · TS |
| Double leverage (TRIS) | — | — | 107% at Jun 2026 (trigger 120%); buyback "does not materially affect" it | TRIS |

- Check: ttb dividends to the parent 3,523 mn = 0.068 final × ~23.8 bn shares + 0.081 interim × 23.52 bn shares (calc from TTB-S holder list) — the note and the arithmetic agree.
- Parent net debt 30 Sep 2026 = 27.7 − 13.4 = **14.3 bn** (18.6 bn at 30 Jun); about 1.44 bn more went into the buyback after 30 Sep.

### 2.4 Debt · capital · buyback

| Item | 2023 | 2024 | 2025 | 30 Sep 2026 | Source |
|---|---:|---:|---:|---:|---|
| Total assets | 158,138 | 160,791 | 154,674 | 159,004 | OLD (SN) · Y |
| Total liabilities | 80,783 | 80,309 | 68,662 | 68,982 | OLD (SN) · Y |
| Equity attributable to TCAP | 71,290 | 74,506 | 80,514 | 84,399 | Y · Q3 |
| Liabilities ÷ equity | 1.13 | 1.08 | 0.85 | 0.82 | calc |
| Book value per share | — | — | 76.78 (calc) | 80.57 | Q3 |
| Shares issued (mn) | 1,048.6 | 1,048.6 | 1,048.6 | 1,048.6; treasury 1.07 → **19.61 at 11 Dec** | Q3 · TS |

- **TCAP buyback** (board 30 Jul 2026: ≤7,500 mn, ≤104,861,673 shares, 17 Aug 2026–16 Feb 2027; shares must be resold or cancelled within 3 years of completion — Q3 note 17): cumulative 8.44 mn shares (24 Nov) → 14.18 mn (2 Dec) → 17.54 mn (8 Dec) → **19,612,500 shares = 1.87%, 1,525.1 mn baht, average 77.76** (11 Dec; that day 1.66 mn shares at 76.00–77.50) (TS). 20% of the budget used with 2 months left. It started in earnest only after the price fell back below ~80.
- No news of a special dividend replacing the buyback (searched; the announcement list shows only repurchase reports).
- TRIS A / Stable affirmed 28 Sep 2026; issue ratings could be lowered if TCAP "materially dilutes" its ttb stake (TRIS) — relevant now that TCAP sold 377 mn ttb shares.

### 2.5 ttb bank ratios (our stand-in for "ample cash"; Niwes gave no bank numbers) — copied to `data/manual_facts/TCAP.json`

| ttb | 2022 | 2023 | 2024 | 2025 | 9M/2026 | Source |
|---|---:|---:|---:|---:|---:|---|
| Net profit (mn) | 14,195 | 18,462 | 21,031 | 20,639 | 16,139 (+4.8%) | OLD (ttb releases) · TTB-D · Y |
| Stage-3 (NPL) ratio | 2.7% | 2.62% | 2.59% | 2.87% | **2.88%** (38.7 bn) | TTB-D |
| Coverage | 138% | 155% | 151% | 152% | **159%** | TTB-D |
| Credit cost total / normal (bps) | — / 133 | 164 / 128 | ~150 (calc) | 136 / 106 | **136 / 100** | TTB-D |
| CET1 = Tier 1 / CAR | — | 17.0 / 20.7 | 16.9 / 19.3 | 17.5 / 19.5 | **16.8 / 18.8** (before the 14 bn November buyback) | TTB-D · TTB-M |
| NIM | 2.95% | 3.24% | — | 3.04% | 3.04% (Q3 3.09%) | TTB-D |
| Loans | +0.4% | −3.5% | −6.6% | −2.9% | 1,187 bn, **−1.5% YTD**, +0.3% QoQ | TTB-M |
| DPS / payout | 0.073 / 50% | 0.105 / 55% | 0.130 / 60% | 0.134 / 60% | interim **0.081 / 65%** | TTB-D p39 · TTB-S 8450 · Y |

- Correction to OLD: ttb CET1 at Jun 2026 was 17.0%, not 17.7% (17.7% was Mar 2026) (TTB-D).
- FY2026 guidance vs 9M (TTB-D p5): loans 0–2% (actual −1.5%, behind) · NIM 3.0–3.1% (3.04%) · stage 3 ≤3.2% (2.88%) · normal credit cost 130–135 bps (100) · cost-to-income mid-40s (46%). Long-term aims: ROE >10% (9M 9.1%), CET1 ~16% "comfortable level".
- System (BOT, Q3/2026): loans **+4.0% YoY** (Q2 +2.0%; corporate +10.4%, SME −4.2%, consumer −0.5%) · NPL 2.82% (535.2 bn) · stage 2 6.68% · bank net profit 69 bn (+4.2% YoY; 9M 215 bn) · policy rate 1.00%, held 28 Oct 2026.

### 2.6 Must answer (1) — ttb Q3/2026, 9M, dividend outlook; should ttb DPS be TCAP's leading flag?

| ttb | Q3/2026 | 9M/2026 | Source |
|---|---|---|---|
| Net profit | 5,457 mn · +3.0% YoY · −1.0% QoQ | 16,139 mn · +4.8% | TTB-D · Y agree |
| Pre-tax profit | 5,064 mn · +2.7% | 15,412 mn · +5.4% | TTB-M |
| Tax expense (income) | −393 mn | **−723 mn** (9M/2025 −777) | TTB-M |
| Remaining tax benefit | 2.0 bn at 30 Sep 2026, "within 2028"; deck: "tax shield set to expire in the coming quarters" | | TTB-M · TTB-D |
| Treasury shares | 10.29% at 30 Sep → **15,423 mn shares = 15.81% of issued, 35.0 bn, average 2.27** after the General Offer of 16–27 Nov 2026 at 2.60 | | TTB-S 8450 (opened TH + EN) |
| Cancel or resell | not decided ("the Board will consider … in due course"); resale only from 3 months after completion, within 3 years | | TTB-S 8358 form TS-1.2 |
| Dividend | interim 0.081 (XD 7 Sep 2026) at 65% payout (FY2024–25: 60%); no FY2026 full-year statement found | | TTB-S 8450 · Y |
| Broker view (InnovestX 21 Oct / 2 Dec 2026) | FY2026 profit +4%, **DPS 0.184**; FY2027 profit −5%, DPS held; tax shield used up by 1Q27 | | IVX (via summariser) |
| Holders, 8 Sep 2026 (% of issued) | TCAP group 23,948.5 mn = 24.54% (parent 24.11%) · Ministry of Finance 11.65% · ING 10.44% · treasury 10.29% | | TTB-S 8358 |
| After November | ING tendered 5,384 mn shares into the buyback and sold the last 4.92% on 2 Dec 2026 → 0% (one source, 8452). If TCAP's count is unchanged since 8 Sep, TCAP = 23,948.5 ÷ 82,148 mn outstanding = **29.2%** of shares that receive dividends (calc; no register published) | | TTB-S · calc |
| Merger talk | ttb denied any merger plan on 19 May 2026 (8074) → rumour only | | TTB-S |

Reading:
- **Dividend outlook — up for FY2026, less clear after.** Fewer shares + higher payout lift ttb's DPS even with flat profit: 0.134 → 0.184 would be +37% (IVX forecast, not a company number). To TCAP's parent, 23.52 bn shares × 0.184 ≈ 4.33 bn (calc) vs 3.5–3.9 bn that TCAP pays its own holders.
- **The risk sits in profit, not in this year's DPS.** At a 20% tax rate, 9M pre-tax 15,412 mn would give about 12.3 bn, not 16.1 bn (calc, ours — the bank gives no such figure). With 2.0 bn of benefit left, reported net profit can fall in 2027–28 while pre-tax profit grows. ttb's plan to hold EPS is the buyback (TTB-D).
- **Should ttb DPS be TCAP's leading flag? Yes — as an early-warning (T3) flag, not as a sell trigger.** For: ttb supplied 3,523 of the 5,435 mn the parent received in 9M/2026 (65%) and 58–66% of profit; ttb reports about 3 weeks before TCAP every quarter (20 Jan / Apr / Jul / Oct). Against: in 2019–2021 ttb's DPS went 0.040 → 0.045 → 0.038 under the BoT cap (TTB-D p39) and TCAP still paid 3.00 flat — a one-year fall in ttb DPS has been a false alarm once. Proposed wording (ours, for Art): ttb FY DPS down vs prior year **or** ttb pre-tax profit down 10% → look; down 2 years → open the TCAP review even if TCAP's own DPS has not moved. Read pre-tax profit, not net, until the tax shield is gone.

### 2.7 Must answer (2) — TCAP normal EPS FY2019: found

| Line (AR19; thousand baht unless noted) | FY2019 | FY2018 | Page |
|---|---:|---:|---|
| Profit attributable to the company — continuing | 1,729,979 | 1,768,109 | TH p196 |
| Profit attributable to the company — discontinued (Thanachart Bank group to 3 Dec 2019) | 9,077,080 | 6,071,319 | TH p196 |
| Profit attributable — total | 10,807,059 | 7,839,428 | TH p196 |
| Basic EPS continuing / discontinued / total | 1.51 / 7.92 / 9.43 | 1.52 / 5.22 / 6.74 | TH p17, p197 |
| Weighted shares (thousand) | 1,145,707 | 1,163,843 | note 43 p287 |
| Discontinued ops (mn): pre-tax 14,035 · tax 5,338 · profit 8,697 · **gain on sale of subsidiaries 4,664** · total 13,361 | | | note 52 p318–319 |
| Gain on the sale: 53,647 mn separate, 4,664 mn consolidated | | | note 11 p241 |

- **Tax on the gain: nil.** The 4,664 mn is shown below the tax line of note 52, and note 17.2 (p262) lists the gain as non-taxable in the separate statements (tax effect −10,729 mn = 53,647 × 20%, separate tax expense 0).
- **Minority share of the gain: nil by arithmetic** (not stated): 9,077 − 4,664 = 4,413 mn to the company + 4,284 mn to minorities = 8,697 mn = the operating profit of the discontinued business; 4,413 ÷ 8,697 = 50.7% ≈ TCAP's 50.96% stake.
- **Normal EPS FY2019 = (10,807.059 − 4,663.620) ÷ 1,145.707 = 5.36** (= 1.51 continuing + 3.85 discontinued excluding the gain). The old "pre-tax, check before use" caveat is closed; the 5.4–6.2 range in OLD is replaced by one number.
- What 5.36 contains: 11 months of Thanachart Bank at ~51% after an unusually heavy tax line (5,338 mn = 38% of pre-tax vs 12% in 2018; the report does not explain it — `guess:` tax on intra-group disposals during the restructuring), a full year of the retained businesses, and about one month of the ttb stake. It is a pre-merger structure: usable for the FY2019 payout (3.00 ÷ 5.36 = 56%), **not** as a growth base. Management gives no normalised figure of its own (checked board message p13–14, MD&A p16–31, notes 2, 11, 17.2, 43, 52).
- FY2013 (EPS 7.49) is also a spike year; not quantified — not looked up this round.

### 2.8 Must answer (3) — expected FY2026 DPS

| Route | FY2026 DPS | Basis | Source |
|---|---:|---|---|
| Final unchanged at 2.20 | **3.70** (+5.7%) | interim 1.50 already paid; TCAP has never lowered a final below the prior year's in 2008–2025 | FS A1 · Y |
| Interim = 37–38% of the year, as in FY2023–25 (1.20/3.20, 1.25/3.30, 1.30/3.50) | **~4.00** (+14%) | 1.50 ÷ 0.375 | calc |
| Payout 47–48% (FY2025) of FY2026 EPS 8.44 (TTM) – 8.71 (IVX) | **4.0–4.2** | | Y · IVX |
| InnovestX, 11 Nov 2026 | **4.50** (51% payout; cut from 5.00 "to factor in the budget for treasury stock") | FY2026F profit 9,136 mn, EPS 8.71; FY2027F profit 8,606 mn, DPS 4.50 | IVX (opened) |

- `guess:` our central expectation is **about 4.00** (range 3.70–4.50) — three arithmetic routes meet there; the company has said nothing. Cash is not the constraint (2.3). Board decision expected around 19–20 Feb 2027 (FY2025: results and the 2.20 proposal released 20 Feb 2026; AGM 3 Apr, paid 30 Apr 2026 — Q3 MD&A · thaipr 3695243).
- A FY2026 DPS of 4.00 would be +14% in one year — ahead of even the good scenario's path (3.75). It would rest partly on items that do not repeat (dividend income, near-zero provisions) and on ttb's tax-shielded profit, so the scenario base stays FY2025 = 3.50 (deep-dive rule: latest complete FY; abnormal years are not a base).

---

## 3. D1–D18 one by one

Labels: num = from numbers · human = our judgement.

| # | Answer | Evidence + source (date in the source table) | Label | Conf. |
|---|---|---|---|---|
| D1 yield ≥5%? from normal profit? | **No at 76.75**: 3.50 ÷ 76.75 = **4.56%**; 3-year average 4.3% (FS A10; "3 years" is ours). On cost 59.80: 5.85%. **Normal EPS FY2025 = 7.32**: profit 7,750 mn minus +75 mn from the discontinued securities unit (sold to ttb 1 Jul 2025 — a one-off line, not part of the continuing group) = 7,675 ÷ 1,048.6 mn shares; re-checked, unchanged. Stricter alternative 6.94 also removes ~400 mn after tax of investment / foreclosed-asset gains (volatile but present every year, so we keep them). Provisions are a normal cost and stay in. Payout 3.50 ÷ 7.32 = **48%** → paid from normal profit. Abnormal years: **FY2019 normal 5.36** (2.7, resolved); FY2013 spike not quantified. No loss year in 10 years (FS). | FS A10 A12 · OLD (OR p145) · AR19 · Q3 | num+human | high |
| D2 year-5 DPS ≥5% of today's price? | Needs DPS ≥ 3.84 by FY2030 = **1.9%/yr** from 3.50. Earnings-based scenarios (4.1): bad 1.5% → **3.77** (4.9%) ✗ · mid 4.0% → **4.26** (5.5%) ✓ · good 7.0% → **4.91** (6.4%) ✓; FS flag C2 not lit. Why we trust it: payout only 48%; FY2026 DPS already likely 3.70–4.50 (2.8); ttb DPS rising on fewer shares; parent cash cover 1.40x. **Obstacles**: ttb's tax shield ends 2027–28 (2.6); ttb loans −1.5% YTD against a 0–2% target; TCAP's NII −13%; 2026's dividend income and near-zero provisions will not repeat; TCAP is selling, not adding, ttb shares; parent debt 27.7 bn. | 4.1 · FS A4 · TTB-M · Q3 | num+human | medium |
| D3 DPS rising? reaches 5% without obstacles? | Regular DPS up **4 FYs in a row**, interim FY2026 +15% (FS A1 · Y). 2020→2025: DPS 3.1%/yr vs EPS 3.2–3.6%/yr, payout 48% → 48% — the growth was not payout expansion (FS A12). Reaching 5% of 76.75 needs 1.9%/yr: mid and good clear it, bad misses by 0.07 baht. "No obstacles" is false — see D2. | FS A1 A3 A12 | num+human | high |
| D4 if business falls, does the dividend hold? | EPS can fall **52.2%** before payout hits 100% (FS A5, ours). Worst drop in A5 is 2014 −44% but 2013 was a spike base; worst normal-year drop 2020→2021 −19% (6.26 → 5.04). 2020–21: ttb DPS 0.045 → 0.038 under the BoT cap (TTB-D p39), TCAP paid 3.00 flat. Bank cushion (2.5): CET1 16.8%, coverage 159%, NPL 2.88%. Holding cushion (2.3): received 1.40x paid, cash-like 13.4 bn vs debt 27.7 bn. A ttb net-profit fall of ~20% when the tax shield ends would cut TCAP EPS by roughly 12–13% (20% × 58–66%, calc) — inside the 52% room. | FS A5 · 2.3 · 2.5 · 2.6 | num+human | medium |
| D5 streaks and stumbles | FS A5: revenue up 3 years, EPS up 3 years (both stumbled 2022), DPS up 4. EPS 2020–2022 (6.26 → 5.04 → 4.98) = COVID provisions at THANI + ttb's capped dividend/profit; back to 6.30 in 2023 → **temporary**. Q3/2026 is the first quarter where the core slowed (share of associates +2.5% YoY, profit −17% QoQ) — one quarter, watch. The cache "revenue" (18,718) is not the company's revenue and is weak evidence for a holding; C7 is "not re-confirmed" → supporting fact only. | FS A5 · Q3 | num+human | high |
| D6 how old, how big | Founded **1980** (OLD: One Report p22). First trading day on the SET **30 Apr 1975** per settrade profile (ST) — earlier than the 1980 founding the company itself states, so the listed vehicle predates the Thanachart name; one source says "listed 1982" (snippet only) → recorded as 1975 with a conflict note. Dividends 24 FYs without a gap (FS). Market cap **79.0 bn** = 76.75 × 1,029.0 mn shares outside treasury (80.5 bn on issued) vs our floor ≥5 bn. Peers (Y, 11 Dec): KBANK 585 bn · SCB 517 bn · BBL 345 bn · ttb ~212 bn (2.58 × 82.1 bn shares, calc). | ST · FS · Y · TS | num | high (listing year: medium) |
| D7 management and shareholders | Announced policy has **no %** — considers results and long-term shareholder return; interim when profit allows (OLD: One Report p66; recorded in manual_facts). Actual payout 47–62% since 2020, twice a year, never cut. 2026: buyback **executed** (1,525 mn so far) at an average 77.76 — slightly below book value 80.57, but above every year-end price in its own history. Points to know: cross-holding with MBK (MBK 24.90% of TCAP at 14 Sep 2026; TCAP 24.69% of MBK), same chairman (OLD: OR p36); PRG stake bought 2025 inside the MBK group; **377 mn ttb shares sold in 2026 without a stated reason** while buying THANI (+34.9 mn shares, 73 mn baht) (Q3). SEC search 2026-12-14 on MBK / Tantivit / Limthirakul / directors: nothing found — absence of a result, not proof. | Q3 · TS · OLD | human | medium |
| D8 a. industry declining? b. what disrupts it? | **a. Not declining, slow**: system loans +4.0% YoY in Q3/2026 (+2.0% Q2; −1.1% at end-2025) but the growth is large corporates (+10.4%); SME −4.2%, consumer −0.5%; NPL 2.82%; policy rate 1.00% (BOT). ttb sits in the weak segments: loans −1.5% YTD after −2.9% (2025) and −6.6% (2024); NIM 3.04%. THANI loans −5.9% YTD. Insurance and investment income are the growing pieces. **b. Disruption**: low rates squeezing NIM (happening); virtual banks (ttb names them as the cost benchmark — OLD: 2Q26 deck p6; licences issued, effect not measurable yet); flood claims hit TNI in Q3 (happening, small); electric trucks vs used-truck values — no dated source found. | BOT · TTB-D · TTB-M · THANI · Q3 | human | medium |
| D9 market leader? | **No.** ttb is a mid-sized bank whose own aim is ROE >10%, not leadership (TTB-D); THANI calls itself the leader in truck hire-purchase (OLD: OR p23) with no market-share number found; TNI mid-sized. TCAP's edge is structural (a large ttb stake + group control), not a moat. Q2 is not a confirmed Niwes quote. | TTB-D · OLD | human | low |
| D10 ample cash? | **ttb**: CET1 16.8% / CAR 18.8% at 30 Sep, expected to stay above 19.0% CAR after the last buyback (TTB-S 8450), coverage 159% — strong, but it has now handed 35 bn back, so the excess is smaller than in June. **TCAP parent**: cash-like 13.4 bn vs debt 27.7 bn; dividends received 1.40x paid; double leverage 107% (2.3). The bank is well capitalised; the holding is a modestly leveraged owner, not a cash-rich one. | 2.3 · 2.5 · TRIS | num+human | high |
| D11 debt vs industry | Consolidated liabilities ÷ equity 0.82 (1.13 in 2023); parent-only 0.35x; TRIS A / Stable. A6 / T6 not printed for banks (FS) → our holding version of T6 = double leverage (section 6). | Y · Q3 · TRIS | num | high |
| D12 crises 2008 / 2020 | 2008: 0.90 flat, 0.95 in 2009. 2020: 3.00 flat, flat 2021, growth again 2022 (FS A2). Price: 53.50 (2019) → 34.50 (2020, −36%) → above 53.50 again only at end-2025 (58.25): never a cut, but a 5-year price drawdown (FS A10). | FS A2 A10 | num | high |
| D13 hidden assets | Listed stakes at 11 Dec closes (Y): ttb 23,948.5 mn sh × 2.58 = **61.8 bn** (share count of 8 Sep) · THANI 67.50% × 6,229 mn × 1.99 = 8.4 bn · MBK 24.69% × 1,397.6 mn × 19.80 = 6.8 bn · PRG 24.80% × 764.5 mn × 10.75 = 2.0 bn → **79.0 bn = 76.8 / share = 100% of market cap**. Less parent net debt 14.3 bn → 62.9 / share. Unlisted: TNI 89.96% (9M profit 1,096 mn), life insurance, AMCs, group loans. Reading: you pay the listed stakes and get the insurer in exchange for the parent's debt — no holding discount (it was 30–40% at 35–50 baht per OLD). | Y · Q3 · TTB-S | num+human | medium |
| D14 price reasonable? | PE **10.5** on normal EPS 7.32 (FS), **9.1** on TTM 8.44 (Y) — PE <10 (P3, weak evidence) passes only on TTM. PBV **0.95** on book 80.57 (Q3) / 1.02 on FY2025 book (FS) vs own year-end range 0.58–1.09. Yield 4.56% at the 20th percentile of its 10-year year-end yields → label **expensive vs itself** (ours, 25% rule). Our −20% / −30%: 61.40 (5.7%) / 53.70 (6.5%). ttb itself: 2.58 = yield 5.2% on FY2025 DPS, 5.8% trailing (calc). Buying when cheap is the F5 cash plan (≤70 / ≤66 / ≤58), not this book. | FS A10 · Y · Q3 | num+human | high |
| D15 what we want to believe | Section 5.1 — five beliefs, each with counter-evidence and a falsifier tied to a T-flag; includes "Niwes holds it". | 5.1 | human | — |
| D16 wrong-track flags | Section 6 — T1–T6 for a bank holding, each mapped to a belief or a 5.2 risk. | 6 | num+human | — |
| D17 fit to keep adding? concentration | New plan: 4 dividend stocks + 5% cash (AMATA, BBL, TCAP + one new). BBL + TCAP = two of four names driven by Thai banking (rates, loan growth, BoT dividend caps); the businesses differ (BBL corporate / international; ttb retail / auto; THANI trucks; TNI non-life). If the fourth stock is also a lender, three of four share one macro. Weights are Art's call. | framework F8 | num+human | high |
| D18 | n/a — AMATA only. | — | — | — |

---

## 4. Dividend vs cost — facts only (the 7–12% direction is not judged here)

### 4.1 Must answer (4) — earnings-based growth scenarios (ours; base FY2025 DPS 3.50, payout held ~48%)

| Scenario | EPS growth / yr | Why (base year stated) |
|---|---:|---|
| bad | **1.5%** | ttb net profit falls when the tax shield ends (9M tax credit 723 mn; 2.0 bn left) and loans stay flat (−1.5% YTD); 2026's dividend income (+128%) and provisions (−86%) normalise; THANI book keeps shrinking. From normal EPS 7.32 (FY2025) this means FY2026's ~8.4–8.7 slips back and the 10-year average is barely positive. Lowest long window is EPS 15 y 3.4% (FS A3), so 1.5% is below every historical window. |
| mid | **4.0%** | EPS 2020→2025: 3.2% (company 6.26 → normal 7.32) to 3.6% (FS A3), post-merger structure, normal base year; 10 y 4.7% (2015 base). TCAP's own buyback adds a little if the 19.6 mn shares (1.87%) are cancelled. Unchanged from October. |
| good | **7.0%** | ttb's share count is down 15.8%: TCAP's share of the dividend-receiving shares is ~29% vs a booked 24.5% (2.6) — if the treasury shares are cancelled and the booked share follows, that is up to +19% on the ttb line ≈ +11–12% on TCAP EPS, spread over a few years; plus ttb pre-tax growth ~5% (9M +5.4%), plus TCAP's buyback to 5–10%. FY2026 EPS is already +15–19% over the base. Below our 10% ceiling. 2021→2025 (10%/yr) is a COVID-base trap and is not used. |

Scenarios are **unchanged at 1.5 / 4 / 7%**: the new facts push both ways (buybacks up, tax shield and one-off 2026 items down).

### 4.2 Lump held at cost 59.80 — DPS of year N ÷ cost (calc, `files/job06/dca.py`; year 5/10/15 DPS match FS A4)

| Scenario | g | Year 5 (FY2030) DPS → @59.80 · @76.75 | Year 10 | Year 15 | Year 20 |
|---|---:|---|---|---|---|
| bad | 1.5% | 3.77 → 6.3% · 4.9% | 4.06 → 6.8% · 5.3% | 4.38 → 7.3% · 5.7% | 4.71 → 7.9% · 6.1% |
| mid | 4.0% | 4.26 → 7.1% · 5.5% | 5.18 → 8.7% · 6.8% | 6.30 → 10.5% · 8.2% | 7.67 → 12.8% · 10.0% |
| good | 7.0% | 4.91 → 8.2% · 6.4% | 6.89 → 11.5% · 9.0% | 9.66 → 16.1% · 12.6% | 13.54 → 22.6% · 17.6% |

- Today: 3.50 ÷ 59.80 = 5.85% on cost; trailing 12 months 3.70 → 6.19%.
- FS flag T2 (year-10 mid at today's price below 7%, ours) prints "lit" at 6.8% — reported as a fact; it measures new money at 76.75, not the lump at 59.80 (8.7%).

### 4.3 New DCA money — equal amount every month from now at 76.75, buying **through** year N; dividend of year N ÷ all money put in (calc, same rule as FS A4 DCA; year 5 and 10 match FS)

| Scenario | g | 10 years: price grows with DPS / price flat | 15 years | 20 years |
|---|---:|---|---|---|
| bad | 1.5% | 4.9% / 5.3% | 5.1% / 5.7% | 5.3% / 6.1% |
| mid | 4.0% | 5.6% / 6.8% | 6.2% / 8.2% | 6.9% / 10.0% |
| good | 7.0% | 6.5% / 9.0% | 7.9% / 12.6% | 9.7% / 17.6% |

- FS variant (buy 10 years, then only hold): year 15 = 5.3 / 5.7 (bad) · 6.8 / 8.2 (mid) · 9.2 / 12.6 (good); year 20 (calc) = 5.7 / 6.1 · 8.3 / 10.0 · 12.9 / 17.6.
- "Price grows with DPS" = the yield at purchase stays 4.56% forever; "price flat" = every purchase at 76.75. Real buying with uneven amounts will land between the two columns. FS also prints the average purchase yield needed for 7% / 12% at year 10: 6.03 / 10.34% (bad) · 4.73 / 8.11% (mid) · 3.56 / 6.10% (good) — facts, no verdict.
- If FY2026 DPS comes in near 4.00 (2.8), every row moves up by about one year of the good path; the table deliberately does not assume it.

### 4.4 Numbers still unknown that would move the answer
1. FY2026 final DPS (board ~19–20 Feb 2027): 2.20 → 3.70 · ~2.50 → 4.00 · 3.00 → 4.50.
2. ttb FY2026 results (~20 Jan 2027) and its 2027 targets: profit after the tax shield, FY2026 payout (65% or more), DPS.
3. Whether ttb cancels the 15.81% treasury stock and whether TCAP's booked share then rises (Q4/2026 and 2027 share-of-profit ÷ ttb profit; today 24.8%).
4. Whether TCAP keeps selling ttb shares (stake 24.93% → 24.54% in 9 months) and what its buyback total is on 16 Feb 2027; cancel or resell.
5. How much of the 9M dividend income (1,088 mn) and near-zero provisions (90 mn) repeats in 2027.

---

## 5. What breaks it

### 5.1 D15 — what we want to believe (each with counter-evidence and a falsifier → flag in section 6)

| # | What we want to believe | Strongest counter-evidence + source + date | What proves it wrong (→ flag) |
|---|---|---|---|
| B1 | "Dr Niwes holds TCAP, so holding it is on track." | The description of his purchase is a third party's (C8: PE 7–8, PBV <1, yield ~5% in 2014); today PE 10.5 / PBV 0.95 / yield 4.56% (D14). His visible stake is 14.0 mn shares = 1.335%, rank 10 at 14 Sep 2026 (OLD: IR-SH) — nothing newer is published, so we cannot see whether he sold into the 2026 rally (high 89.25 on 11 Aug). His cost is not ours. | He is absent from the top-10 at the next record date (Apr 2027) → the case must stand on our own numbers: **T2** on our cost 59.80 and on new-money price. |
| B2 | "Never cut in 24 years, so it will not be cut." | 2020–21 was held only because the parent paid 3.00 while ttb's DPS fell to 0.038 under the BoT cap (TTB-D p39); the parent carries 27.7 bn of debt (Q3). ttb's net profit is flattered by a tax credit that ends 2027–28 (TTB-M, 12 Nov 2026). | **T1**: FY2026 total < 3.50 or FY2027 < FY2026 · **T3**: ttb FY DPS down, or ttb pre-tax profit −10% · **T4**: parent dividends received < paid for a full year. |
| B3 | "ttb's buyback hands TCAP a bigger share of ttb for free." | The booked share ÷ ttb profit stayed 24.8–24.9% through 9M/2026 while treasury stock rose to 10.3% (Q3 note 6.2, calc); TCAP **sold** 377 mn ttb shares in the same period (Q3 note 6); ttb has not decided to cancel (TTB-S 8358, 22 Oct 2026). What is real so far is the higher DPS per ttb share. | Share-of-ttb-profit ÷ ttb profit still ≤25% in FY2027 **and** treasury shares resold instead of cancelled → drop the lever from the good scenario (**T2** recompute). |
| B4 | "9M/2026 profit +18.7% means TCAP has become a growth stock." | +610 dividend income, −533 provisions, +170 investment gains explain more than the whole +1,097 mn; the core share of associates grew +9.3% in 9M and +2.5% in Q3; NII −13%; Q3 profit −17% QoQ (Q3 MD&A, 10 Nov 2026). InnovestX already has FY2027 profit **below** FY2026 (8,606 vs 9,136 mn, 11 Nov 2026). | **T3**: FY2027 normal profit (ex dividend income and gains) below FY2026 while DPS is raised on a higher payout. |
| B5 | "TCAP is the cheap way to own ttb." | Listed stakes = 100% of market cap; after parent net debt 62.9 / share vs price 76.75 (D13, 11 Dec 2026). ttb itself yields 5.2–5.8% vs TCAP 4.6–4.8% (D14). | Price ÷ listed-stake value ≥1.0 with yield <5% for 4 more quarters → new money passes only through C2/C3, not C1 (**T2** at purchase price; F5 ladder). |

### 5.2 Risks that are nobody's belief — ranked by likelihood × damage to the dividend (odds are `guess:`)

| # | Risk | Likelihood (10 y) | Damage to TCAP DPS | Temporary / permanent | Evidence |
|---|---|---|---|---|---|
| 1 | ttb net profit steps down when the tax benefit runs out (2.0 bn left) and loans do not grow | high (scheduled) | low–medium: DPS growth stalls; payout room absorbs it | one-time step, then permanent lower base | TTB-M · TTB-D |
| 2 | Thai retail / SME credit stays weak for a decade (SME −4.2%, consumer −0.5%, ttb −1.5% YTD) | medium | medium: flat DPS, as 2019–21 | permanent if it happens | BOT · TTB-M |
| 3 | BoT caps bank dividends in a crisis (2020–21 precedent) | medium | low–medium: parent paid through it once; cash-like 13.4 bn vs debt 27.7 bn | temporary | TTB-D p39 · Q3 |
| 4 | Capital recycled inside the MBK group or the ttb stake sold down further instead of returned (377 mn shares sold in 2026; PRG bought 2025) | medium | medium: TRIS names a material fall in the ttb stake as a rating trigger | permanent (governance) | Q3 · TRIS |
| 5 | Parent refinancing: 27.7 bn debt; 9.0 bn raised and 7.9 bn repaid in 9M/2026 | low | medium if downgraded | temporary | Q3 · TRIS |
| 6 | ttb ownership change after ING's exit; merger talk (denied 19 May 2026) | low–medium | unknown: could dilute or cash out the stake | permanent | TTB-S |
| 7 | THANI truck cycle; insurance catastrophe claims (Q3 floods) | medium | low: both small next to ttb | temporary | THANI · Q3 |

---

## 6. "Wrong-track" flags for TCAP (T1–T6 adapted to a bank holding) — every flag watches a belief or a 5.2 risk

| Flag | Measure | Where to read | Today | Open a review when | Points to "permanent" when | Watches |
|---|---|---|---|---|---|---|
| T1 DPS cut | regular DPS per FY vs prior FY (specials excluded; never interim vs full year) | FS A1 after the final (~Apr) | FY2025 3.50 ↑ · interim FY2026 1.50 ↑ | FY total below prior year | 2 FYs down in a row (F3 / FS rule) | B2 |
| T2 yield on cost, year 5 | DPS FY2030 ÷ 59.80 (lump) and ÷ purchase price (new money) | 4.2 · FS A4 | 6.3 / 7.1 / 8.2% on 59.80 · 4.9 / 5.5 / 6.4% on 76.75 | mid <5% of purchase price (C2) | <5% even in good | B1 B3 B5 |
| T3 why the dividend moves — **lead flag = ttb** | (a) ttb FY DPS and **pre-tax** profit (b) TCAP normal profit ex dividend income and gains (c) TCAP payout | ttb release ~20 Jan and quarterly · TCAP MD&A | ttb 9M pre-tax +5.4%, interim DPS 0.081 ↑ · TCAP normal EPS 7.32 (FY2025), 9M 6.63 · payout 48% | ttb DPS down YoY or ttb pre-tax −10% · TCAP normal profit down 1 year · payout >70% to hold DPS | ttb DPS down 2 years · TCAP normal profit down 2 years | B2 B4 · risk 1, 2 |
| T4 paid from real cash (holding version; FS skips T4 for banks) | parent dividends received ÷ paid · parent cash-like vs debt | separate cash flow / balance sheet | 9M/2026 5,435 / 3,880 = 1.40x · 13.4 bn vs 27.7 bn | <1.0 for a full year · parent debt up to fund dividends or buyback | 2 years <1.0 with rising debt | B2 · risk 5 |
| T5 industry | BoT system loans + NPL · ttb loans + NIM · THANI NPL | BoT quarterly brief · ttb deck · TCAP deck | loans +4.0%, NPL 2.82% · ttb −1.5% YTD, NIM 3.04% · THANI 1.98% | system loans negative 4 quarters · ttb NIM <2.8% · THANI NPL >5% | 8 quarters of contraction with ttb pre-tax falling | risk 2, 7 |
| T6 debt vs group (holding version) | TRIS double leverage · parent liabilities ÷ equity · ttb CET1 · **TCAP's ttb stake** | TRIS · separate BS · ttb deck · note 6 | 107% · 0.35x · 16.8% · 24.54% | DL >115% · ttb CET1 <15% · stake <24% | DL >120% or a TRIS downgrade | B3 · risk 4, 5, 6 |

Rule (principles section 4): T1 or T2 lit **and** T3/T4/T5 say permanent → open a portfolio review · lit but temporary → hold (H2) · never an automatic sale (R6). Next dates: ttb FY2026 results ~20 Jan 2027 · TCAP buyback ends 16 Feb 2027 · TCAP FY2026 results + final DPS ~19–20 Feb 2027 · ttb treasury-stock decision: no date.

---

## 7. Is today's price cheap or expensive (for the cash plan — not a quality judgement)

| Price | Yield on 3.50 | PE on normal 7.32 / TTM 8.44 | PBV (book 80.57) | Note |
|---:|---:|---|---:|---|
| 89.25 (high, 11 Aug 2026) | 3.9% | 12.2 / 10.6 | 1.11 | above every year-end PBV in 10 years |
| **76.75 (close 11 Dec 2026)** | **4.56%** | **10.5 / 9.1** | **0.95** | yield at the 20th percentile of own year-end yields → "expensive vs itself" (FS A10, ours); TCAP's own buyback average 77.76 |
| 70.00 (F5 step 1) | 5.0% | 9.6 / 8.3 | 0.87 | Niwes' C1 line |
| 66.00 (F5 step 2) | 5.3% | 9.0 / 7.8 | 0.82 | |
| 61.40 (−20%, ours) | 5.7% | 8.4 / 7.3 | 0.76 | |
| 58.00 (F5 step 3) | 6.0% | 7.9 / 6.9 | 0.72 | ≈ end-2025 (58.25) |
| 53.70 (−30%, ours) | 6.5% | 7.3 / 6.4 | 0.67 | ≈ end-2023/24 yields |

- If FY2026 DPS is 4.00, 76.75 is a 5.2% yield and the 5% line moves to 80 (calc) — a reason to re-cut the F5 steps after February, not before.
- Niwes' only price number, PE <10 (P3, weak evidence), passes on trailing earnings and fails on FY2025; "reasonable price" (P4) has no number.

## 8. Weight of one name

- In a 4-stock plan TCAP is a second bank-linked leg next to BBL; they share rates, loan growth and BoT dividend caps and nothing else (D17). TCAP is in effect a ~60–65% ttb position with a truck lender and an insurer attached — the weight Art gives TCAP is mostly a weight on ttb. Nothing in this book argues for changing the weight; it is Art's call.

## 9. What the system should prepare next time / data issues

| # | Item | Note for the head |
|---|---|---|
| 1 | Cache EPS cells differ from the company: FY2019 7.03 vs 9.43, FY2020 6.12 vs 6.26, FY2013 7.60 vs 7.49 | affects A3 5-year EPS (3.6% vs 3.2%) and A12 |
| 2 | `normal_eps` TCAP 2019 = 5.36 is now safe to enter (2.7) | then `--refresh` |
| 3 | The fact sheet on the desk was built without `--cost TCAP=59.80` — cost rows here are hand-calculated (`dca.py`), not printed by FS | re-run with `--cost` when the config is updated |
| 4 | `data/manual_facts/TCAP.json` rewritten to 2026-12-14 (listing year, Q3 ratios, both buybacks, stakes; TNI 89.96%) | data/ is git-ignored |
| 5 | FS A4 DCA stops at year 15 and stops buying at year 10; the 20-year / buy-through rows here are ours | optional script change |
| 6 | ttb pre-tax profit and tax line are not in any system table; needed for the T3 lead flag until the tax shield ends | add to manual_facts each quarter (done for 9M/2026) |
| 7 | F5 ladder for TCAP (≤70 / ≤66 / ≤58) is built on DPS 3.50; it shifts if FY2026 DPS is ~4.00 | revisit after Feb 2027 |

## 10. Where the 2026-10-19 book is now wrong or stale

| OLD said | Now | Source |
|---|---|---|
| Buyback "no evidence of execution"; brokers expect the money to go to dividends | 19,612,500 shares (1.87%), 1,525 mn baht bought by 11 Dec 2026 | TS |
| ttb buyback 21 bn done, 14 bn left through 2028 | all 35 bn done 27 Nov 2026; treasury 15.81% of issued | TTB-S 8450 |
| ING ~11.6% of ttb | ING at 0% after tendering into the buyback and a 2 Dec 2026 sale (one source) | TTB-S 8452 |
| TCAP's ttb stake 24.93%, rising "for free" toward ~27% | TCAP sold 377 mn shares → 24.54% of issued; ~29% of outstanding by arithmetic; booked share of profit still ~24.8% | Q3 note 6 · calc |
| Thanachart Insurance 100% | 89.96% | Q3 notes |
| THANI 66.94% | 67.50% | Q3 notes |
| ttb CET1 17.7% at Jun 2026 | 17.0% at Jun, 16.8% at Sep 2026 (17.7% was Mar) | TTB-D |
| Normal EPS FY2019 ≈ 5.36, pre-tax, range 5.4–6.2, "check before use" | 5.36 confirmed: gain non-taxable, no minority share | AR19 notes 17.2, 52 |
| SET listing year not found | first trading day 30 Apr 1975 (settrade; one conflicting snippet "1982") | ST |
| "ttb ≈ 74% / 70% of profit" | 58% in 9M/2026 (66% in 9M/2025); all associates 67% | Q3 |
| TRIS dated 29 Sep 2026 | Credit News 268/2026 is dated 28 Sep 2026 | TRIS |
| Parent net debt 18.6 bn (Jun) | 14.3 bn at 30 Sep, before ~1.44 bn more of buyback | Q3 |
| Price 82.50, yield 4.2%, PBV 1.03, listed stakes 104% of market cap | 76.75, 4.56%, 0.95, 100% | FS · Y |
| ttb tax shield not mentioned | 9M tax credit 723 mn; 2.0 bn benefit left — now risk no. 1 | TTB-M |

---

## ค่าที่ต้องจดลง config

The head writes these into `config.json` (the worker did not touch it). `special_dividends` TCAP 2019 = 4.0 stays (AR19 p13–14). Scenario rates are unchanged; only the source text and date move.

```json
{
  "normal_eps": {
    "TCAP": {
      "2025": 7.32,
      "2019": 5.36,
      "_source": "research/tcap-deep-dive-2026-12-14.md section 3 D1 + section 2.7 — FY2025: profit attributable 7,750 mn minus discontinued Thanachart Securities +75 mn (One Report 2568 p145) = 7,675 / 1,048.6 mn shares; stricter alternative 6.94 also removes ~400 mn after-tax investment and foreclosed-asset gains. FY2019: (10,807.059 - 4,663.620 mn consolidated gain on sale of subsidiaries) / 1,145.707 mn weighted shares; gain is non-taxable and carries no minority share (annual report 2019 note 52 p318-319, note 17.2 p262, note 43 p287); pre-merger structure with 11 months of Thanachart Bank - use for payout only, not as a growth base. FY2013 (EPS 7.49) also a spike year, not quantified.",
      "_as_of": "2026-12-14"
    }
  },
  "holdings.growth_scenarios": {
    "TCAP": {
      "bad": 0.015,
      "mid": 0.04,
      "good": 0.07,
      "source": "research/tcap-deep-dive-2026-12-14.md section 4.1 — EPS-based, base FY2025 normal EPS 7.32 / DPS 3.50: bad = ttb net profit steps down when its tax benefit ends (9M/2026 tax credit 723 mn, 2.0 bn left), ttb loans flat (-1.5% YTD), 2026 dividend income and near-zero provisions normalise; mid = EPS CAGR 2020-2025 3.2% (company figures) to 3.6% (FS A3), post-merger base, 10y 4.7%; good = ttb treasury stock 15.81% cancelled and TCAP's booked share follows (~29% vs 24.5%), ttb pre-tax growth ~5%, TCAP own buyback (1.87% bought by 11 Dec 2026), below the 10% ceiling. 2021-2025 10%/yr not used (COVID base). FY2026 (9M EPS 6.63, +18.7%) not used as base: boosted by non-repeating items.",
      "as_of": "2026-12-14"
    }
  }
}
```

## acceptance (checked line by line)
- D1–D18: section 3 has 18 rows, each naming FS sections or coded, dated sources. D1 gives normal EPS FY2025 7.32 with what was removed (discontinued securities unit +75 mn) and why. D2 gives year-5 DPS 3.77 / 4.26 / 4.91 from EPS-based 1.5 / 4 / 7% plus obstacles. D15 = five beliefs (5.1), each with sourced counter-evidence and a falsifier tied to T1–T4.
- Must answer: (1) section 2.6 · (2) section 2.7 (found: 5.36) · (3) section 2.8 · (4) sections 4.1–4.3.
- DCA 10 / 15 / 20-year table, price grows with DPS / price flat, bad / mid / good: section 4.3. The JSON block above parses.
- Section 0 = KEEP, naming the F3 evidence (DPS up 4 fiscal years, interim up, 0 cuts).
- Closing-price date used: 2026-12-11 (76.75).
