# KTC history 2005–2026 — price peak, earnings, management, news (research only)

- Written 2026-12-16 · job-05-ktc-history (desk 5s3t) · companion to `research/ktc-deep-dive-2026-12-14.md` (DD). DD's numbers are not repeated beyond what this file needs; "DD §x" points to them.
- Owner question: "it already peaked and the price has fallen a lot from the peak — trace the history, the management past and present, and the news."
- **No buy / sell order.** "ours" = arithmetic done in this job. `guess:` = a cause no command or source proved.
- Closing price used for "today": **35.80 on 2026-12-15** (Y). DD used 35.20 on 2026-12-11.

## Source codes

| code | source | fetched |
|---|---|---|
| Y | yfinance `KTC.BK`, `history(start=2004-12-01, auto_adjust=False)`, 5,390 daily rows 2004-12-01 → 2026-12-15; split 10:1 on 2018-07-13 (all prices below are split-adjusted); `dividends` list | 2026-12-16 |
| AR06 | KTC Annual Report 2006 — ktc.co.th/sites/cs/assets/ir/resources/document/investorkits-annual-report-49-en.pdf (125 pages, pypdf) | 2026-12-16 |
| AR18 | KTC Annual Report 2018 — ktc.co.th/sites/cs/assets/ir/resources/document/investorkits-annual-report-18-en.pdf (273 pages) | 2026-12-16 |
| OR24 | KTC 56-1 One Report 2024 — ktc.co.th/pub/media/sites/cs/assets/ir/resources/document/KTC-56-1-One-Report-2024.pdf (334 pages) | 2026-12-16 |
| FS10 | fact sheet `reports/facts/KTC_2026-10-28.md` A5 (net profit, EPS, ROE from `yearly_metrics`) and A10 (year-end PE / PBV) — cache, with the known bad cells listed in DD §9 | file in repo |
| MF | `data/manual_facts/KTC.json` (lender table 2022–2025 from MD&A FY2025) | file in repo |
| WS | web search result summaries (English queries), 2026-12-16. The article pages were **not opened**; dates and figures come from the search summary and are marked "(WS)". Links listed with each line | 2026-12-16 |

Not reachable / not done: set.or.th and market.sec.or.th enforcement pages were not opened directly (JS pages, TD-1); kaohoon / Bangkok Post pages not opened (403 per TD-1) — their headlines and summaries are used via WS only; net profit 2007–2009 not found in any file opened.

---

## 1. Price history 2005–2026

### 1.1 Year table (Y; daily closes, split-adjusted; "intraday" = daily High / Low)

