from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()

driver.get("data:text/html;charset=utf-8")
"""<!DOCTYPE html>
<html>
<head><title>CSS Revision</title></head>
<body>

    <!-- ID Selector -->
    <input id='username_input' type='text' />

    <!-- Class Selector (multiple classes) -->
    <button class='btn primary submit'>Submit</button>

    <!-- Attribute Equals Selector -->
    <a href='/login/user'>Login</a>

    <!-- Attribute Contains (*=) -->
    <img src='/images/products/car-electric-01.png' />

    <!-- Starts With (^=) -->
    <input type='text' name='user_email' />

    <!-- Ends With ($=) -->
    <img src='/assets/icons/logo.svg' />

    <!-- Tag + multiple classes -->
    <div class='container main'></div>

    <!-- Direct child (>) -->
    <ul class='menu'>
        <li class='item'>Home</li>
        <li class='item'>About</li>
    </ul>

    <!-- Descendant (space) -->
    <div class='card'>
        <span class='price'>₹999</span>
    </div>

    <!-- Adjacent siblings (+) -->
    <label>Name</label>
    <input type='text' id='userInput' />

    <!-- General siblings (~) -->
    <p class='msg1'>Note 1</p>
    <p class='msg2'>Note 2</p>
    <p class='msg3'>Note 3</p>

    <!-- nth-child -->
    <ul class='tabs'>
        <li>Tab1</li>
        <li>Tab2</li>
        <li>Tab3</li>
    </ul>

</body>
</html>
") """

sleep(1)

# =============== CSS SELECTOR REVISION ===============

# 1) ID selector
driver.find_element(By.CSS_SELECTOR, "#username_input")

# 2) Class selector (multiple classes)
driver.find_element(By.CSS_SELECTOR, ".btn.primary.submit")

# 3) Attribute equals (=)
driver.find_element(By.CSS_SELECTOR, "a[href='/login/user']")

# 4) Attribute contains (*=)
driver.find_element(By.CSS_SELECTOR, "img[src*='car-electric']")

# 5) Attribute starts-with (^=)
driver.find_element(By.CSS_SELECTOR, "input[name^='user_']")

# 6) Attribute ends-with ($=)
driver.find_element(By.CSS_SELECTOR, "img[src$='.svg']")

# 7) Tag + multiple classes
driver.find_element(By.CSS_SELECTOR, "div.container.main")

# 8) Direct child (parent > child)
driver.find_elements(By.CSS_SELECTOR, "ul.menu > li.item")

# 9) Descendant (parent child at any depth)
driver.find_element(By.CSS_SELECTOR, "div.card span.price")

# 10) Adjacent sibling (+)
driver.find_element(By.CSS_SELECTOR, "label + input")

# 11) General siblings (~)
driver.find_elements(By.CSS_SELECTOR, "p.msg1 ~ p")

# 12) nth-child
driver.find_element(By.CSS_SELECTOR, "ul.tabs li:nth-child(2)")

sleep(3)
driver.quit()
