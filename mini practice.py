from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/text-box")

try:
    
    full_name = driver.find_element(By.ID, "userName")
    full_name.send_keys("Test User")

    email = driver.find_element(By.ID, "userEmail")  
    email.send_keys("test@example.com")

    # 3. Use CLASS_NAME locator to find the 'Submit' button and click it
    #    (Hint: The button has a class that includes 'btn-primary')
    submit_button = driver.find_element(By.CLASS_NAME, "btn-primary")
    #submit_button.click()  

    all_inputs = driver.find_elements(By.TAG_NAME, "input")
    print(f"Number of 'input' tags on the page: {len(all_inputs)}")

    time.sleep(2)  # Just to see what happens

finally:
    driver.quit()