| year | high close (date) | low close (date) | year-end close | year change | intraday high / low | main cause of the move (source) |
|---|---|---|---:|---:|---|---|
| 2005 | 2.725 (07 Feb) | 1.920 (02 Dec) | 2.000 | −16.3% | 2.750 / 1.900 | `guess:` funding rate rising (AR06: funding rate 3.43% in 2005 → 4.87% in 2006); net profit 653 m (AR06) |
| 2006 | 2.925 (14 Dec) | 1.520 (17 Jul) | 2.850 | +42.5% | 2.950 / 1.510 | profit fell 653 → 439 m on funding cost and credit losses 2.5% → 3.3% (AR06 MD&A p44); price cause not found |
| 2007 | 3.100 (28 Dec) | 2.130 (29 May) | 3.100 | +8.8% | 3.100 / 1.990 | not found |
| 2008 | 3.050 (02 Jan) | 0.635 (24 Nov) | 0.790 | **−74.5%** | 3.100 / 0.620 | `guess:` global financial crisis; FY2008 dividend skipped (Y dividends: no payment in 2009) |
| 2009 | 1.430 (12 Oct) | 0.620 (30 Mar) | 1.280 | +62.0% | 1.450 / 0.610 | `guess:` market rebound after 2008 |
| 2010 | 1.470 (01 Oct) | 0.930 (19 Apr) | 1.230 | −3.9% | 1.520 / 0.930 | net profit only 224 m (FS10) |
| 2011 | 1.970 (04 Apr) | 0.950 (04 Oct) | 1.100 | −10.6% | 1.980 / 0.950 | **net loss 1,621 m**: flood provision 633 m on top of 4,978 m regular; net charge-off 10.0% vs 6.8% (TRIS via WS: ryt9.com/en/prg/120976, ryt9.com/en/trsn/126079) |
| 2012 | 3.150 (08 Nov) | 1.110 (04 Jan) | 3.100 | **+181.8%** | 3.200 / 1.100 | new CEO Rathian Srimongkol from Jan 2012, return to profit 255 m (WS: nationthailand.com/business/30362519; FS10) |
| 2013 | 5.025 (08 Feb) | 2.975 (24 Dec) | 2.975 | −4.0% | 5.150 / 2.900 | not found |
| 2014 | 7.500 (03 Sep) | 2.650 (02 Jan) | 6.400 | +115.1% | 7.550 / 2.600 | profit 1,283 → 1,755 m (FS10) |
| 2015 | 10.750 (24 Apr) | 6.225 (30 Jan) | 9.775 | +52.7% | 11.100 / 6.150 | profit +18% to 2,073 m (FS10) |
| 2016 | 15.200 (21 Oct) | 7.900 (04 Mar) | 13.800 | +41.2% | 15.650 / 7.900 | profit +20% (FS10); year-end PE 14.1 (FS10 A10) |
| 2017 | 18.600 (29 Dec) | 9.975 (31 Jul) | 18.600 | +34.8% | 18.650 / 9.500 | profit +32% (FS10); PE 14.4 |
| 2018 | 38.000 (14 May) | 17.100 (05 Jan) | 30.500 | +64.0% | 38.200 / 16.800 | profit +56% to 5,140 m (FS10); PE 15.3 |
| 2019 | 47.750 (31 Jul) | 27.750 (18 Jan) | 39.500 | +29.5% | 48.250 / 26.750 | profit +7% (FS10); PE re-rates to 18.5 |
| 2020 | 60.000 (25 Dec) | 23.800 (25 Mar) | 59.500 | +50.6% | 61.000 / 23.300 | COVID low in March; card ceiling cut 18% → 16% (DD §2.5); EPS −3.5% but PE 28.6 at year-end (FS10 A10) — **valuation** |
| 2021 | **83.000 (25 May)** | 53.500 (30 Nov) | 59.250 | −0.4% | **90.250** / 52.750 | Jan 2021 spike called "unusual" by Maybank Kim Eng; stock up 101% in 3 months, "above fundamentals" (WS: kaohoon.com/?p=414792); KTB Leasing deal (Feb–May 2021) |
| 2022 | 67.500 (09 Feb) | 53.750 (05 Jul) | 59.000 | −0.4% | 68.000 / 52.000 | record profit 7,079 m (MF) but PE falls to 21.5 (FS10 A10) |
| 2023 | 59.250 (09 Jan) | 43.250 (26 Oct) | 43.500 | −26.3% | 60.250 / 40.500 | cost of funds 2.39% → 2.64%, ROE 24.3% → 21.8%, NPL 1.78% → 2.19% (MF); `guess:` rate cycle + de-rating of growth stocks |
| 2024 | 50.000 (30 Dec) | 38.000 (11 Jul) | 50.000 | +14.9% | 50.500 / 37.000 | not found; profit +1.9% (DD §2.3) |
| 2025 | 52.000 (17 Feb) | **24.000 (30 Jun)** | 26.250 | **−47.5%** | 52.250 / 21.800 | MSCI Global Standard removal (announced 13 May, effective 30 May 2025) + **forced sale of the No. 2 shareholder's pledged shares** 23–30 Jun 2025 (section 4, items 13–17) — not an earnings event (profit FY2025 +4.6%, DD §2.3) |
| 2026 | 40.500 (20 Jul) | 24.800 (13 Jan) | 35.800 (15 Dec, year open) | +36.4% YTD | 41.250 / 24.400 | recovery; 9M26 profit +14.3% (DD); BOT keeps minimum payment 8% to 2028 (DD BOT8) |

