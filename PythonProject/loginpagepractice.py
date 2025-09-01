from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/loginpagePractise/")

driver.maximize_window()

#driver.find_element(By.LINK_TEXT,"QA Meetup with Rahul Shetty @Pune - Limited Seats! Book Now!").click()
driver.find_element(By.XPATH,"//div/a[1]").click()
# time.sleep(5)
windowsOpened = driver.window_handles
driver.switch_to.window(windowsOpened[1])
UserEmail = driver.find_element(By.LINK_TEXT,"mentor@rahulshettyacademy.com").text
print(UserEmail)
driver.switch_to.window(windowsOpened[0])
driver.find_element(By.ID,"username").send_keys(UserEmail)
time.sleep(3)
driver.quit()








