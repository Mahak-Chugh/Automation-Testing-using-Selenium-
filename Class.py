from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://demoqa.com/text-box")

# Your code here - find elements by CLASS_NAME
full_name = driver.find_element(By.CLASS_NAME, " mr-sm-2 form-control")
all_inputs = driver.find_elements(By.CLASS_NAME, "mr-sm-2 form-control")  # Notice find_elements (plural)