Daily volumes that mark the 2025 event (Y): 14 May 2025 20.0 m shares (−9%, day after the MSCI announcement); 30 May 2025 **110.0 m** (MSCI effective day, −8.3%); 23 Jun 2025 close 29.50 (−15.1%); 24 Jun 25.00; **25 Jun 2025 1,071.6 m shares**; 30 Jun 2025 428.1 m; then 126–186 m a day into early July. Normal days in May 2025: 2–8 m.

### 1.2 The all-time peak

| item | value | source |
|---|---|---|
| Peak closing price | **83.00 on 25 May 2021** | Y (`Close.idxmax()`) |
| Peak intraday price | **90.25 on 11 Jan 2021** (close that day 79.00, volume 80.4 m) | Y · same date and price on TradingView (WS: tradingview.com/symbols/SET-KTC) |
| PE at the 83.00 close | **40.1×** FY2020 EPS 2.07 · 36.4× FY2021 EPS 2.28 (ours; EPS from FS10 A5 / DD §2.3) | ours |
| PE at the 90.25 intraday high | 43.6× FY2020 EPS (ours) | ours |
| PBV at 83.00 | **≈ 10.0×** book of ≈ 8.32 per share at end-2020 (ours: 59.50 ÷ FS10 PBV 7.15) | ours, FS10 |
| Dividend yield at 83.00 | 1.06% (FY2020 DPS 0.88) | ours |
| Day after the peak | 27 May 2021 close 73.50 (−11.4%), volume 159.2 m — `guess:` index-rebalance day at end of May | Y |
| Lowest close since the peak | **24.00 on 30 Jun 2025 (−71.1%)** | Y |
| Today | 35.80 (15 Dec 2026): **−56.9% from 83.00**; PE 10.8× TTM EPS 3.33; PBV 2.00× (book 17.88, DD) | Y · ours |

### 1.3 What the fall is made of (ours)

Price 83.00 → 35.80 = × 0.431. EPS FY2020 2.07 → TTM 3.33 = × 1.61. PE 40.1 → 10.8 = × 0.268. 0.268 × 1.61 = 0.431. **The whole fall is the multiple; earnings per share rose 61% over the same span.** PBV fell 10.0× → 2.0× while book per share roughly doubled (8.3 → 17.9).

---

## 2. Earnings and dividends against the price path

EPS = net profit to parent ÷ 2,578.334 m shares (post-split basis). Profit 2010–2025 from FS10 A5 (FY2018+ cross-checked with DD §2.3 and MF; 2014 cache EPS 2.44 replaced by 1,755 ÷ 2,578 = 0.68, DD §9). FY DPS = yfinance payment of the following April (Y), matched to DD §2.1 for FY2012–2025.

