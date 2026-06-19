import pandas as pd

teams = pd.read_csv("poisson_teams.csv")
# get the team stats by summing each player's stats
total_stats = ["PTS", "REB", "AST", "STL", "BLK"]
for stat in total_stats:
    teams[stat] = (
        teams[f"PG_{stat}"]
        + teams[f"SG_{stat}"]
        + teams[f"SF_{stat}"]
        + teams[f"PF_{stat}"]
        + teams[f"C_{stat}"]
    )
