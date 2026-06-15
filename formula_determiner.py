from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
from sklearn.linear_model import LinearRegression
from time import sleep
from random import shuffle, choice


def generate_team() -> dict:
    # We're only attempting to gather data, not optimize. So, the only constraint is
    # positions; we don't need to try and maximize stats. Thus, we can pick positions
    # in a random order and select random players for each; no need to switch or reroll
    shuffle(position_order)
    for position in position_order:
        # Click the button to spin the wheel and wait for it to finish
        spin_button = driver.find_element(
            By.XPATH, "/html/body/div[2]/main/div[3]/div/div/div[1]/div/div[2]/button"
        )
        spin_button.click()
        sleep(4)

        # Extract each player's div with their name, position(s), and stats
        player_divs = driver.find_elements(
            By.XPATH, "/html/body/div[2]/main/div[3]/div/div/div[1]/div/div[3]/div"
        )

        # since they're stored in different tags, stats and name/position have to be
        # extracted separately, then combined into one tuple, casting stats to floats
        info = [player.find_elements(By.TAG_NAME, "p")[:2] for player in player_divs]
        stats = [player.find_elements(By.TAG_NAME, "span")[::2] for player in player_divs]
        players = [
            (
                details[0].get_attribute("innerHTML"),
                str(details[1].get_attribute("innerHTML")),
            )
            + tuple(float(str(stat.get_attribute("innerHTML"))) for stat in statline)
            for details, statline in zip(info, stats)
        ]

        # filter to players that can play the current position and choose one at random
        eligible_players = [player for player in players if position in player[1]]
        selection = choice(eligible_players)

        # click that player's div to select them then click the position slot to place them
        next(
            player
            for player in player_divs
            if player.find_elements(By.TAG_NAME, "p")[0].get_attribute("innerHTML")
            == selection[0]
        ).click()
        driver.find_element(By.XPATH, f"//span[text()='{position}']/..").click()
    # placeholder return
    sleep(1000)
    return dict()


# get the data by setting up a Selenium webdriver for automatic trials
driver = webdriver.Firefox()
# adblock for my sanity
driver.install_addon("ublock_origin-1.68.0.xpi")
driver.get("https://www.82-0.com")

# find and click the dismissal button on the welcome message plus cookie button
sleep(1)
driver.find_element(By.XPATH, "/html/body/div[6]/div/div[3]/button[2]").click()
driver.find_element(By.XPATH, "/html/body/div[2]/div/button[2]").click()

# find and click the classic mode button, which will make it easier to get stats
driver.find_element(
    By.XPATH, "/html/body/div[2]/main/div/div/div/div/div/div[2]/div[1]/button"
).click()
position_order = ["PG", "SG", "SF", "PF", "C"]
generate_team()
driver.quit()

#score XPath: /html/body/div[2]/main/div/div/div/div/div/div[1]/div[2]/span[3]