| FY | net profit (m) | EPS | DPS (FY) | year-end close | PE year-end | note |
|---|---:|---:|---:|---:|---:|---|
| 2004 | not found | — | 0.214 (0.084 + 0.130, two lines Apr 2005) | 2.39 | — | Y; pre-2008 rows unverified (DD §2.1) |
| 2005 | 653 | ≈0.25 | 0.20 (0.05 + 0.15) | 2.00 | ≈8 | AR06; EPS ours, `guess:` share count then ≈ 257.8 m pre-split |
| 2006 | 439 | ≈0.17 | 0.15 | 2.85 | ≈17 | AR06 |
| 2007 | not found | — | 0.12 | 3.10 | — | Y |
| 2008 | not found | — | none | 0.79 | — | Y (no payment 2009) |
| 2009 | not found | — | none | 1.28 | — | Y (no payment 2010) |
| 2010 | 224 | 0.09 | 0.045 | 1.23 | 14 | FS10, Y |
| 2011 | **−1,621** | −0.63 | none | 1.10 | loss | FS10, TRIS (WS) |
| 2012 | 255 | 0.10 | 0.04 | 3.10 | 31 | FS10, Y |
| 2013 | 1,283 | 0.50 | 0.20 | 2.98 | 6.0 | FS10 |
| 2014 | 1,755 | 0.68 | 0.275 | 6.40 | 9.4 | FS10 (EPS corrected) |
| 2015 | 2,073 | 0.80 | 0.325 | 9.78 | 12.2 | FS10 |
| 2016 | 2,495 | 0.98 | 0.40 | 13.80 | 14.1 | FS10 |
| 2017 | 3,304 | 1.29 | 0.53 | 18.60 | 14.4 | FS10 |
| 2018 | 5,140 | 1.99 | 0.82 | 30.50 | 15.3 | FS10, DD |
| 2019 | 5,524 | 2.14 | 0.88 | 39.50 | 18.5 | FS10, DD |
| 2020 | 5,333 | 2.07 | 0.88 | 59.50 | **28.6** | FS10, DD — EPS down, price +51% |
| 2021 | 5,879 | 2.28 | 1.00 | 59.25 | 26.1 | peak year (83.00 in May) |
| 2022 | 7,079 | 2.75 | 1.15 | 59.00 | 21.5 | MF, DD |
| 2023 | 7,295 | 2.83 | 1.27 | 43.50 | 15.3 | MF, DD |
| 2024 | 7,437 | 2.88 | 1.32 | 50.00 | 17.4 | DD |
| 2025 | 7,782 | 3.02 | 1.77 | 26.25 | **8.7** | DD — EPS record, price −47.5% |
| TTM 3Q26 | 8,596 | 3.33 | — | 35.80 | 10.8 | DD, Y |

PE for 2010–2015 = ours (close ÷ EPS above). 2016–2025 = FS10 A10 (ours where FS10 used the bad 2014 cell; not affected).

**Did the business peak or only the valuation?** Only the valuation, on reported numbers:
- EPS made a new high every year from FY2021 to FY2025 and again on the TTM to 3Q26 (table above). DPS rose every year FY2021–2025.
- What did peak is **the growth rate**, and the price followed it. EPS CAGR 2013→2018 = 31.8% a year (0.50 → 1.99, ours) — the years the market paid PE 14–29. EPS CAGR 2018→2021 = 4.6%; 2021→2025 = 7.3%; 2022→2025 = 3.2% (ours; base years named per GM-1). The 2020–2021 multiple of 28–40× was paid for a growth rate that had already slowed to single digits in 2019–2020.
- ROE also peaked earlier: 35.5% (2018) → 30.6% → 25.1% → 23.7% → 24.3% → 21.8% → 19.7% → 18.5% (2025) (FS10 A5, MF). Book per share grew faster than profit because KTC kept 54–60% of profit — so falling ROE is partly the arithmetic of retention, `guess:` and partly lower loan yields after the 2020 ceiling cut.
- Receivables: 107.7 bn at 3Q26 vs 111.2 bn at end-2024 (DD §2.2) — the book is not growing; profit growth since 2022 came from cost lines and tax (DD §Must answer 3).

---

## 3. Management and board

### 3.1 CEOs (President & CEO)

| years | name | came from / why changed | source |
|---|---|---|---|
| 1996 – end-2011 | **Niwatt Chittalarn** | first CEO, Director / President & CEO "1996–Present" in 2006; before KTC: General Manager, Royal Bangkok Sports Club (1999–2004). Left after 15 years — "retired" (WS). His last full year was the 2011 loss (section 1). | AR06 p24 · WS: bangkokpost.com/business/279546 ("The doctor is in"), nationthailand.com/business/30174732 |
| Jan 2012 – 31 Dec 2023 | **Rathian Srimongkol** | board meeting of 6 Dec 2011 appointed him director replacing a resigning director (OR24); before KTC: CFO of Siam City Bank (WS). Start date differs by source (1 / 11 / 30 Jan 2012, WS). Left KTC CEO role end-2023; **CEO of XSpring Capital from 2024** (Chairman of XSpring 2021–2024 while still KTC CEO; director of Krungthai Advisory 2021–2023). **Still a KTC director in 2024** ("2012 – Present Director"). | OR24 p27 and line "December 6, 2011 resolved that Mr. Rathian Srimongkol be appointed as a director" · WS: marketscreener insider RATHIAN-SRIMONGKOL-A0VQQ7 |
| 1 Jan 2024 – today | **Pittaya Vorapanyasakul** | joined KTC 1997; deputy CEO for cards, then consumer credit; last post before CEO: chief marketing & communications officer. First female CEO. Internal succession. Still CEO at the 2025 AGM (WS) and in 2026 KTC news (DD: EC 17 Nov 2026 — not re-checked) | OR24 ("January 1, 2024 (President & Chief Executive Officer)") · WS: bangkokpost.com/business/general/2636275, nationthailand.com/business/corporate/40036263 |

