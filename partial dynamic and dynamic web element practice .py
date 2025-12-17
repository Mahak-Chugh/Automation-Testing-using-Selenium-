from selenium import webdriver 
from selenium.webdriver.common.by import By 
from time import sleep
#from selenium import  Chrome ChromeOption

o= webdriver.chromeoption()
o.add_experimental_options("detach",True)
driver=webdriver.Chrome(options=o)


"""
Q1 — Dynamic ID

A login button has ID like:

id="login-btn-91723"


The numbers keep changing.

Question: What XPath will you use to locate it using partial ID?

Q2 — Partial Dynamic Class

An input has class like:

class="inputField input-931 active"


You want to select this using CSS with contains.

Question:
What CSS selector will you write?

Q3 — Partial Text Match

A button displays:

“Start your free trial today!”

But text may change like “Start your free trial now”.

Question:
Write an XPath using partial text.

Q4 — Starts-with()

A search box has ID:

id="search-input-box-main"


Question:
 Write XPath using starts-with().

Q5 — Parent → Child Dynamic Handling

HTML:

<div class="product">
   <span class="title">Laptop</span>
   <button class="add-cart">Add</button>
</div>


Question:
 Write XPath to click the Add button using the product name “Laptop”.

Q6 — OR Condition for Dynamic Attributes

Button:

<button id="submit_291" class="btn_primary_abc" type="button">Submit</button>


ID and class keep changing.

Question:
 Write XPath using OR condition on ID or class.

Q7 — Following Sibling

HTML:

<div>Username</div>
<input id="input_78">


Question:
 Write XPath to locate the input field using the text “Username”.

Q8 — Dynamic Dropdown Item

A dropdown item has text like:

“Pay via Credit Card”


But sometimes it becomes:

“Pay with Credit Card”


Question:
 Write XPath using partial text + normalize-space().

Q9 — Contains + Attribute Combination

HTML:

<button class="btn btn-action-453">Continue</button>


Class suffix is dynamic.

Question:
 Write XPath using both tag + partial class.

Q10 — CSS starts-with

Class:

class="login-btn-primary-99"


Question:
 Write CSS selector with prefix match (^=).
"""

#===========================================================

#1

driver.find_element(By.XAPTH,"//*[contains(@id,'#login-btn')]")

#2

driver.find_element(By.XPATH,"//*[contains(@class,'inputField input-')]")
driver.find_element(By.CSS_SELECTOR,"input[class*='input-']")

driver.find_element(By.CSS_SELECTOR, "input[class*='input-']")


#3
driver.find_element(By.XPATH,"//*[contains(text(),'Start your free')]")

#4
driver.find_element(By.XPATH,"//*[starts-with(@id,'search-')]")

#5
driver.find_element(By.XPATH,
"//div[@class='product'][./span[contains(text(),'Laptop')]]/button"
)

# //div[@class='product'][.//span[contains(text(),'Laptop')]]//button


#6

driver.find_element(By.XPATH,"[//div(text()=username::following-sibling]")

#7

driver.find_element(By.XPATH, "//div[text()='Username']/following-sibling::input")

#8
driver.find_element(By.XPath,"//label[contains(text(),'Email Address']/following-sibling::input")
