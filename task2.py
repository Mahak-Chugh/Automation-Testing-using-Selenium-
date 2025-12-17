"""
Launches Firefox browser

Navigates to "https://www.google.com"

Maximizes the window

Waits 2 seconds

Minimizes the window

Waits 2 seconds

Makes it full screen

Prints current window size

Closes browser
"""


from selenium import webdriver
from time import sleep
driver=webdriver.Firefox()
driver.get("https://www.google.com")
driver.maximize_window()
sleep(2)
driver.minimize_window()
sleep(2)
driver.fullscreen_window()
print(driver.get_window_size())