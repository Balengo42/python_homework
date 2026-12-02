from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
import pandas as pd
import json as json
results= []
driver.get("https://books.toscrape.com/")
try:
    body = driver.find_element(By.CSS_SELECTOR, 'body')
    article = body.find_elements(By.CSS_SELECTOR, 'article[class=product_pod]')
    for name in article:
        dict1 = {}
        locate_title = name.find_element(By.CSS_SELECTOR, 'h3 a')
        title= locate_title.get_attribute('title')
        price_locate= name.find_element(By.CSS_SELECTOR, 'p[class="price_color"]')
        price_text = price_locate.text
        star_locator = name.find_element(By.CSS_SELECTOR, 'i[class="icon-star"]')
        parent_star= star_locator.find_element(By.XPATH, '..')
        stars= parent_star.get_attribute('class').split()
        dict1["Title"]= title 
        dict1["Price"]= price_text
        dict1["Rating"]=stars[-1]
        results.append(dict1)

except NoSuchElementException: 
    print("The See also section was not found.")

books_dataframe= pd.DataFrame(results)
print(books_dataframe)


# Task 4: Write out the Data 
import csv as csv 

with open('get_books.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow([books_dataframe])

with open('get_books.json', 'w', newline='') as json_file:
    json.dump(results,json_file, indent=4)