### 3.2 Chairmen

| years | name | link to KTB / state | source |
|---|---|---|---|
| ≤2006 – 2010 (start before 2006 not found) | **Pongsathorn Siriyodhin** | Assistant Advisor to the Minister of Commerce (1997–) | AR06 p22 ("Chairman"). WS listing gives 14 Apr 2010 – 20 Sep 2012 — **conflicts** with AR06; not resolved |
| about Jan 2011 – Apr 2016 | **Kittiya Todhanakasem** | listed as a director in AR06 (board pages); link to KTB not found | WS (marketscreener: 31 Dec 2010 / 1 Jan 2011 → 7–8 Apr 2016); resigned (S&P item, WS) |
| 13 May 2016 – Jul 2016 | **Tanyapong Thamavaranukupt** | not found | WS: spglobal.com/marketintelligence/en/news-insights/trending/rfh6ev1dppcvbcw9oeyxeq2 |
| Sep 2016 – May 2017 | **Poonpat Sripleng** | not found | WS (marketscreener); AR18: "resigned before the end of the term", effective 13 May 2017 |
| 13 May 2017 – Mar/Apr 2021 | **Parinya Patanaphakdee** | **First SEVP, Managing Director, Credit Restructuring & Asset Management Group, Krung Thai Bank** (2017–) — a serving KTB executive | AR18 p10 (date of appointment 13 May 2017) and AR18 board-change note (meeting 5/2017 of 12 May 2017) · end date WS (31 Mar / 1 Apr 2021) |
| about Apr – Oct 2021 | **Pongsit Chaichutpornsuk** (one listing only) | not found | WS — single source, unconfirmed |
| 20/21 Oct 2021 – today | **Prasong Poontaneat** (independent director) | **Permanent Secretary, Ministry of Finance 2018–2020; Chairman of Krung Thai Bank 2020**; Director-General Revenue Dept 2014–18, SEPO 2011–14, Customs 2010–11; Chairman of AOT 2014–20, TMB and Thanachart Bank; Chairman of EXIM 2011 | OR24 p16–17 ("2021 - Present Chairman of the Board") · 2026 AGM invitation and SD Report 2025 still name him (WS) |

Reading (facts): the chair is filled from Krung Thai Bank or the Ministry of Finance (the state owns KTB through the FIDF and MoF; `guess:` exact state stake in KTB not checked here). Five chair changes between 2016 and 2021 — three chairs within 13 months in 2016–2017. Why each changed: only "resigned" is on record (S&P, AR18); no reason stated in any source opened.

### 3.3 KTB link (facts)

- KTB holds **49.29%** (1,270,908,500 shares) at 31 Dec 2024 (OR24 p126); "Major Shareholders Agreement: None" (OR24).
- KTB is KTC's main sales channel: branches and the Krungthai NEXT app distribute KTC products (OR24 p124).
- Related-party deals: KTB Leasing bought from KTB — agreement 10 Feb 2021, 75.05% at 7.92 baht/share (594.4 m, cap 13.15), closed 21 May 2021, price adjusted down to 7.35 on 29 Nov 2021 (WS: ktc.co.th/en/news/corporate/invest-ktbleasing; bangkokpost.com/business/2066759). Then WIN bought 25 Aug 2026 and half of WIN + KTB Leasing sold to KTAH 21 Oct 2026 (DD D7).
- KTB "dissolves KTC's electronic money transfer services" (WS headline: kaohooninternational.com/markets/574566 — date not in the summary; page not opened).

