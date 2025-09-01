import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR,"#autosuggest").send_keys('ba')
time.sleep(2)
countries = driver.find_elements(By.XPATH,"//ul[@id='ui-id-1']/li")
for country in countries:
    if country.text == "Bahamas":
        country.click()
        break
time.sleep(2)
