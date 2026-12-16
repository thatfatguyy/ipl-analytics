# IPL Analytics: 2008-2025

End-to-end data analytics project on the Indian Premier League, from raw ball-by-ball data to player and season insights, a simple match-outcome model and a Power BI dashboard.

## Objectives
- Build clean per-player, per-match batting and bowling tables
- Track how scoring and player performance changed across seasons
- Identify top performers, consistency leaders and phase-wise trends
- Test whether pre-match factors (toss, venue, teams) predict winners
- Present the results in an interactive Power BI dashboard

## Dataset
"IPL Complete Dataset (2008-2025)" from Kaggle: `matches.csv` (match-level info) and `deliveries.csv` (every ball bowled). The data is not included in this repo. Download it from Kaggle and place both files in `data/raw/`.

## Project structure
```
ipl-analytics/
├── data/
│   ├── raw/            # Kaggle CSVs (not tracked)
│   └── processed/      # generated tables
├── src/
│   ├── 01_clean.py     # cleaning + player-match tables
│   ├── 02_analysis.py  # EDA and charts
│   └── 03_model.py     # match-outcome model
├── reports/figures/    # generated charts
├── dashboard/
│   ├── measures.md        # Power BI DAX measures
│   ├── page_layout.md     # page-by-page visual layout
├── requirements.txt
└── README.md
```

## Pipeline
| Step | Script | What it does |
|------|--------|--------------|
| 1 | `src/01_clean.py` | Standardises team names, derives season from date, builds per-match batting/bowling tables and Power BI dimension tables |
| 2 | `src/02_analysis.py` | EDA, scoring trend, Orange/Purple Cap winners, phase analysis, toss impact, charts |
| 3 | `src/03_model.py` | Random Forest match-outcome prediction with a time-based train/test split |

## How to run
```bash
pip install -r requirements.txt
python src/01_clean.py
python src/02_analysis.py
python src/03_model.py
```
Column names can differ slightly between dataset versions; check `df.columns` if a script fails.

## Power BI dashboard
The dashboard is built on the tables in `data/processed/`. Its DAX measures are in `dashboard/measures.md`.

| Page | What it shows |
|------|---------------|
| Overview | Matches, runs, scoring trend, toss impact |
| Batting | Top scorers, average vs strike rate, boundaries |
| Bowling | Wicket-takers, economy, phase-wise run rate |
| Player Profile | Season-by-season and match-by-match view for any player |
| Venues & Teams | Venue usage, team-season matrix, award winners |

**Model:** star schema with `matches`, `batting`, `bowling`, `deliveries` fact tables and `dim_season`, `dim_player` dimensions.

Note: `Run Rate` counts every delivery, including wides and no-balls, so it is a close approximation of the official figure.

## Key findings
_Add after running: scoring trend, toss-win percentage, top scorers, model accuracy vs baseline._

## Tech stack
Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Power BI

## Author
Uday Kumar Ray: [GitHub](https://github.com/thatfatguyy) | [LinkedIn](https://linkedin.com/in/uday-kumar-1860743aa)