### 3.4 Other large holders (new versus DD)

| holder | stake | source |
|---|---|---|
| Mongkol Prakitchaiwattana | **12.94%** (333.5 m) at 31 Dec 2024; reported 12.7% → 5.14% after selling 195 m shares on 25 Jul 2025; 5.70% (9M25 deck) and 5.64% (Y2025 deck) | OR24 p126 · WS: smartkarma.com daily brief "Krungthai Card (KTC TB): Buying Opportunity After Margin Call"; ktc.co.th KTC-Performance-Presentation-Y2025-Audited-5Mar2026.pdf (deck itself not opened) |
| Chanwit Prakitchaiwattana | 1.92% at 31 Dec 2024 | OR24 p126 |
| Chantana Jirattitepat | 4.87% at 31 Dec 2024 | OR24 p126 |
| Jaruwan Phatrapanyadee | 2.23% at 31 Dec 2024 | OR24 p126 |

### 3.5 Cases — found / not found

| type | result | where looked (2026-12-16) |
|---|---|---|
| SEC (Thailand) case against KTC or its directors / executives | **not found** | 2 web searches (English) on "Krungthai Card SEC fine / civil sanction / insider trading"; results were other companies (an SEC 2022 entry on a "Krungthai"-named securities firm, Krungthai XSpring Securities — **not KTC**). market.sec.or.th enforcement list **not opened directly** |
| Court case | **not found** — OR24 states "Legal Dispute: None" (FY2024) | OR24 text search for "legal dispute / litigation / lawsuit / sanction / penalt / fined" |
| BOT sanction | **not found** | same web search; BOT enforcement pages not opened |
| Insider trading / executive share sales | **not found** for executives. alphaspread page "no information on KTC insider trading" (WS). The large 2025 sales were by a shareholder (Mongkol), not by an executive, and attributed to margin calls, not to inside information | WS |
| Parent (KTB) | KTB's former chiefs jailed 18 years in the Krisda Monthian loan case (KTB, not KTC; WS: nationthailand.com/in-focus/30267545) | WS |
| No. 2 holder (Mongkol) — SEC case | **not found**; WS found only margin-call / pledge reports, no regulator action | WS (extended search) |

---

## 4. News timeline 2015–2026 (≥ 10 dated items)

"(WS)" = date and content from a web-search summary; the article page was not opened.

