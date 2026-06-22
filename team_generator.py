from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options

import pandas as pd

# import numpy as np

from time import sleep
from random import shuffle, choice


def generate_team() -> dict[str, str | float | int]:
    """
    Generates a single team in the 82-0 game using a random order of positions and a
    random player for each position to ideally achieve a wide distribution of wins.
    Switching positions and rerolling not considered, as it shouldn't matter.

    :return: A dictionary containing the player selected and their stats for each
    position along with the team's total score and wins
    :rtype: dict[str,str|float|int]
    """

    # Shuffle the positions to get a random order to pick players in
    shuffle(position_order)
    result = {}
    for _ in position_order:
        # Click the button to spin the wheel and wait for it to finish
        driver.find_element(
            By.XPATH, "/html/body/div[2]/main/div[3]/div/div/div[1]/div/div[2]/button"
        ).click()
        sleep(4)

        # Extract each player's div with their name, position(s), and stats
        player_divs = driver.find_elements(
            By.XPATH, "/html/body/div[2]/main/div[3]/div/div/div[1]/div/div[3]/div"
        )

        # since they're stored in different tags, stats and name/position have to be
        # extracted separately, then combined into one tuple, casting stats to floats
        info = [player.find_elements(By.TAG_NAME, "p")[:2] for player in player_divs]
        stats = [
            player.find_elements(By.TAG_NAME, "span")[::2] for player in player_divs
        ]
        players = [
            (
                details[0].get_attribute("innerHTML"),
                str(details[1].get_attribute("innerHTML")),
            )
            + tuple(float(str(stat.get_attribute("innerHTML"))) for stat in statline)
            for details, statline in zip(info, stats)
            if " · No slot" not in str(statline[0].get_attribute("innerHTML"))
        ]

        # Since the site now filters unpickable players for you, choose the top player
        # regardless of position and find the button to place by effects
        # eligible_players = [player for player in players if position in player[1]]
        # selection = eligible_players[
        #    min(gen.poisson(lam=1.5), len(eligible_players) - 1)
        # ]
        selection = players[0]

        # click that player's div to select them then click the position slot to place them
        next(
            player
            for player in player_divs
            if player.find_elements(By.TAG_NAME, "p")[0].get_attribute("innerHTML")
            == selection[0]
        ).click()
        # driver.find_element(
        # By.XPATH,
        # f"/html/body/div[2]/main/div[3]/div/div/div[2]/div[1]/div/div/div[{position_buttons[position]}]/button",
        # ).click()
        button = choice(driver.find_elements(By.CSS_SELECTOR, ".animate-pulse")[1:])
        position = button.find_element(By.TAG_NAME, "span").get_attribute("innerHTML")
        button.click()

        # store the player and their stats in the dict to be returned
        result[f"{position}"] = selection[0]
        result[f"{position}_PTS"] = selection[2]
        result[f"{position}_REB"] = selection[3]
        result[f"{position}_AST"] = selection[4]
        result[f"{position}_STL"] = selection[5]
        result[f"{position}_BLK"] = selection[6]

    # store the team's score and wins in the dict as well at the end then return it
    score = driver.find_element(
        By.XPATH, "/html/body/div[2]/main/div/div/div/div/div/div[1]/div[2]/span[3]"
    )
    result["Score"] = float(str(score.get_attribute("innerHTML")).split(" ")[1])
    wins = driver.find_element(
        By.XPATH, "/html/body/div[2]/main/div/div/div/div/div/div[1]/p[2]"
    )
    result["Wins"] = int(str(wins.get_attribute("innerHTML")).split("<")[0])
    print(
        f"PG: {result["PG"]} SG: {result["SG"]} SF: {result["SF"]} PF: {result["PF"]} C: {result["C"]} Wins: {result["Wins"]}"
    )
    return result


# get the data by setting up a Selenium webdriver for automatic trials
options = Options()
options.add_argument("--headless")
driver = webdriver.Firefox(options=options)
# adblock for my sanity
driver.install_addon("ublock_origin-1.68.0.xpi")
driver.get("https://www.82-0.com")

# find and click the dismissal button on the welcome message plus cookie button
sleep(1)
driver.find_element(By.XPATH, "/html/body/div[5]/div/div[3]/button[1]").click()
# driver.find_element(By.XPATH, "/html/body/div[2]/div/button[2]").click()

# find and click the classic mode button, which will make it easier to get stats
driver.find_element(
    By.XPATH, "/html/body/div[2]/main/div/div/div/div/div/div[2]/div[1]/button"
).click()

# set up the position list and the list of teams to be added to
position_order = ["PG", "SG", "SF", "PF", "C"]
teams = []

# this dict is needed to prevent a bug occurring when a previously selected player
# has the same initials as a position i.e. Paul George and point guard
# position_buttons = {"PG": 2, "SG": 3, "SF": 4, "PF": 5, "C": 6}

# random number generator for generating Poisson data
# gen = np.random.default_rng()

for i in range(1000):
    print(f"Team {i+1}: ", end="")
    # generate a team, add it to the list, and click the button to play again
    teams.append(generate_team())
    driver.find_element(
        By.XPATH, "/html/body/div[2]/main/div/div/div/div/div/div[2]/button[2]"
    ).click()

driver.quit()
pd.DataFrame(teams).to_csv("first_select_teams.csv", index=False)
