from selenium import webdriver 
from selenium.webdriver.common.by import By 
from time import sleep
driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")

driver.find_element(By.CSS_SELECTOR,"input[id='name']").send_keys("Mahak")

driver.find_element(By.CSS_SELECTOR,"input[id='email']").send_keys("mahakchugh12@gmail.com")

sleep(2)

driver.close()


"""
CSS Practice Set – Level 1 (Beginner + Important)

Each question has an HTML snippet.
Write the correct CSS selector only (not XPath).

 Q1 — Select by ID
<input id="username_input" type="text">


Select this input using CSS.

 Q2 — Select by Class
<button class="btn primary submit">Submit</button>


Select this button using all three classes.

Q3 — Select by Attribute (equals)
<a href="/login/user">Login</a>


Select this anchor using CSS attribute equal (=).

Q4 — Attribute Contains (*=)
<img src="/images/products/car-electric-01.png">


Select this image where src contains "car-electric".

Q5 — Attribute Starts With (^=)
<input type="text" name="user_email">


Select input where the name starts with "user_".

Q6 — Attribute Ends With ($=)
<img src="/assets/icons/logo.svg">


Select the image whose src ends with .svg.

Q7 — Tag + Class Combination
<div class="container main"></div>


Select the div using both classes.

Q8 — Child Selector (>)
<ul class="menu">
    <li class="item">Home</li>
</ul>


Select the li which is a direct child of ul.menu.

 Q9 — Descendant Selector (space)
<div class="card">
    <span class="price">₹999</span>
</div>


Select the span.price inside div.card.

Q10 — Multiple Attribute Selector
<input type="text" name="email" placeholder="Enter Email">


Select this input using two attributes (type and name).
"""

#===================================================================
driver= webdriver.Chrome() 
# 1 driver.find_element(By.CSS_SELECTOR,"#username_input") 
#2 driver.find_element(By.CSS_SELECTOR,".btn.primary.submit") 
# #3 driver.find_element(By.CSS_SELECTOR,"a[href='/login/user']") 
# #4 driver.find_element(By.CSS_SELECTOR,"img[src*='car-electric']") 
# #5 driver.find_element(By.CSS_SELECTOR,"input[name^='user_']")
#  6 driver.find_element(By.CSS_SELECTOR,"img[src$='.svg']")
# 7 driver.find_element(By.CSS_SELECTOR, "div > .container > main")
# 8 driver.find_element(By.CSS_SELECTOR, "ul.menu > li.item")
#9 driver.find_element(By.CSS_SELECTOR, "div.card > span.price")
#10 