
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()

try:
    driver = webdriver.Chrome()
    driver.get("https://www.amazon.in/s?k=samsung+mobile+5g+phone&crid=3OFWOFG9GOEJA&sprefix=samsung+mobile%2Caps%2C267&ref=nb_sb_ss_mvt-t11-ranker_1_14")
    driver.maximize_window()
    sleep(2)
    driver.find_element(By.PARTIAL_LINK_TEXT, "Samsung Galaxy M06").click()
    print("test pass")
except:
    print("test fail")
finally:
    print("code runned ")