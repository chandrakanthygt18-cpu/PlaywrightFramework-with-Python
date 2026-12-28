import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service(r'C:\Drivers 1\chromedriver-win64\chromedriver-win64\chromedriver.exe')
driver = webdriver.Chrome(service=service_obj)


#launch browser
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
driver.find_element(By.ID, "name").send_keys("Nayana Chandran")
driver.find_element(By.ID, "email").send_keys("nayanadevikakl@gmail.com")
driver.find_element(By.ID, "phone").send_keys("9014390143")
#driver.find_element(By.LINK_TEXT,"Udemy Courses").click()
driver.find_element(By.PARTIAL_LINK_TEXT,"Udemy").click()
links=driver.find_elements(By.TAG_NAME,"a")
print("count of Anchor tags",len(links))

time.sleep(20)
