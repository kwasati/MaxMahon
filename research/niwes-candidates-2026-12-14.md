# Niwes candidates for the 4th stock (2026-12-14)

อาร์ท's order 2026-12-14: portfolio = AMATA · BBL · TCAP + 1 new dividend stock + 5% cash ("ใช่ หาใหม่สิ"). Procedure: `docs/find-new-stock.md`.

Scan: `screen_stocks.py --fresh` → `data/screener_2026-12-14.json` → `reports/scan_2026-12-14.md` · 930 scanned, 120 passed (main 113 / growth exception 7) · prices close 2026-12-11. Fact sheets (no `--cost`): `_archive/desk/2026-12/xd73/facts/<SYM>_2026-12-14.md`.

## 1. Shortlist rule (head)
From the passed list, excluding holdings and the "check data first" (abnormal yield) group: dividend paid ≥18 years in a row · market cap ≥20B · no lit flag (PAYOUT / LOSS / T1) · not a bank (portfolio already holds BBL TCAP + TISCO) · positive 10-year dividend growth. Then 5 names got a fact sheet.

## 2. Same-day numbers
Candidate DCA rows use the fact sheet's **mechanical** growth rule (past dividend growth, capped 10%) — holdings use their **deep-dive** EPS-based scenarios from `config.json`. The candidate rows are therefore optimistic and **not a fair comparison** until a deep dive sets their scenarios (KTC: mechanical mid 8.9% vs its 2026-10-28 book mid 4%).

| | Price | Yield today | Paid in a row (yrs) | Cuts ≥10% (all history) | DCA y10 mid (price grows / flat) | Basis |
|---|---:|---:|---:|---:|---|---|
| PTTEP | 141.00 | 6.2% | 27 | 4 (2009 2014 2015 2020) | 8.3 / 10.9% | mechanical 5.8% |
| PTT | 37.80 | 6.1% | 25 | 3 (2008 2014 2020) | 7.9 / 9.9% | mechanical 5.0% |
| KTC | 35.20 | 5.0% | 14 | 2 (2006 2007) | 8.0 / 11.8% | mechanical 8.9% (book mid 4%) |
| BDMS | 20.90 | 3.6% ordinary (4.8% incl. 0.25 special FY2025) | 25 | 2 (2018 2021) | 4.6 / 5.8% | deep dive 5% (ordinary base) |
| AEONTS | 89.50 | 6.1% | 25 | 1 (2004) | 6.5 / 6.8% | mechanical 1.0% |
| AMATA (held) | 24.50 | 4.5% | 25 | — | 5.8 / 7.3% | deep dive 5% |
| BBL (held) | 179.00 | 5.6% | 22 | — | 6.3 / 7.2% | deep dive 2.5% |
| TCAP (held) | 76.75 | 4.6% | 24 | — | 5.6 / 6.8% | deep dive 4% |

## 3. Read (head, before deep dive)
- **PTTEP** — longest streak (27 yrs), 560B market cap, yield 6.2%, strong cash after investment (T4 clear). Dividend tracks oil price (4 cuts ≥10%); Niwes C6 question "industry not declining" must be answered for oil & gas. Deep dive.
- **BDMS** — the only non-financial, non-cyclical everyday business on the list (hospitals). Deep dive 2026-12-14 (`research/bdms-deep-dive-2026-12-14.md`): FY2025 DPS 1.00 includes a 0.25 special → ordinary yield 3.6%; mid year-5 DPS = 4.6% of price (C2 needs 6.9%/yr); about half of past dividend growth came from payout widening.
- **KTC** — strongest in the 2026-10-28 deep dive (`research/ktc-deep-dive-2026-10-28.md`); refreshed 2026-12-14 → `research/ktc-deep-dive-2026-12-14.md` (watch · payout jump untested until FY2026 DPS in Feb 2027 · BOT kept the minimum payment at 8% to 31 Dec 2028 · scenarios 0 / 4 / 6%).
- PTT — same oil exposure as PTTEP with more holding-company layers; PTTEP covers this theme. Skip.
- AEONTS — high yield but dividend flat (mid 1%/yr); never reaches 7% on DCA. Skip.

