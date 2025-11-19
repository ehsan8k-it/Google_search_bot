from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
import os
import time
from datetime import date
import json

CHROME_DRIVER = os.path.join(os.getcwd(), "chromedriver.exe")

# Create ChromeOptions
OPTIONS = webdriver.ChromeOptions()
# OPTIONS.add_argument("--headless")  # optional

# Create Service object
service = Service(CHROME_DRIVER)

# Correct WebDriver initialization
DRIVER = webdriver.Chrome(service=service, options=OPTIONS)
seach_words =["OpenAI", "Selenium WebDriver", "Python programming", "ChatGPT", "Machine Learning"]


def main():
    try:
        DRIVER.get("https://www.google.com/")
        time.sleep(10)  
        search = DRIVER.find_element(By.NAME, "q")
        for word in seach_words:
            search.send_keys(word)
            time.sleep(15) 
            search.send_keys(Keys.RETURN)
            time.sleep(10)  # wait for results to load
            results_titles = DRIVER.find_elements(By.TAG_NAME, "h3")
            time.sleep(2)
            for title in results_titles[:5]:
                xls_file = "search_results.xlsx"
                if not os.path.exists(xls_file):
                    with open(xls_file, "w", encoding="utf-8") as f:
                        f.write("Search Term\tTitle\n")
                with open(xls_file, "a", encoding="utf-8") as f:
                    f.write(f"{word}\t{title.text}\n")

                print(title.text)
            DRIVER.back()
            time.sleep(10)  # wait for the page to go back
            search = DRIVER.find_element(By.NAME, "q")
            time.sleep(5)
            search.clear()

        input("Operation complete, press any key to Quit")

        DRIVER.quit()
        

    except Exception as e:
        print(f"Error accessing Google: {e}")
        DRIVER.quit()
        return

if __name__ == "__main__":
    main()
