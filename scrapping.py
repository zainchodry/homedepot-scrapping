import requests
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
from selenium import webdriver
import time
import random
import pandas as pd




options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


driver = webdriver.Chrome(options = options)


data = {
    "title":[],
    "actual_price":[],
    "previous_price":[]
}


try:
    url = "https://www.asos.com/men/jackets-coats/cat/?cid=3606"

    print(f"Opening The HomeDopt {url}")

    driver.get(url)


    time.sleep(random.uniform(1,6))

    soup = BeautifulSoup(driver.page_source, "html.parser")


    titles = soup.select("div.pta-product-208170891-0")
    previous_prices = soup.select("span.price__B9LP")
    actual_prices = soup.select("span.saleAmount_C4AGB")


    for i in range (max(len(titles), len(previous_prices), len(actual_prices))):
        title = titles[i].get_text(strip=True) if i < len(titles) else "N/A"
        previous_price = previous_prices[i].get_text(strip = True) if i < len(previous_prices) else "N/A"
        actual_price = actual_prices[i].get_text(strip=True) if i < len(actual_prices) else "N/A"


        data["title"].append(title)
        data["previous_price"].append(previous_price)
        data["actual_price"].append(actual_price)



        print(f"Title : {title}")
        print(f"Previous-Price {previous_price}")
        print(f"Actual-Price {actual_price}")
        print("*")


    df = pd.DataFrame(data)
    df.to_csv("new.csv", index = True)
    df.to_excel("new.xlsx", index = True)
    print("Data Were Successfully Stores in Excel and CSV Files")



except Exception as e:
    print(f"An Exception Were Occured {e}")


finally:
    driver.quit()
    print("Data Will Scrap Successfully")