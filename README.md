# Foreign Remittances Across Pakistan's Districts

**ECO346 Data Visualization Techniques for Economists · Assignment 4, Fall 2026**

| Name | Registration | Section | Focus district | Language |
|---|---|---|---|---|
| Abdul Muqeet | FA24-BED-004 | B | Batagram | Python |

## Contents

1. [District shares and the join](#1-district-shares-and-the-join)
2. [When quantiles break down](#2-when-quantiles-break-down)
3. [Province against district](#3-province-against-district)
4. [Focus district: Batagram](#4-focus-district-batagram)
5. [Critique and redesign](#5-critique-and-redesign)
- [Method and reproduction](#method-and-reproduction)
- [Appendix: all 126 districts](#appendix-all-126-districts)

## Key numbers

| Question | Result |
|---|---|
| Q1 · Map units receiving a value | **126** |
| Q1 · Districts with fewer than 50 households | **7** |
| Q1 · Districts with a share of exactly zero | **43** |
| Q2 · Quantile breaks (%) | **0, 0, 0.77, 3.62, 9.57, 37.68** |
| Q2 · Own classification breaks (%) | **0, 3, 7, 15, 37.68** |
| Q2 · Fisher–Jenks breaks (%) | **2.75, 8.39, 15.84, 25.89, 37.68** |
| Q3 · Khyber Pakhtunkhwa / Punjab / Sindh / Balochistan | **12.7% / 5.6% / 0.3% / 0.4%** |
| Q4 · Batagram: share, households, Fisher–Jenks class | **14.3%, 72, class 3** |

Break values for the classifications are upper class limits.

---

## 1. District shares and the join

Code: [code/Q1.py](code/Q1.py)

The survey-weighted share and household count for every district are in the
[appendix](#appendix-all-126-districts). They were joined to the district map on `dist_code`.

| Item | Value |
|---|---|
| Map units receiving a value | **126** of 133 (the other 7 are not surveyed) |
| Districts with fewer than 50 households | **7** |
| Districts with a share of exactly zero | **43** |

---

## 2. When quantiles break down

Code: [code/Q2.py](code/Q2.py)

### 2.1 Five-class quantile breaks

**Break values:** 0, 0, 0.77, 3.62, 9.57, 37.68 (%)

**What goes wrong:** the first two break values are both 0, so the first class has no width.
It holds 43 districts instead of about 25, and the second class is left with only 8.

**Why:** 43 of the 126 districts (34%) are exactly zero. That is more than one fifth of the data,
so both the minimum and the 20th percentile are 0. Tied values cannot be split between classes.

### 2.2 Two classifications

![Own classification and Fisher-Jenks maps of district remittance shares](figures/q2_district_maps.svg)

| Class | Own classification (%) | Districts | Fisher–Jenks (%) | Districts |
|---|---|---|---|---|
| 1 (lowest) | exactly 0 | 43 | 0 – 2.75 | 71 |
| 2 | >0 – 3 | 29 | >2.75 – 8.39 | 28 |
| 3 | >3 – 7 | 23 | >8.39 – 15.84 | 16 |
| 4 | >7 – 15 | 18 | >15.84 – 25.89 | 6 |
| 5 | >15 – 37.68 | 13 | >25.89 – 37.68 | 5 |

### 2.3 Defence of my classification

Fisher–Jenks minimises variation within classes, but it puts 71 districts in one colour, mixing
43 districts with no recorded recipient with 28 that have some. My classes give zero its own
colour and use round limits (3, 7, 15) that readers can remember. They show the spread through
Punjab that Fisher–Jenks flattens. The cost: my top class is wide, from 15% to 38%.

---

## 3. Province against district

Code: [code/Q3.py](code/Q3.py)

### 3.1 Weighted provincial shares

| Province | Households receiving foreign remittances |
|---|---|
| Khyber Pakhtunkhwa | **12.7%** |
| Punjab (including Islamabad) | **5.6%** |
| Sindh | **0.3%** |
| Balochistan | **0.4%** |

### 3.2 Province and district maps on one color scale

![Province map beside district map on a common color scale](figures/q3_province_vs_district.svg)

### 3.3 What the province map hides

Each province gets one colour, hiding large internal gaps. Punjab's 5.6% badly understates
Gujrat (29.1%), where more than one household in four receives money from abroad, and overstates
Nankana Sahib (0.5%). Hangu (37.7%) is about three times the Khyber Pakhtunkhwa average. The high
shares cluster in particular northern districts, not evenly across provinces.

---

## 4. Focus district: Batagram

Code: [code/Q4.py](code/Q4.py)

k = ((4 − 1) mod 126) + 1 = **4**, the fourth district in the code list (`dist_code` 104).

### 4.1 Results

| Item | Value |
|---|---|
| Share of households receiving foreign remittances | **14.3%** |
| Households in the file | **72** |
| Fisher–Jenks class (1 = lowest) | **3** |

### 4.2 Does a zero share mean no household receives money from abroad?

No. It means no *sampled* household reported it; a survey can easily miss a rare event. Batagram
is not zero: 14.3% is the weighted share, based on only 12 recipients among 72 households. The
true figure could plausibly be about 8% to 25%, so its Fisher–Jenks class and its rank are
uncertain.

---

## 5. Critique and redesign

Code: [code/Q5.py](code/Q5.py)

### 5.1 Three weaknesses of the Fisher–Jenks map

| | Weakness | Evidence |
|---|---|---|
| 1 | **Sample size and uncertainty (most serious).** All shares are coloured with equal confidence. | Samples run from 26 to 706 households. The marks flag samples under 50 but show no uncertainty. |
| 2 | **Classification.** The first class merges true zeros with positive shares. | It holds 71 of 126 districts, including all 43 zeros. |
| 3 | **Area bias.** Large districts dominate and small, populous ones nearly vanish. | Zero-share districts cover 47% of the surveyed area but are 34% of districts. |

### 5.2 Redesigned figure

![Dot plot of every district's share with 95 percent intervals](figures/q5_redesign_intervals.svg)

### 5.3 What the redesign shows and gives up

The dot plot shows every district's share with its sample size and an approximate 95% interval.
It reveals that many neighbouring ranks cannot be told apart, that Hangu's high value is
imprecise, and that a zero from 26 households (Sherani) is far weaker evidence than a zero from
261 (Karachi West). Small districts become as readable as large ones. It gives up geography:
readers cannot see the northern cluster or compare neighbours. The intervals ignore survey
clustering, so true uncertainty is probably wider.

---

## Method and reproduction

- **Data:** PSLM 2019–20, read directly from the course repository (no local copies).
- **Definition:** a household receives foreign remittances if `hh_inc_remit_for > 0`.
- **Missing values:** 19 households are left out of every share. Household counts include all
  households in the file.
- **Weights:** `hhweight`.
- **Projection:** Albers equal-area conic (standard parallels 25°N and 35°N, central meridian 70°E).
- **Intervals (Q4, Q5):** approximate 95% Wilson intervals on the Kish effective sample size. They
  ignore survey clustering, so they are probably too narrow.

```bash
pip install -r requirements.txt
python code/Q1.py   # likewise Q2.py, Q3.py, Q4.py, Q5.py
```

| Path | Contents |
|---|---|
| `code/common.py` | Data loading, classifications and map helpers shared by all scripts |
| `code/Q1.py` – `code/Q5.py` | One script per question |
| `figures/` | SVG figures for Questions 2, 3 and 5 |

---

## Appendix: all 126 districts

<details>
<summary>Show the weighted share, household count and Fisher–Jenks class for each district</summary>

| dist_code | District | Share (%) | Households | FJ class |
|---|---|---|---|---|
| 101 | Abbottabad | 11.34 | 122 | 3 |
| 102 | Bajur | 6.88 | 107 | 2 |
| 103 | Bannu | 7.83 | 95 | 2 |
| 104 | Batagram | 14.34 | 72 | 3 |
| 105 | Bunair | 25.89 | 78 | 4 |
| 106 | Charsada | 8.39 | 157 | 2 |
| 107 | Chitral | 5.87 | 79 | 2 |
| 108 | D. I. Khan | 1.93 | 145 | 1 |
| 109 | Hangu | 37.68 | 87 | 5 |
| 110 | Haripur | 14.70 | 132 | 3 |
| 111 | Karak | 5.12 | 100 | 2 |
| 112 | Khyber | 3.89 | 122 | 2 |
| 113 | Kohat | 15.41 | 91 | 3 |
| 114 | Kohistan | 3.05 | 147 | 2 |
| 115 | Kurram | 36.11 | 65 | 5 |
| 116 | Lakki Marwat | 1.80 | 73 | 1 |
| 117 | Lower Dir | 27.75 | 170 | 5 |
| 118 | Malakand | 18.82 | 82 | 4 |
| 119 | Mansehra | 5.66 | 144 | 2 |
| 120 | Mardan | 10.58 | 176 | 3 |
| 121 | Mohmand | 13.04 | 61 | 3 |
| 122 | North Waziristan | 23.79 | 74 | 4 |
| 123 | Nowshera | 14.45 | 143 | 3 |
| 124 | Orakzai | 18.61 | 52 | 4 |
| 125 | Peshawar | 9.57 | 308 | 3 |
| 126 | Shangla | 10.08 | 58 | 3 |
| 127 | South Waziristan | 6.15 | 65 | 2 |
| 128 | Swabi | 21.32 | 158 | 4 |
| 129 | Swat | 30.02 | 132 | 5 |
| 130 | Tank | 2.36 | 55 | 1 |
| 131 | Tor Garh | 5.97 | 53 | 2 |
| 132 | Upper Dir | 23.45 | 155 | 4 |
| 201 | Attock | 5.72 | 209 | 2 |
| 202 | Bahawalnagar | 0.95 | 296 | 1 |
| 203 | Bahawalpur | 3.62 | 390 | 2 |
| 204 | Bhakhar | 0.67 | 192 | 1 |
| 205 | Chakwal | 11.99 | 177 | 3 |
| 206 | Chiniot | 1.14 | 158 | 1 |
| 207 | D. G. Khan | 5.23 | 190 | 2 |
| 208 | Faisalabad | 4.16 | 597 | 2 |
| 209 | Gujranwala | 13.07 | 368 | 3 |
| 210 | Gujrat | 29.08 | 255 | 5 |
| 211 | Hafizabad | 8.26 | 153 | 2 |
| 212 | Islamabad | 7.34 | 165 | 2 |
| 213 | Jehlum | 14.02 | 158 | 3 |
| 214 | Jhang | 1.86 | 261 | 1 |
| 215 | Kasur | 0.68 | 322 | 1 |
| 216 | Khanewal | 2.99 | 267 | 2 |
| 217 | Khushab | 2.37 | 161 | 1 |
| 218 | Lahore | 2.33 | 706 | 1 |
| 219 | Layyah | 1.56 | 80 | 1 |
| 220 | Lodhran | 3.62 | 161 | 2 |
| 221 | Mandi Bahauddin | 12.84 | 142 | 3 |
| 222 | Mianwali | 3.05 | 174 | 2 |
| 223 | Multan | 3.74 | 418 | 2 |
| 224 | Muzaffar Garh | 2.75 | 384 | 1 |
| 225 | Nankana Sahib | 0.52 | 141 | 1 |
| 226 | Narowal | 9.43 | 188 | 3 |
| 227 | Okara | 3.76 | 184 | 2 |
| 228 | Pakpattan | 2.05 | 202 | 1 |
| 229 | Rahim Yar Khan | 3.46 | 299 | 2 |
| 230 | Rajanpur | 6.55 | 160 | 2 |
| 231 | Rawalpindi | 6.69 | 530 | 2 |
| 232 | Sahiwal | 5.66 | 249 | 2 |
| 233 | Sargodha | 5.17 | 336 | 2 |
| 234 | Sheikhupura | 5.70 | 316 | 2 |
| 235 | Sialkot | 15.84 | 216 | 3 |
| 236 | T.T. Singh | 11.61 | 198 | 3 |
| 237 | Vehari | 5.26 | 194 | 2 |
| 301 | Badin | 0.00 | 160 | 1 |
| 302 | Dadu | 0.00 | 104 | 1 |
| 303 | Ghotki | 0.00 | 178 | 1 |
| 304 | Hyderabad | 0.00 | 232 | 1 |
| 305 | Jacobabad | 0.00 | 122 | 1 |
| 306 | Jamshoro | 0.00 | 85 | 1 |
| 307 | Karachi Central | 0.71 | 321 | 1 |
| 308 | Karachi East | 1.23 | 281 | 1 |
| 309 | Karachi Malir | 0.00 | 153 | 1 |
| 310 | Karachi South | 0.00 | 211 | 1 |
| 311 | Karachi West | 0.00 | 261 | 1 |
| 312 | Kashmore | 2.03 | 91 | 1 |
| 313 | Khairpur | 0.95 | 232 | 1 |
| 314 | Korangi | 0.00 | 164 | 1 |
| 315 | Larkana | 0.00 | 166 | 1 |
| 316 | Matiari | 0.61 | 80 | 1 |
| 317 | Mir Pur Khas | 0.52 | 162 | 1 |
| 318 | Nowshero Feroze | 0.00 | 136 | 1 |
| 319 | Sanghar | 0.00 | 165 | 1 |
| 320 | Shahdadkot | 0.77 | 127 | 1 |
| 321 | Shaheed Banazir Abad | 0.86 | 165 | 1 |
| 322 | Shikarpur | 0.00 | 118 | 1 |
| 323 | Sujawal | 0.00 | 94 | 1 |
| 324 | Sukkur | 0.00 | 134 | 1 |
| 325 | Tando Allah Yar | 0.00 | 88 | 1 |
| 326 | Tando Muhammad Khan | 0.00 | 103 | 1 |
| 327 | Tharparkar | 0.00 | 131 | 1 |
| 328 | Thatta | 0.00 | 120 | 1 |
| 329 | Umer Kot | 0.00 | 94 | 1 |
| 401 | Awaran | 0.00 | 46 | 1 |
| 402 | Barkhan | 0.00 | 64 | 1 |
| 404 | Dera Bugti | 0.00 | 69 | 1 |
| 405 | Duki | 0.00 | 37 | 1 |
| 406 | Gwadar | 0.00 | 49 | 1 |
| 407 | Harnai | 0.00 | 55 | 1 |
| 408 | Jaffarabad | 0.00 | 79 | 1 |
| 410 | Kachhi/ Bolan | 0.00 | 64 | 1 |
| 411 | Kalat | 1.17 | 80 | 1 |
| 412 | Kech/Turbat | 0.00 | 89 | 1 |
| 413 | Kharan | 0.00 | 71 | 1 |
| 414 | Khuzdar | 0.00 | 96 | 1 |
| 415 | Kohlu | 0.00 | 44 | 1 |
| 416 | Lasbela | 0.00 | 43 | 1 |
| 417 | Loralai | 0.00 | 67 | 1 |
| 418 | Mastung | 1.46 | 62 | 1 |
| 420 | Nasirabad/ Tamboo | 0.00 | 79 | 1 |
| 421 | Nushki | 2.32 | 52 | 1 |
| 423 | Pishin | 0.65 | 130 | 1 |
| 424 | Qilla Abdullah | 0.78 | 71 | 1 |
| 425 | Qilla Saifullah | 0.00 | 62 | 1 |
| 426 | Quetta | 1.25 | 189 | 1 |
| 427 | Shaheed Sikandar Abad | 0.00 | 37 | 1 |
| 428 | Sherani | 0.00 | 26 | 1 |
| 429 | Sibbi | 0.00 | 76 | 1 |
| 430 | Sohbatpur | 0.00 | 50 | 1 |
| 431 | Washuk | 0.00 | 67 | 1 |
| 433 | Ziarat | 0.00 | 69 | 1 |

</details>
