"""
Start with Chrome

Go to "https://www.amazon.com"

Then go to "https://www.flipkart.com"

Go back to Amazon

Go forward to Flipkart

Refresh Flipkart page

Close browser

Verify each step by printing page titles
"""
from selenium import webdriver

driver = webdriver.Chrome()

try:
    # Step 1: Go to Amazon
    driver.get("https://www.amazon.com")
    print(f"1. Navigated to Amazon - Title: {driver.title}")
    
    # Step 2: Go to Flipkart
    driver.get("https://www.flipkart.com")
    print(f"2. Navigated to Flipkart - Title: {driver.title}")
    
    # Step 3: Go back to Amazon
    driver.back()
    print(f"3. Went BACK to Amazon - Title: {driver.title}")
    
    # Step 4: Go forward to Flipkart
    driver.forward()
    print(f"4. Went FORWARD to Flipkart - Title: {driver.title}")
    
    # Step 5: Refresh Flipkart page
    driver.refresh()
    print(f"5. REFRESHED Flipkart page - Title: {driver.title}")
    
    print("✅ All navigation steps completed successfully!")
    
finally:
    driver.quit()  # ✅ Use quit() instead of close()