| # | date | event | link |
|---|---|---|---|
| 1 | 13 May 2016 | Tanyapong Thamavaranukupt appointed chairman, replacing Kittiya Todhanakasem (resigned) (WS) | https://www.spglobal.com/marketintelligence/en/news-insights/trending/rfh6ev1dppcvbcw9oeyxeq2 |
| 2 | 16 Mar 2017 | KTC returned its payment-service-provider licence (category Kor (5)) to the BOT | AR18 — https://www.ktc.co.th/sites/cs/assets/ir/resources/document/investorkits-annual-report-18-en.pdf |
| 3 | 12–13 May 2017 | Board appoints Parinya Patanaphakdee (KTB First SEVP) chairman after Poonpat Sripleng resigns; Akarat Na Ranong resigns 19 Jul 2017 | AR18 (same link) |
| 4 | 2020 | BOT cuts card interest ceiling 18% → 16% and minimum payment 10% → 5% (DD §2.5, from TRIS via the October book; not re-opened) | — (carried) |
| 5 | 7–20 Jan 2021 | Stock jumps 66.25 → 76.00 on 7 Jan (59.3 m shares) and hits 90.25 intraday on 11 Jan; Maybank Kim Eng calls the move "unusual", stock +101% in 3 months, "above fundamentals"; −8% on 20 Jan (WS) | https://www.kaohoon.com/?p=414792 |
| 6 | 10 Feb 2021 | Agreement to buy 75.05% of KTB Leasing from KTB at 7.92 baht/share (WS) | https://www.bangkokpost.com/business/2066759/ktc-to-take-75-05-stake-in-ktb-leasing |
| 7 | 21 May 2021 | KTB Leasing purchase completed (WS); 4 days later the all-time closing high 83.00 (Y) | https://www.kaohoon.com/?p=448394 |
| 8 | 29 Nov 2021 | KTB Leasing price adjusted to 7.35 baht/share; remaining 254 m paid to KTB (WS) | https://www.ktc.co.th/en/news/corporate/invest-ktbleasing |
| 9 | 20/21 Oct 2021 | Prasong Poontaneat (ex-MoF Permanent Secretary, ex-KTB chairman) becomes chairman | OR24 · https://www.marketscreener.com/insider/PRASONG-POONTANEAT-A0XBRP/ |
| 10 | early 2022 | "KTC Earns Record Profit in 2021 Despite Interest Rate Ceiling Cut" (WS) | https://kaohooninternational.com/?p=506359 |
| 11 | Aug 2023 | KTB Leasing stops new lending (DD D7, from MD&A) | — (DD) |
| 12 | 1 Jan 2024 | Pittaya Vorapanyasakul replaces Rathian Srimongkol as CEO (WS) | https://www.bangkokpost.com/business/general/2636275/krungthai-card-appoints-new-chief-executive |
| 13 | 13 May 2025 (effective 30 May) | MSCI removes KTC from the Global Standard Index (deleted, not moved to small cap); shares slump (WS) | https://www.kaohooninternational.com/markets/557629 · https://www.kaohooninternational.com/markets/557657 |
| 14 | 31 May 2025 | 16.30% of KTC shares pledged in margin accounts (SET data, WS) | https://www.kaohooninternational.com/?p=559986 |
| 15 | 23 Jun 2025 | "Krungthai Card Plunges to Floor Price amid Forced Sales" — close 29.50, −15.1% (WS; Y) | https://www.kaohooninternational.com/?p=559986 |
| 16 | 25 Jun 2025 | Big-lot trades: 90.5 m shares (THB 1,750 m) in the morning (SET, WS); KTC's own figure 129.2 m shares on 25 Jun and 243.3 m on 30 Jun (5.01% and 9.45% of capital); KTC: "Krungthai Bank still remains the number 1 shareholder" (WS) | https://www.kaohooninternational.com/markets/560190 · https://www.ktc.co.th/en/news/corporate/ktc-performance-2q2025 |
| 17 | late Jun 2025 | Krungsri Securities: drop driven by non-operating factors — shareholder liquidity / forced sales under off-market pledges; KTC and TPS say nothing changed fundamentally (WS) | https://www.kaohooninternational.com/markets/560194 |
| 18 | 25 Jul 2025 | Mongkol Prakitchaiwattana sells 195 m KTC shares (≈7%) via 9 brokers; stake 12.7% → 5.14%; pledged shares 2.3% by 16 Aug 2025 (WS) | https://www.smartkarma.com/home/daily-briefs/daily-brief-event-driven-krungthai-card-ktc-tb-buying-opportunity-after-margin-call-and-more/ |
| 19 | date not in summary (after May 2025) | KTC added to MSCI Global Small Cap index (WS) | https://www.kaohooninternational.com/markets/562893 |
| 20 | 25 Aug 2026 | KTC buys collection partner WIN Performance (DD D7) | — (DD, M3QR) |
| 21 | 21 Oct 2026 | KTC sells 5 m WIN and 25.05 m KTB Leasing shares to Krungthai Allianz Holding (KTB subsidiary); both become 50% associates; merger approved 5 Nov 2026; price not disclosed (DD D7) | DD source M3QR: https://www.ktc.co.th/upload/ir-financial-statement-mda/Q32026/04-MDA-TH-3Q26-Reviewed.pdf |
| 22 | 17 Nov 2026 | Earnings call: 2027 loans +1–2%, NPL ≤ 2% (DD) | https://www.ktc.co.th/en/news/corporate/3q26-earnings-call |
| 23 | 23 Nov 2026 | BOT keeps the card minimum payment at 8% to 31 Dec 2028 (third deferral) (DD BOT8) | https://fintechnews.sg/142224 |

