# Task 6

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import pandas as pd
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://top10.owasp.org/2025/")
results = []

try:
    body = driver.find_element(By.CSS_SELECTOR, 'body')
    first_risk= body.find_element(By.CSS_SELECTOR, 'a[href="A01_2025-Broken_Access_Control/"]')
    parent_div = first_risk.find_element(By.XPATH, '../..')
    threats = parent_div.find_elements(By.CSS_SELECTOR, 'a')
    for entries in threats:
        dict1= {}
        title= entries.text
        href = entries.get_attribute('href')
        dict1["LinK"]= href
        dict1["Vulnerability"]= title
        results.append(dict1)
except NoSuchElementException: 
    print("The See also section was not found.")

print(results)

dataframe1= pd.DataFrame(results)
dataframe1.to_csv('owasp_top_10.csv', index=False)


