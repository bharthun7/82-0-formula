from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
from sklearn.linear_model import LinearRegression
from time import sleep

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
driver.quit()
