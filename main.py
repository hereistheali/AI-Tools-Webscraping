from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import pandas as pd
import time

def web_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--verbose")
    options.add_argument('--no-sandbox')
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument("--window-size=1920, 1200")
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=options)
    return driver

base_url = "https://aitoptools.com/ai-tools/"
category = 'business-productivity'

names_list = []
descrip_list = []
tool_link_list = []
monthly_visits_list = []

def main():
  driver = web_driver()
  driver.get(base_url + category)
  i = 1
  try:
      while i != 2:
          try:
              load_more_button = driver.find_element(By.ID, 'loadMore')
              ActionChains(driver).move_to_element(load_more_button).click(load_more_button).perform()
              time.sleep(5)
          except Exception as e:
              print("No Load More btn")
              break
          i += 1

      get_names = driver.find_elements(By.XPATH, "//div[@id='ajax-content']/div[@class='col-xs-12 col-sm-6 col-md-4 loop-block']/div[1]/div[2]/div[1]/h2")
      get_descrip = driver.find_elements(By.XPATH, "//div[@class='custom-listing-content']/p")
      get_tool_link = driver.find_elements(By.XPATH, "//div[@class='custom-listing']/a")
      
      for name in get_names:
          names_list.append(name.text)
      for description in get_descrip:
          descrip_list.append(description.text)
      for link in get_tool_link:
          tool_link_list.append(link.get_attribute('href'))

      driver.quit()
      
  except Exception as e:
      print("An error occurred:", e)


XPATHS_TO_TRY = [
    "//body/div[2]/section[2]/div[1]/div[1]/div[1]/div[5]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/strong",
    "//body/div[2]/section[2]/div[1]/div[1]/div[1]/div[7]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/strong"
]

def main2():
    driver = web_driver()
    for link in tool_link_list:
        driver.get(link)
        visit_found = False
        for xpath in XPATHS_TO_TRY:
            try:
                visits = WebDriverWait(driver, 2).until(
                    EC.presence_of_element_located((By.XPATH, xpath))
                )
                monthly_visits_list.append(visits.text)
                visit_found = True
                break  
            except TimeoutException:
                continue
        if not visit_found:
            print(f"Monthly visits not found for {link}")
            monthly_visits_list.append(None)


#-------------------------------------------


main()
print("Reached to MAIN 2----------------------")
main2()
dic = {
      'Tool Name': names_list, 'Description': descrip_list, 
      'Tool Link': tool_link_list, 
      'Monthly Visits': monthly_visits_list
}
df = pd.DataFrame(dic)
print(df)


