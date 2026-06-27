import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Concatenating DataFrames from all three team generation methods
teams = pd.concat(
    [
        pd.read_csv("first_select_teams.csv"),
        pd.read_csv("poisson_teams.csv"),
        pd.read_csv("teams.csv"),
    ]
)
# Get the team stats by summing each player's stats
total_stats = ["PTS", "REB", "AST", "STL", "BLK"]
for stat in total_stats:
    teams[stat] = (
        teams[f"PG_{stat}"]
        + teams[f"SG_{stat}"]
        + teams[f"SF_{stat}"]
        + teams[f"PF_{stat}"]
        + teams[f"C_{stat}"]
    )

# Set up train-test split and first fit a model predicting a team's wins from its score
train, test = train_test_split(teams)
wins_model = LinearRegression()
wins_model.fit(train[["Score"]], train["Wins"])
# Display the model equation and its r squared
print(f"Wins = Score * {wins_model.coef_[0]:.3f} + {wins_model.intercept_:.3f}")
print(f"Wins Model R\u00b2: {wins_model.score(test[["Score"]],test["Wins"]):.3f}")
print()

# Now, fit a model to predict score from total stats
score_model = LinearRegression()
score_model.fit(train[total_stats], train["Score"])
# Display the model equation and its r squared
print(
    f"Score = {" + ".join([f"{coefficient:.3f} * {stat}" for coefficient, stat in zip(score_model.coef_,total_stats)])} + {score_model.intercept_:.3f}"
)
print(f"Score Model R\u00b2: {score_model.score(test[total_stats],test["Score"]):.3f}")
print()

# Lastly, fit a model predicting wins from stats and verify equality with the prior two
combined_model = LinearRegression()
combined_model.fit(train[total_stats], train["Wins"])
# Display the model equation and its r squared
print(
    f"Wins = {" + ".join([f"{coefficient:.3f} * {stat}" for coefficient, stat in zip(combined_model.coef_,total_stats)])} + {combined_model.intercept_:.3f}"
)
print(
    f"Combined Model R\u00b2: {combined_model.score(test[total_stats],test["Wins"]):.3f}"
)
