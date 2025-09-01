import time

from selenium import webdriver
from selenium.webdriver.common import alert
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

driver.maximize_window()

#dropdowns
static = Select(driver.find_element(By.ID,"dropdown-class-example"))
static.select_by_index(1)
time.sleep(2)


#ALerts
driver.find_element(By.CSS_SELECTOR,"#name").send_keys('Divya')
driver.find_element(By.CSS_SELECTOR,"#alertbtn").click()
time.sleep(3)

Alerts = driver.switch_to.alert
alertstext = Alerts.text
print(alertstext)