## 4. After the deep dives (2026-12-15 · Opus, books `research/<sym>-deep-dive-2026-12-14.md` · all deep-dive EPS-based scenarios = fair basis)

| | Verdict | Yield today | Scenarios bad/mid/good | DCA mid y10 (grows / flat) | DCA mid y20 (grows / flat) | What decides it |
|---|---|---:|---|---|---|---|
| AMATA (held) | WATCH | 4.5% | 0 / 5 / 9% | 5.8 / 7.3% | 9.4 / 11.9% | presale 9M = 22% of target; FY2026 DPS + Q4 data-centre deals |
| BBL (held) | KEEP | 5.6% | 0 / 2.5 / 4.5% | 6.3 / 7.2% | 8.1 / 9.2% | FY2026 DPS (late Feb 2027); a cut = T1 year 1 |
| TCAP (held) | KEEP | 4.6% | 1.5 / 4 / 7% | 5.6 / 6.8% | 8.3 / 10.0% | ttb profit (58% of TCAP 9M26); ttb tax shield ends 2027–28 |
| KTC | WATCH | 5.0% | 0 / 4 / 6% | 6.2 / 7.4% | 9.1 / 11.0% | FY2026 payout (Feb 2027); BOT kept min payment 8% to end-2028 |
| PTTEP | — | 6.2% | 0 / 3 / 5% | 7.2 / 8.3% | 9.7 / 11.2% | oil price; 4 cuts 25–51% in the same years as AMATA's (2009 2015 2020); Thai reserves 4.5 yrs |
| BDMS | — | 3.6% ordinary | 2 / 5 / 8% | 4.6 / 5.8% | — | FY2025 had a 0.25 special; mid year-5 = 4.6% of price (fails C2) |

Head's read (not an order):
- AMATA BBL TCAP: none trips F3 → no cut. AMATA stays WATCH.
- BDMS out (fails C2 on the ordinary dividend).
- KTC vs PTTEP: PTTEP pays more on every DCA horizon, but its dividend falls in the same bad years as AMATA (oil and the land cycle both turn with the economy), and its home reserves are short. KTC has not cut in 18 years and its risk is a different one (consumer credit). Head prefers **KTC** for steadiness; PTTEP if the higher payout matters more than overlapping bad years.
- Weight sketch for Art (cash 5%): AMATA 30 · BBL 25 · TCAP 20 · 4th 20. Financials would be 65% of the plan (+ TISCO off-plan) with KTC — R5 says that concentration is intended.

## 5. Round 2 — numbers only, no size cut beyond the 5 bn gate (Art 2026-12-15)
Section 1's 20 bn cut was the head's own and is dropped. Rule (ours): paid ≥10 yrs in a row · ≤1 cut ≥10% in 10 yrs · 10-yr DPS growth ≥3% · no flag · not a bank / already studied → STANLY SAPPE SIS SAT FTREIT SYNEX SKR SAUCE. Fact sheets `_archive/desk/2026-12/xd73/facts/<SYM>_2026-12-15.md` (mechanical growth — optimistic).

| | Price | Cuts ≥10% (all history) | Payout FY2025 | Flag lit | Read |
|---|---:|---:|---:|---|---|
| STANLY | 237.00 | 4 | 80% | — | real FY Mar-2026 DPS 25.00 = 10.7% at 233.00; scenarios -3 / 0 / +3% → `research/stanly-deep-dive-2026-12-16.md` |
| SAPPE | 32.80 | 1 | 69% | T4 | fewest cuts → deep dive → `research/sappe-deep-dive-2026-12-16.md` |
| SIS | 22.40 | 2 | 49% | — | low payout room → deep dive → `research/sis-deep-dive-2026-12-16.md` |
| FTREIT | 12.90 | 1 | 74% | — | REIT, 1 cut → deep dive → `research/ftreit-deep-dive-2026-12-16.md` |
| SAT | 17.20 | 4 | 93% | — | payout near 100%, cyclical — skip |
| SYNEX | 8.86 | 4 | 51% | T4 | 4 cuts + T4 — skip |
| SKR | 8.02 | 3 | 68% | — | yield 3.1%, growth exception only — skip |
| SAUCE | 41.00 | 2 | 83% | — | mid growth 6% mechanical, payout 83% — skip |

