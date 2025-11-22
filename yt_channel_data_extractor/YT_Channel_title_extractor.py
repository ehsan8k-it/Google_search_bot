from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import time

chrome_driver_path = os.path.join(os.getcwd(), "chromedriver.exe")
options = webdriver.ChromeOptions()
service = Service(chrome_driver_path)
driver = webdriver.Chrome(service=service, options=options)

search_url = "@meerakbaloch7552"


def main():
    try:
        driver.get("https://www.youtube.com")
        time.sleep(10)
        # Type the YouTube channel link
        search = driver.find_element(By.XPATH, '//input[@name="search_query"]')
        search.send_keys(search_url)
        search.send_keys(Keys.RETURN)
        
        time.sleep(10)

        # find first channel and click
        first_result = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, '(//a[@id="main-link"])[1]'))
        )
        first_result.click()
        time.sleep(10)
        
        # click on more in about section
        more_button = driver.find_element(By.XPATH, "//button[contains(@aria-label, 'More about this channel')]").click()
        print("Clicked on more button")

        time.sleep(10)
        # extract channel info 
        join_date = driver.find_element(By.XPATH, "//table//tbody//tr/td[contains(., 'Joined')]").text
        subscribers = driver.find_element(By.XPATH, "//table//tbody//tr/td[contains(., 'subscribers')]").text
        total_videos = driver.find_element(By.XPATH, "//table//tbody//tr/td[contains(., 'videos')]").text
        total_views = driver.find_element(By.XPATH, "//table//tbody//tr/td[contains(., 'views')]").text

        print("Join Date:", join_date)
        print("Subscribers:", subscribers)
        print("Total Videos:", total_videos)
        print("Total Views:", total_views)
        
        file = "channel_info.xlsx"
        if os.path.exists(file):
            with open(file, "a") as f:
                f.write(f"{search_url}, {join_date}, {subscribers}, {total_videos}, {total_views}\n")
        else:
            with open(file, "w") as f:
                f.write("Channel URL, Join Date, Subscribers, Total Videos, Total Views\n")
                f.write(f"{search_url}, {join_date}, {subscribers}, {total_videos}, {total_views}\n")

        
    except Exception as e:
        print("Error:", e)

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
