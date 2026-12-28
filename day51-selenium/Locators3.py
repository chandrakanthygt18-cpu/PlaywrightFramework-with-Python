import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj = Service(r'C:\Drivers 1\chromedriver-win64\chromedriver-win64\chromedriver.exe')
driver = webdriver.Chrome(service=service_obj)
driver.get("https://www.facebook.com/")

# driver.find_element(By.CSS_SELECTOR,"input#_R_32ekqtmappb6amH1_").send_keys("Nayana Devika")
# driver.find_element(By.CSS_SELECTOR,"input#_R_33ekqtmappb6amH1_").send_keys("Teju@chandan1")
# tag and class
driver.find_element(By.CSS_SELECTOR,"input.x1i10hfl").send_keys("nayanadevika@gmail.com")
driver.find_element(By.CSS_SELECTOR,"[name=pass]").send_keys("Nayana@chandran1")


driver.maximize_window()
time.sleep(10)



