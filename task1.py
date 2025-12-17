"""
Launches Chrome browser

Navigates to "https://www.python.org"

Prints the page title

Goes to "https://www.selenium.dev"

Goes back to Python website

Refreshes the page

Closes the browser
"""
################################################################################
from selenium import webdriver

driver=webdriver.Chrome()

driver.get("https://www.python.org")

print("Page title :" ,driver.title)

driver.get("https://www.selenium.dev")

driver.back()

driver.refresh()

driver.close()