# Religion in Europe, 2036: Spain

Sociology homework "Religion in Europe, 2036" (KSE, 2026).
Author: Daria Kalinova.

## What this project is about

Question: what will religion in Spain look like in 2036 — who will believe, who will belong to a religion, and who will attend religious services?

The project has four parts:

1. **A calculation system.** Shares of people by survey wave and by birth cohort (year of birth, 10-year groups) for three indicators:
   - **believing:** believe in God (F050 = "Yes");
   - **belonging:** belong to a religious denomination (F024 = "Yes");
   - **practice:** attend religious services at least once a month (F028 = codes 1–3: "more than once a week", "once a week", "once a month").
2. **A forecast to 2036** for each indicator, given as a range rather than a single number.
3. **A self-test (back-cast).** The same system "predicts" waves that are already in the data:
   - from 1981–2008 data it forecasts 2017;
   - from 1981–1999 data it forecasts 2008 and 2017.
4. **A one-page scenario** for a general reader, my own forecast (`MY_FORECAST.md`) and an AI-use log (`AI_log.md`).

**Country:** Spain (S003 = 724). The data contain 5 waves: 1981, 1990, 1999, 2008, 2017; 8,849 respondents in total.

## Data

- **Dataset:** EVS Trend File 1981–2017, ZA7503, version 3.0.0 (2022-12-14).
- **DOI:** [10.4232/1.14021](https://doi.org/10.4232/1.14021)
- **Source:** GESIS, https://search.gesis.org/research_data/ZA7503?lang=en

I used the EVS Trend File rather than the Joint EVS/WVS 2017–2022 dataset, because the joint file contains only one wave (2017–2022), while the assignment requires at least three waves. The trend file is part of the same EVS/WVS collaboration and includes all five EVS waves for Spain.

**The `.dta` file is not included in this repository:** the GESIS terms of use do not allow the data to be redistributed.

How to download the data:
1. Register or log in on the GESIS website.
2. Open the ZA7503 page at the link above.
3. Download the Stata file `ZA7503_v3-0-0.dta`.
4. Put it in the same folder as the scripts.

## How the calculation works (in brief)

- **Missing values.** Negative codes (−1 "don't know", −2 "no answer", etc.) are treated as missing and are not included in the denominator. This matches the official GESIS script `ZA7503_v3-0-0_missing.do`.
- **Weights.** All percentages are weighted with S017.
- **Small groups.** Cohorts with fewer than 30 people in a wave are not used in the forecast and are not shown on the cohort charts.
- **The forecast has two parts:**
  - **cohort replacement:** older generations among adults are replaced by younger ones; the 2017 age structure is carried forward to 2036;
  - **within-cohort change:** the same generations become more or less religious over time.
- **Range.** The bounds of the range come from 4 scenarios, each combining:
  - one of two rates of within-cohort change: the average for 1981–2017 or the most recent one for 2008–2017;
  - one of two options for cohorts born in the 2000s and 2010s, who are not yet in the data: "like those born in the 1990s" or "the cohort trend continues".
- **The wider range** additionally accounts for sampling randomness: 500 bootstrap replications.

## How to run

You need Python 3 with the libraries in `requirements.txt`:

```
pip install -r requirements.txt
```

Run the scripts **from the folder they are in** and **strictly in this order**, because each one uses intermediate files (`.pkl`) produced by the previous one:

```
python spain_religiosity.py ZA7503_v3-0-0.dta   # 1. shares by wave and cohort, figures 1–3, Excel
python forecast.py                              # 2. forecast to 2036 and back-cast 2008→2017 (≈1 min)
python fchart.py                                # 3. 2036 forecast chart and table
python backcast.py                              # 4. back-cast 2008→2017 summary
python backcast_chart.py                        # 5. back-cast 2008→2017 chart and table
python backcast1999.py                          # 6. back-cast 1999→2008 and 2017 (≈1 min)
```

The results have been checked: re-running in a clean folder gives the same tables. The bootstrap uses a fixed random seed. Versions used: Python 3.13, pandas 3.0.5, numpy 2.5.3, matplotlib 3.11.2, openpyxl 3.1.5.

## Files in the repository

### Code

| File | What it does |
|---|---|
| `spain_religiosity.py` | Selects Spain, handles missing values, calculates the three indicators by wave, by cohort and by wave × cohort, draws figures 1–3 and saves the Excel table |
| `forecast.py` | The forecasting system: forecast to 2036 (4 scenarios + bootstrap) and back-cast 2008→2017 |
| `fchart.py` | Draws the 2036 forecast chart and saves the table of ranges |
| `backcast.py` | Compares the 2008→2017 back-cast with the actual data |
| `backcast_chart.py` | Draws the chart and saves the table for the 2008→2017 back-cast |
| `backcast1999.py` | Back-cast from 1981–1999 data: forecasts of 2008 and 2017, compared with the actual values |
| `requirements.txt` | Required Python libraries |

### Results: tables

| File | Contents |
|---|---|
| `Spain_religiosity_EVS.xlsx` | Three sheets: by wave, by birth cohort, wave × birth cohort. Weighted and unweighted percentages, number of people (N) |
| `forecast_2036.csv` | Forecast for 2036: main and wider range for the three indicators |
| `backcast_2017.csv` | Back-cast 2008→2017: forecast vs actual |
| `backcast_1999_to_2008_2017.csv` | Back-cast 1999→2008 and 2017: forecast vs actual, deviation |

### Results: charts

| File | What it shows |
|---|---|
| `fig1_spain_by_wave.png` | The three indicators by wave, 1981–2017 |
| `fig2_spain_by_cohort.png` | The three indicators by birth cohort (all waves pooled) |
| `fig3_spain_cohort_by_wave.png` | Birth cohorts in each wave, separately for each indicator |
| `fig4_spain_forecast_2036.png` | Forecast to 2036 with the main and wider range |
| `fig5_backcast_2017.png` | Self-test: forecast of 2017 from 1981–2008 data vs actual |

### Texts

| File | Contents |
|---|---|
| `SCENARIO.md` | One-page scenario for a general reader: religion in Spain in 2036 |
| `MY_FORECAST.md` | My own forecast for 2036 (5–7 lines), written after the analysis |
| `AI_log.md` | AI-use log: tool, tier and dates, prompts verbatim, what I did with the outputs, a claim checked against a source |

## Main results

| Indicator | 1981 | 2017 | 2036 forecast, main range | Wider range |
|---|---|---|---|---|
| Believe in God | 91.9% | 68.0% | 46–57% | 35–62% |
| Belong to a religion | 91.1% | 62.9% | 33–48% | 23–52% |
| Attend services ≥ once a month | 53.6% | 23.2% | 8–21% | 5–28% |

**What the self-test showed:**
- **Belief in God:** the 2017 forecast from data up to 2008 fell exactly within the range.
- **Belonging:** the forecast was too high; the actual decline was faster.
- **Church attendance:** the least reliable forecast, because after 2008 the decline turned into a slight increase.
- **Back-cast from 1999:** over a longer horizon the method overestimates religiosity. So the actual values in 2036 will most likely be closer to the lower bounds of the range.
