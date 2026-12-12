# Where Indian Startup Money Went: Funding Patterns 2015–2026

**Mohit Gautam** · Avaloka Engineering Intern Hackathon (Guruvai Sciences) · December 2026

## The question

Where has Indian startup money actually gone since 2015 — which sectors, cities and
stages win, how did the 2021 peak and the funding winter change the map, and what is
rising now?

## Dataset and method

- **Source:** Indian startup funding rounds, Hugging Face
  [`Akashgouda619/indian-startup-funding`](https://huggingface.co/datasets/Akashgouda619/indian-startup-funding).
- **Cleaned dataset:** 5,006 rounds announced 4 Jan 2015 – 11 Jun 2026
  (`data/indian_startup_funding.csv`). Noise columns (news URLs/excerpts, profile
  links) were dropped and city/sector/stage labels standardised, leaving 12 columns:
  round id, date, year, company, city, sector, founded year, stage, amount (USD),
  amount status, lead investor, investor count.
- **Amounts are disclosed for 4,031 of 5,006 rounds, totalling $92.11B.** Every total
  in this report uses disclosed amounts only; deal counts use all rounds.
- **Analysis:** the cleaned CSV was uploaded to [Avaloka](https://avaloka.ai) and
  interrogated with eight questions (yearly trend; sectors by money vs deals; sector
  share shift; cities; stage medians; lead investors; momentum; anomalies).
  Live analysis: <https://app.avaloka.ai/analysis?aid=55f96ffe-11d9-46d2-a046-c08b1b6774fc>
  (12 Dec 2026 session, account mohitgautam1506).
- **Verification:** every headline number was recomputed independently with pandas
  (`analysis.py`, runnable against the included CSV). The report uses the verified
  numbers; the verification table below records how Avaloka's answers compared.

## The Avaloka session (12 December 2026)

The cleaned CSV (5,006 rows × 12 columns; Avaloka classified it Finance/Venture
Capital, readiness 78/100) was uploaded to Avaloka and interrogated with eight
questions, in order: (Q1) funding and deals by year; (Q2) sectors by money vs by
deal count; (Q3) sector share shift 2020–2021 vs 2023–2025; (Q4) city
concentration; (Q5) median round by stage; (Q6) lead investors by deals and
dollars; (Q7) sector momentum 2024–2025 vs 2022–2023; (Q8) anomalies and data
gaps. Analysis: <https://app.avaloka.ai/analysis?aid=55f96ffe-11d9-46d2-a046-c08b1b6774fc>

What Avaloka found, in brief: funding peaked in 2021 ($13.22B, 666 deals) and
fell to an $8.64B winter in 2023; Consumer leads sectors by money ($20.75B) while
its funding share collapsed after the winter (about 32% → about 16%) as Retail,
Fintech, Energy Tech and Education gained; four metros hold 79.2% of disclosed
funding with Bengaluru alone at $27.28B; median rounds step up by stage (Seed
$1M to Series D $42M); angel networks lead deal counts while global funds lead
dollars; healthcare and high-tech deal counts grew while most large sectors
shrank; and four separate $1B rounds sit on top of the dataset. Every one of
those claims was then checked independently — see Verification. Where Avaloka
and the check disagree, this report uses the checked number and says why.


## Findings

### 1. The 2021 peak was not a new normal

Disclosed funding peaked in **2021 at $13.23B across 666 deals**, stayed high in
2022 ($11.81B, 637 deals), then fell into the **2023 funding winter: $8.71B**
(544 deals) — a 34% drop from the peak. 2024 recovered partly ($10.60B) before
2025 softened again to **$7.16B across just 384 deals**. The shape of the market
changed with the level: the median disclosed round rose from $3.5M (2021) and
$3.0M (2023) to **$7.0M in 2025** — fewer, larger rounds, not a return to the
2021 frenzy.

![Yearly funding](charts/yearly_funding.png)

| Year | Deals | Disclosed funding | Median round |
|---|---|---|---|
| 2015 | 303 | $7.48B | $3.1M |
| 2016 | 282 | $3.80B | $2.0M |
| 2017 | 319 | $4.19B | $3.7M |
| 2018 | 366 | $7.13B | $3.0M |
| 2019 | 397 | $8.10B | $4.2M |
| 2020 | 427 | $6.45B | $3.4M |
| **2021** | **666** | **$13.23B** | $3.5M |
| 2022 | 637 | $11.81B | $4.7M |
| 2023 | 544 | $8.71B | $3.0M |
| 2024 | 543 | $10.60B | $5.6M |
| 2025 | 384 | $7.16B | $7.0M |
| 2026* | 138 | $3.45B | $6.6M |

\*2026 coverage in this dataset ends 11 Jun 2026 — a partial year, never compared
as a full year.

### 2. Consumer took the most money; the deal-count ranking tells a different story

By disclosed funding, **Consumer leads with $20.94B over 867 deals**, ahead of
Retail ($12.61B, 535) and Fintech ($11.18B, 574). The two rankings diverge where
cheque size differs: **Energy is 5th by money ($6.18B) from only 69 deals** —
capital-intensive rounds — while Enterprise Applications is 5th by deal count
(336 deals) but outside the money top 10 ($1.50B), and Edtech's 243 deals raised
just $1.68B. Counting deals alone would badly misstate where the money sits.

![Sectors by funding](charts/sectors_amount.png)

### 3. After the winter, the sector map rebalanced

Consumer's share of disclosed funding **halved: 32.2% in 2020–2021 → 16.1% in
2023–2025**. Fintech gained share (9.2% → 12.6%, $3.35B in 2023–2025) and Retail
roughly doubled (6.4% → 12.6%, $3.34B). Energy Tech (6.1%) and Education (5.1%)
entered the 2023–2025 top eight. Post-winter capital is pickier and more
diversified — no single sector commands a third of the money any more.

![Sector share shift](charts/sector_shift.png)

### 4. Geography is still concentrated in four metros

**Bengaluru ($27.28B, 1,465 deals), Mumbai ($19.16B, 907), Gurugram ($14.60B, 636)
and Delhi ($11.90B, 673) together hold 79.2% of all disclosed funding.**
Bengaluru alone is 29.6%. The next tier — Noida ($3.58B), Pune ($3.40B),
Hyderabad ($2.55B), Jaipur ($2.13B from only 81 deals) — competes for the
remaining fifth. Note Gurugram out-raises Delhi on fewer deals: bigger cheques,
not more companies.

![Cities by funding](charts/cities_amount.png)

### 5. Stage medians step up cleanly — but half the money has no stage label

Among labelled rounds, median round size climbs exactly as theory predicts:
**Pre-Seed $0.45M → Seed $1.0M → Pre-Series A $1.5M → Series A $5.5M →
Series B $13.6M → Series C $26.5M → Series D $42.0M**. Debt is material in its
own right: 269 deals, $6.78B, median $10.0M. But the honest headline is the gap:
**"Undisclosed"-stage rounds are 1,656 deals holding $46.41B — 50.4% of all
disclosed funding.** Any stage-based claim about this ecosystem rests on the
labelled half, and this report says so wherever stage numbers appear.

![Median round by stage](charts/stage_median.png)

### 6. Who leads matters more than how many

Deal-count leadership and dollar leadership belong to different names. Angel
networks write the most cheques — **Inflection Point Ventures led 66 deals
($0.07B disclosed), Venture Catalysts 57, Indian Angel Network 38** — while a
few global funds write the biggest ones: **Tiger Global led 28 deals worth
$1.53B, Accel 27 worth $0.95B, Sequoia Capital 39 worth $0.81B**. Lead-investor
activity is fragmented by count and concentrated by dollars.

### 7. Momentum: most sectors shrank; healthcare and high tech grew

Comparing deal counts 2024–2025 vs 2022–2023, most large sectors contracted
(Enterprise Applications −51%, Retail −32%, Fintech −27%, Consumer −19%). The
exceptions: **Healthcare +56% (16 → 25 deals), High Tech +32% (41 → 54) and
Life Sciences +25% (20 → 25)**. Small bases, so treat as direction, not proof —
but the growth is in health and deep-tech-adjacent sectors, not in the
consumer/fintech complex that led the last cycle.

### 8. Anomalies worth knowing

- Four separate **$1.0B rounds** top the dataset (OYO 2018, Paytm 2019, Flipkart
  2023, Nxtra 2026) — single deals that visibly move their sector-year totals.
- **Jaipur raised $2.13B from only 81 deals** and Patna $0.63B from 12 — a few
  large rounds, not broad ecosystems; city rankings by money flatter them.
- Missingness is structured, not random: amount undisclosed for 975 rounds,
  lead investor missing for 1,004, stage undisclosed for a third of deals
  (holding half the money). Totals are floors, not exact market size.

## Verification

Every number above was recomputed from the included CSV with `analysis.py`
(pandas, all disclosed amounts). Avaloka's session answers are recorded against
that independent check below; where they differed, the pandas number is used.

| Question | Avaloka | Independent check (used here) | Verdict |
|---|---|---|---|
| Q1 yearly funding | 2021 $13.218B peak; 2022 $11.307B; 2023 $8.635B | $13.23B; $11.81B; $8.71B | Shape and peak correct; totals understated (see note 1) |
| Q2 sectors | Consumer $20.748B/867; Retail $12.221B; Fintech $10.979B/593 | $20.94B/867; $12.61B/535; $11.18B/574 | Top-3 ranking correct; taxonomy remapped below that (note 2) |
| Q3 share shift | Consumer −16.2pp; Retail +6.3pp; Fintech +3.6pp | 32.2%→16.1%; 6.4%→12.6%; 9.2%→12.6% | Correct |
| Q4 cities | Bengaluru $27.283B/1,465; top-4 79.18% of funding | $27.28B/1,465; 79.2% | Exact |
| Q5 stage medians | Seed $1M; A $5M; B $11.5M; "Undisclosed" $71.69B/3,087 | $1.0M; $5.5M; $13.6M; $46.41B/1,656 | Ladder correct; medians low; bucketing (note 3) |
| Q6 lead investors | Inflection Point 66; "LetsVenture 57"; "Accel 39" | IPV 66; Venture Catalysts 57; Sequoia Capital 39 | Counts right, several names wrong (note 4) |
| Q7 momentum | High Tech, Healthcare up; most large sectors down | Healthcare +56%, High Tech +32%, Life Sciences +25% | Direction correct, counts approximate |
| Q8 anomalies | Four $1B rounds; 63 rows missing keys; readiness 78/100 | Confirmed exactly | Correct |

Why the differences happened — each one traced to a specific cause, not guessed:

1. **A hidden filter.** Avaloka's Q1 yearly sums match, to the digit, sums over
   rows with `amount_status = 'verified'` only. That silently excluded 71
   `unchecked` rounds carrying $0.92B of disclosed amounts ($0.50B in 2022
   alone). The same filter explains its Q2/Q3 totals. Q4 city totals used all
   disclosed amounts — filtering was inconsistent across questions.
2. **Sector labels were regrouped** in Avaloka's analysis plan: Fintech gained
   19 deals, Food & Agri Tech lost 90, and groupings like "Emerging Tech"
   (273 deals) and "Enterprise Tech" (242) appear that do not exist as labels
   in the data. Below the top three, Q2 is not comparable label-for-label.
3. **"Undisclosed" stage was a bucket, not a label.** $71.69B / 3,087 deals is
   exactly every round whose stage is not Seed/Series A/B/C/D — Pre-Seed,
   Angel, Debt, Strategic and Series E–H swept in. The actual Undisclosed
   label is 1,656 deals / $46.41B. Its Series A/B/C medians also run low
   ($5M/$11.5M/$25M vs $5.5M/$13.6M/$26.5M disclosed-only).
4. **Investor names shifted against their counts** in Q6 (57 is Venture
   Catalysts, not LetsVenture; 39 is Sequoia Capital, not Accel; "AngelList
   India 26" matches no rows — 26 is Nexus Venture Partners). Counts and the
   angel-vs-global pattern were right.
5. **Narratives sometimes contradicted Avaloka's own tables** — Q2's text
   claimed Retail leads by money and deals (its table shows Consumer), and
   Q4's text top-3 shares (67.5%/70.6%) contradict its table (top-4 79.18%).
   Avaloka's built-in claim-check flagged several of these during the session,
   which is genuinely useful — but the tables, not the prose, are what to trust.


## Takeaways

1. **The map rebalanced after 2022.** Consumer's funding share halved while
   fintech and retail each rose to ~13% — post-winter capital is more
   diversified and more selective.
2. **Geography is still a four-metro game** (79.2% of disclosed funding), with
   Bengaluru alone near 30%. Founders outside the top four compete for a
   small slice — or must raise where the money is.
3. **2021 was a spike, not a baseline.** 2025 raised $7.16B with a $7.0M median
   round: fewer, larger, later cheques. Planning on 2021 conditions is planning
   on weather that has passed.
4. **Angel networks lead on count, global funds on dollars.** "Most active
   investor" lists mislead unless they say which one they mean.
5. **Half the money carries no stage label.** Stage-based ecosystem claims —
   including several in this report — describe the labelled half only.

## Limitations

- 2026 data is partial (ends 11 Jun 2026) and is never presented as a full year.
- Amounts are undisclosed for 975 of 5,006 rounds; all totals are disclosed-only
  floors. Lead investor is missing for 1,004 rounds.
- Stage is "Undisclosed" for 1,656 deals holding $46.41B (50.4% of disclosed
  funding); stage analysis covers labelled rounds only.
- Sector labels are the source dataset's taxonomy (e.g. "Consumer" vs "Retail"
  vs "Consumer Goods" are distinct labels); shares inherit that taxonomy.
- This is one dataset's view of announced rounds, not a census of Indian
  startup funding; unannounced rounds are absent by construction.
- Avaloka's own answers carry the caveats in Verification: a verified-only
  amount filter in some questions, regrouped sector labels, a bucketed
  "Undisclosed" stage, shifted investor names, and occasional
  narrative-vs-table mismatches (some caught by its claim-check warnings).
  Headline numbers here are the independently recomputed ones.

## Reproduce it

```bash
pip install pandas
python analysis.py            # prints every headline number as JSON
```

- `data/indian_startup_funding.csv` — cleaned dataset (5,006 rows)
- `charts/` — report charts, drawn from the verified numbers
- Avaloka session: <https://app.avaloka.ai/analysis?aid=55f96ffe-11d9-46d2-a046-c08b1b6774fc>
- `report.pdf` — this report as a PDF
