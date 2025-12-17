"""
Asks user which browser to use (chrome/firefox)

Launches the selected browser

Goes to "https://www.github.com"

Prints:

Page title

Current URL

Browser name

Closes browser properly
"""
from selenium import webdriver

Browser_choice = input("Enter the browser you want (chrome/firefox): ").lower()

if Browser_choice == "chrome":
    driver = webdriver.Chrome()
    browser_name = "Google Chrome"  # Better naming
elif Browser_choice == "firefox":
    driver = webdriver.Firefox()  # ✅ Corrected - using Firefox
    browser_name = "Mozilla Firefox"
else:
    print("Invalid browser choice! Using Chrome as default.")
    driver = webdriver.Chrome()
    browser_name = "Google Chrome"

try:
    driver.get("https://www.github.com")
    print("Page Title:", driver.title)
    print("Current URL:", driver.current_url)
    print("Browser Name:", browser_name)  # Better variable name
finally:
    driver.quit()  # ✅ Use quit() instead of close()
