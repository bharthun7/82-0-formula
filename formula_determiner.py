from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
from sklearn.linear_model import LinearRegression
from time import sleep


def generate_team() -> dict:
    # We're only attempting to gather data, not optimize. So, the only constraint is
    # positions; we don't need to try and maximize stats. Thus, we can pick positions
    # in a random order and select random players for each; no need to switch or reroll
    # Click the button to spin the wheel and wait for it to finish
    spin_button = driver.find_element(
        By.XPATH, "/html/body/div[3]/main/div[3]/div/div/div[1]/div/div[2]/button"
    )
    spin_button.click()
    sleep(4)

    # Extract each div of a player and the paragraphs with their name and position(s)
    players = driver.find_elements(
        By.XPATH, "/html/body/div[3]/main/div[3]/div/div/div[1]/div/div[3]/div"
    )
    players = [player.find_elements(By.TAG_NAME, "p")[:2] for player in players]
    players = [
        (player[0].get_attribute("innerHTML"), player[1].get_attribute("innerHTML"))
        for player in players
    ]

    # placeholder return
    return dict()


# get the data by setting up a Selenium webdriver for automatic trials
driver = webdriver.Firefox()
# adblock for my sanity
driver.install_addon("ublock_origin-1.68.0.xpi")
driver.get("https://www.82-0.com")
# find and click the dismissal button on the welcome message
sleep(1)
button = driver.find_element(By.XPATH, "/html/body/div[6]/div/div[3]/button[2]")
button.click()
# find and click the HoopIQ mode button
button = driver.find_element(
    By.XPATH, "/html/body/div[3]/main/div/div/div/div/div/div[2]/div[2]/button"
)
button.click()
generate_team()
driver.quit()
