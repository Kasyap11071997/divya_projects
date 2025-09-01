import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
print(driver.title)
driver.find_element(By.LINK_TEXT,"Shop").click()
items = driver.find_elements(By.XPATH,"//app-card-list[@class='row']/app-card/div/div/h4/a")
for item in items:
    if item == "Blackberry":
        driver.find_element(By.XPATH,"//app-card-list[@class='row']/app-card/div/div/button").click()

driver.find_element(By.XPATH,"//a[@class='nav-link btn btn-primary']").click()
time.sleep(2)