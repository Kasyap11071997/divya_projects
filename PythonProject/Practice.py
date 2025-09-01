import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(3)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

driver.find_element(By.XPATH,"//input[@type='search']").send_keys("ca")
time.sleep(2)

#clicking on every add
items = driver.find_elements(By.XPATH,"//div[@class='products']/div")
count = len(items)
assert count > 0
print(len(items))
for item in items:
    item.find_element(By.XPATH,"div/button").click()

driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

#checking the sum
time.sleep(3)
prices = driver.find_elements(By.XPATH,"//tr/td[5]/p[@class='amount']")
# print(prices)

sum = 0
for price in prices:
    # print(price)
    sum = sum + int(price.text)

print(sum)


driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys('rahulshettyacademy')
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()

#explicit wait

wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR,".promoInfo").text)



