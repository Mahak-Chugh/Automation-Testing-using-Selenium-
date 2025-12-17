from selenium import webdriver
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://testpages.herokuapp.com/styled/basic-html-form-test.html")

# Your code here - find elements by NAME
username = driver.find_element(By.NAME, "username")
password = driver.find_element(By.NAME, "password")
comments = driver.find_element(By.NAME, "comments")

print("Found by NAME:", username.get_attribute("name"))
