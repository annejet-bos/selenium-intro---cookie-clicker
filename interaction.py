from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# Keep Chrome browser open after program finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)


driver = webdriver.Chrome(options= chrome_options)
driver.get("https://en.wikipedia.org/wiki/Main_Page")
driver.maximize_window()

no_articles = driver.find_element(By.XPATH, '//*[@id="articlecount"]/ul/li[2]/a[1]')
# no_articles.click()
# print(no_articles.text)

# all_portals = driver.find_element(By.LINK_TEXT, value = 'Content portals')
# all_portals.click()

# Typing something in search bar
search = driver.find_element(By.NAME, 'search')
search.send_keys('Python', Keys.ENTER)




# driver.quit()

