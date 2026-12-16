# Power BI page layout

Build the dashboard from the tables in `data/processed/` and the measures in `measures.md`. Table names below assume you renamed them to `matches`, `batting`, `bowling`, `deliveries`, `dim_season` and `dim_player`.

## Global setup
- Canvas: 16:9, 1280 x 720
- Pages: 5, plus one hidden tooltip page
- Fonts: Segoe UI, titles 16 pt, axis labels 10 pt
- Colours: one dark navy background (#0B1F3A), one accent (#F5A623), neutral greys for secondary series
- Add a navigation bar on every page with a button for each page (Insert → Buttons → Navigator → Page navigator)
- Sync the season slicer across all pages (View → Sync slicers)
- Turn off cross-filtering where a visual should not respond (Format → Edit interactions)

## Page 1: Overview
| Visual | Fields | Notes |
|---|---|---|
| Card | `Matches` | Top row |
| Card | `Total Runs` | Top row |
| Card | `Sixes` | Top row |
| Card | `Toss Winner Won Match %` | Format as percentage |
| Line chart | Axis: `dim_season[season]`, Values: `Avg 1st Innings Score` | Shows the scoring trend |
| Clustered bar | Axis: `matches[winner]`, Values: `Matches` | Sort descending; this is matches won by team |
| Donut | Legend: `matches[toss_decision]`, Values: `Matches` | Bat vs field |
| Slicer | `dim_season[season]` | Between (range) style |

## Page 2: Batting
| Visual | Fields | Notes |
|---|---|---|
| Slicer | `dim_season[season]` | Synced |
| Slicer | `batting[batting_team]` | Dropdown |
| Bar chart | Axis: `batting[batter]`, Values: `Total Runs` | Filter: Top N = 10 by `Total Runs` |
| Scatter | X: `Batting Average`, Y: `Strike Rate`, Details: `batting[batter]`, Size: `Total Runs` | Visual filter: `Innings` >= 30 |
| Table | `batter`, `Innings`, `Total Runs`, `Batting Average`, `Strike Rate`, `Fifties`, `Hundreds` | Sort by `Total Runs` |
| Stacked column | Axis: `dim_season[season]`, Values: `Fours`, `Sixes` | Boundaries per season |

## Page 3: Bowling
| Visual | Fields | Notes |
|---|---|---|
| Slicer | `dim_season[season]` | Synced |
| Bar chart | Axis: `bowling[bowler]`, Values: `Wickets` | Top N = 10 |
| Scatter | X: `Bowling Average`, Y: `Economy`, Details: `bowling[bowler]`, Size: `Wickets` | Visual filter: `Overs Bowled` >= 50 |
| Column chart | Axis: `deliveries[phase]`, Values: `Run Rate` | Order: Powerplay, Middle, Death (sort by a helper column if needed) |
| Table | `bowler`, `Wickets`, `Economy`, `Bowling Average`, `Overs Bowled` | Sort by `Wickets` |

## Page 4: Player Profile
| Visual | Fields | Notes |
|---|---|---|
| Slicer | `dim_player[player]` | Single select, dropdown, with search enabled |
| Cards | `Total Runs`, `Batting Average`, `Strike Rate`, `Highest Score`, `Wickets` | One row |
| Line chart | Axis: `dim_season[season]`, Values: `Total Runs` | Career by season |
| Column chart | Axis: `batting[match_id]`, Values: `Total Runs` | Runs in each match |
| Table | `batting_team`, `Innings`, `Total Runs`, `Strike Rate` | Teams the player represented |

The slicer filters both batting and bowling through `dim_player`, so a pure batter shows blank bowling cards. Hide those cards with a visual-level filter (`Wickets` is not blank) if you want.

## Page 5: Venues and Teams
| Visual | Fields | Notes |
|---|---|---|
| Bar chart | Axis: `matches[venue]`, Values: `Matches` | Top N = 10 |
| Matrix | Rows: `matches[winner]`, Columns: `dim_season[season]`, Values: `Matches` | Use conditional formatting (background colour scale) |
| Bar chart | Axis: `matches[player_of_match]`, Values: `Matches` | Top N = 10; most player-of-the-match awards |
| Slicer | `dim_season[season]` | Synced |

## Tooltip page (hidden)
1. Add a new page, then Format → Page information → turn on **Allow use as tooltip**.
2. Set page size to Tooltip.
3. Add a card for `Total Runs` and one for `Strike Rate`, plus a small line chart of `Total Runs` by season.
4. On the batting scatter plot, set Format → Tooltips → Type: Report page, and pick this page.

## Final checks
- Every visual has a clear title and axis labels with units
- Slicers sync correctly across pages
- No visual shows "(Blank)" as a category
- Page navigation buttons work in reading view
- Export a screenshot of each page and save to `dashboard/screenshots/`:
  `01_overview.png`, `02_batting.png`, `03_bowling.png`, `04_player_profile.png`, `05_venues_teams.png`