KTC: separate history / management / news study → `research/ktc-history-2026-12-16.md`.

## 6. For Art to decide
1. The 4th stock: PTTEP · KTC · or a round-2 name (round 2 done → section 7; head prefers PTTEP).
2. New weights (sketch above) → then `TARGETS` in `scripts/rebalance.py` + F1 in `roadmap/agreed-portfolio-framework.md`.

## 7. After round 2 + KTC history (2026-12-16 · Opus, books `research/<sym>-deep-dive-2026-12-16.md` + `research/ktc-history-2026-12-16.md` · closes of 2026-12-15)

| | Yield today | Scenarios bad/mid/good | DCA mid y10 (grows / flat) | DCA mid y20 (grows / flat) | What decides it |
|---|---:|---|---|---|---|
| STANLY | 10.7% (25.00, FY Mar-2026) | −3 / 0 / +3% | 10.0 / 10.0% | 10.0 / 10.0% | payout 108% of normal EPS, FCF 0.73× dividends 2 years, sales −22% since FY Mar-2020, Thai car output −41% since 2013, Japanese brands losing share to Chinese EVs, parent royalty = 24% of profit |
| SAPPE | 5.4% | 0 / 4 / 7% | 6.6 / 8.0% | 9.8 / 11.8% | export 70%, DPS −22% in FY2025 after the 2024 boom, 9M26 profit −12.9%; 2 plants still being built (2027, 2028–29) |
| SIS | 5.3% | 0 / 4 / 7% | 6.5 / 7.9% | 9.7 / 11.7% | FY2012 zero dividend (related-party default); 2026 inventory 3.65 → 5.96 bn and short-term loans 1.08 → 3.01 bn; new 10%-of-GP fee to the Lim group |
| FTREIT | 6.1% | −1 / 2 / 3% | 6.7 / 7.4% | 8.2 / 9.0% | leasehold 19.4% of value runs off 2039–2053; 985 m-unit mandate Jan 2027; tenants overlap AMATA (57% EEC/East); did not cut in 2020 |
| PTTEP (sec. 4) | 6.2% | 0 / 3 / 5% | 7.2 / 8.3% | 9.7 / 11.2% | oil price; cuts in the same years as AMATA |
| KTC (sec. 4) | 5.0% | 0 / 4 / 6% | 6.2 / 7.4% | 9.1 / 11.0% | KTC history: the −57% from the 2021 peak is the PE (40× → 10.8×) while EPS +61%; 2025 low = MSCI removal + forced sale of the No. 2 holder's pledged shares; no SEC / court / BOT case found |

Head's read (not an order):
- STANLY: highest yield, but it is today's payout of ~100% on a flat-to-shrinking business tied to Japanese car makers in Thailand — a 10–20-year monthly buy rests on the trend, and the trend is down. Not the 4th stock.
- SAPPE / SIS: DCA numbers sit at KTC's level, below PTTEP, with more single-company risk (export swings / thin-margin distribution + 2026 working-capital build). Keep on watch, not the 4th.
- FTREIT: steady, but lowest growth and shares AMATA's driver (Eastern Seaboard factories).
- Between the two finalists: KTC history removed the governance fear (the fall was valuation, not the business), but KTC would make financials 65% of the plan. PTTEP has the highest sustainable DCA numbers of all eight and adds a sector the plan lacks; its weak point (cuts in AMATA's bad years) is what the 5% cash is for. Head now prefers **PTTEP**.
