# Power BI DAX measures

Rename the tables in Power BI to `matches`, `batting`, `bowling`, `deliveries`, `dim_season`, `dim_player`.

## Relationships (one-to-many, single direction)
- `dim_season[season]` → `matches[season]`
- `matches[id]` → `batting[match_id]`, `bowling[match_id]`, `deliveries[match_id]`
- `dim_player[player]` → `batting[batter]`, `bowling[bowler]`

## Measures
```dax
-- Batting
Total Runs = SUM(batting[runs])
Balls Faced = SUM(batting[balls])
Innings = COUNTROWS(batting)
Dismissals = SUM(batting[dismissed])
Batting Average = DIVIDE([Total Runs], [Dismissals])
Strike Rate = DIVIDE([Total Runs], [Balls Faced]) * 100
Fours = SUM(batting[fours])
Sixes = SUM(batting[sixes])
Fifties = CALCULATE(COUNTROWS(batting), batting[runs] >= 50, batting[runs] < 100)
Hundreds = CALCULATE(COUNTROWS(batting), batting[runs] >= 100)
Highest Score = MAX(batting[runs])

-- Bowling
Wickets = SUM(bowling[wickets])
Runs Conceded = SUM(bowling[runs_conceded])
Overs Bowled = DIVIDE(SUM(bowling[legal_balls]), 6)
Economy = DIVIDE([Runs Conceded], [Overs Bowled])
Bowling Average = DIVIDE([Runs Conceded], [Wickets])

-- Match / team level
Matches = DISTINCTCOUNT(matches[id])
Toss Winner Won Match % =
DIVIDE(
    COUNTROWS(FILTER(matches, matches[toss_winner] = matches[winner])),
    COUNTROWS(FILTER(matches, NOT ISBLANK(matches[winner])))
)
Avg 1st Innings Score =
AVERAGEX(
    VALUES(deliveries[match_id]),
    CALCULATE(SUM(deliveries[total_runs]), deliveries[inning] = 1)
)
Run Rate = DIVIDE(SUM(deliveries[total_runs]), COUNTROWS(deliveries)) * 6
```

`Run Rate` counts every delivery, including wides and no-balls, so it is an approximation.
