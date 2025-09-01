import time
from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://www.automationexercise.com/login")
driver.maximize_window()
driver.find_element(By.XPATH,"//input[@data-qa = 'login-email']").send_keys("divya123@gmail.com")
driver.find_element(By.XPATH,"//input[@data-qa = 'login-password']").send_keys("kasyap1107")
driver.find_element(By.XPATH,"//button[@data-qa = 'login-button']").click()
time.sleep(2)
driver.execute_script("window.scrollBy(0,300)")

driver.find_element(By.XPATH,"//div[@class = 'panel panel-default']/div/h4/a[@href='#Women']").click()
women_categories = driver.find_elements(By.XPATH,"//div[@id = 'Women']/div/ul/li")
print(women_categories)
for women in women_categories:
    # print(women.text)
    if women.text == "SAREE":
        driver.find_element(By.XPATH,"//a[contains(text(),'Saree ')]").click()



time.sleep(5)
driver.quit()