Ratings: TRIS AA, "since Apr 2025" per the KTC 2025 investor-deck titles (WS); DD D6 has AA from KKPS. No rating action found in 2015–2026 beyond that.

---

## 5. What this means for a 10–20-year monthly buyer — risks with evidence

Facts, not a recommendation (R6).

| # | risk | evidence |
|---|---|---|
| R1 | **Paying a growth multiple again.** The 2021 peak was a valuation peak (PE 40×, PBV 10×, yield 1.1%) while EPS growth had already slowed to single digits; the same EPS that justified 83.00 now trades at 35.80. A monthly buyer is protected by averaging, but a future re-rating (up or down) moves the yield-on-cost of every purchase that month | §1.2, §1.3, §2 (EPS CAGR 31.8% in 2013–18 vs 4.6% in 2018–21) |
| R2 | **Shareholder overhang outside the KTB block.** The No. 2 holder had 12.94% at end-2024, much of it pledged; forced selling took the price to 24.00 in June 2025 with no change in earnings. He still held 5.64% at end-2025; a repeat (margin call, estate, or block sale) can hit the price again | OR24 p126; §4 items 14–18; Y volumes §1.1 |
| R3 | **Index flows.** MSCI Standard removal in May 2025 moved the price −8% on the effective day (110 m shares) | §4 item 13; Y |
| R4 | **Board and chair chosen by the state / KTB, short tenures.** Chairs are a serving KTB executive (2017–21) or ex-MoF / ex-KTB chairman (2021–); five chair changes 2016–2021 with "resigned" as the only reason on file | §3.2 |
| R5 | **Related-party deals decided at parent level.** KTB Leasing bought from KTB 2021 → stopped lending 2023 → half sold to another KTB subsidiary 2026 at an undisclosed price; KTB dissolved KTC's e-money service | §3.3, §4 items 6–8, 11, 21 |
| R6 | **Credit-cycle history.** 2008–2011: dividend skipped in FY2008, FY2009, FY2011 and a 1,621 m loss in 2011; the price fell 74.5% in 2008 | §1.1, §2 |
| R7 | **Business growth has stalled, not the profit line.** Receivables lower than end-2024; ROE down from 35.5% (2018) to 18.5% (2025); profit growth since 2022 from cost lines and tax | §2, DD §2.2 / Must answer 3 |
| R8 | **Regulation.** Ceiling cut 18% → 16% in 2020; minimum-payment step deferred, not cancelled | §4 items 4, 23 |
| — | **Not found** (lowers some fears): no SEC, court or BOT case against KTC or its executives; no executive share sales found; OR24 "Legal Dispute: None" | §3.5 |

### 5.1 Where this file adds to or contradicts the deep dive (DD 2026-12-14)

| # | DD says | this file finds |
|---|---|---|
| 1 | D7 "Control: Krung Thai Bank 49.29%"; enforcement search covered "KTC / KTB / third holder" | DD does not name the **No. 2 holder (Mongkol Prakitchaiwattana, 12.94% end-2024)** or his pledged shares; per DC-4 he is the holder whose forced sale made the 2025 low. No SEC case found for him either |
| 2 | §7: levels 24.50–29.50 "are where the stock traded between Oct 2025 and May 2026" | the lowest closes (24.00, 30 Jun 2025) came from forced selling and MSCI removal, not from KTC results — the low prices were a technical event (§1.1, §4) |
| 3 | D14 / §7: own PE range "14–29 in 2016–2022" (year-end) | on daily closes the peak PE was **40×** (83.00 on 25 May 2021) and PBV ≈ 10× — the de-rating was larger than year-end figures show |
| 4 | 1-page answer: "What does not hold up: cheap at the 90th percentile of its own yield" | agrees: the old low yields belonged to a 30%-EPS-growth era (2013–18) that ended by 2019 |
| 5 | DD has no management history | CEO: three in 30 years, last two internal / bank-sector; Rathian stayed on the KTC board after leaving as CEO and runs XSpring (KTB-linked) |

---
