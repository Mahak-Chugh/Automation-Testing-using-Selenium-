from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/")
driver.maximize_window()
driver.find_element(By.LINK_TEXT, "Downloads").click()
sleep(1)
driver.find_element(By.LINK_TEXT, "other languages exist").click()
sleep(1)
driver.find_element(By.LINK_TEXT, "Register now!").click()