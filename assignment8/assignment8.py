from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


# Task 1: Check robots.txt to Ensure Policy Compliance
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
robots_url1= "https://books.toscrape.com/robots.txt"
driver.get(robots_url1)
print(driver.page_source)

robots_url2 = " https://durhamcounty.bibliocommons.com/robots.txt"
driver.get(robots_url2)
print(driver.page_source)
# For the books to scrape site, there is no robots txt, so you can scrape freely. While second link has "disallow"meaning that you
#cant scrape freely nor can you scrape 


#Task 2: Understanding HTML and the DOM for Books to Scrape
#for the article element the specific class is article class ="product_pod"
# under h3 we have <a href, that contains the title of the book 
#under the <div class="product_price", it has the books price 
#for the star rating it's under p class="star-rating Three", while the actual stars is under i class="icon-star"
