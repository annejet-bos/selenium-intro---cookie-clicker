from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Keep Chrome browser open after program finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)


driver = webdriver.Chrome(options= chrome_options)
driver.get("http://ozh.github.io/cookieclicker/")
driver.maximize_window()

time.sleep(0.5)
english = driver.find_element(By.ID, 'langSelect-EN')
english.click()

time.sleep(1)
user_cookies = driver.find_element(By.CLASS_NAME, 'cc_btn_accept_all')
user_cookies.click()


def click_cookie():
    click_cookies = driver.find_element(By.ID, 'bigCookie')
    click_cookies.click()

def get_upgrades():
    # ------------------ Get a list of all products in store available ----------------------
    add_ons = driver.find_elements(By.CSS_SELECTOR, '.storeSection .enabled')
    # store_items = driver.find_elements(By.CSS_SELECTOR, '.upgradeBox .enabled')

    #upgrade list en store list in 1 dict? en dan sorten en de laatste element pakken?

    add_on_dict = dict()
    for add_on in add_ons:
        text = add_on.text.replace(",", "")
        parts = text.split("\n")
        if len(parts) >= 2:
            try:
                cost = int(parts[1])
                add_on_dict[add_on] = cost
            except ValueError:
                continue


    # ------------------ Get the most expensive product and buy it ----------------------
    try:
        max_upgrade = list(add_on_dict.keys())[-1]
        max_upgrade.click()
    except IndexError:
        pass

game_over = time.time() + 60*5
while time.time() < game_over:
    timeout = time.time() + 10
    while time.time()< timeout:
        click_cookie()
    click_cookie()
    get_upgrades()

cps = driver.find_element(By.ID, 'cookiesPerSecond')
print(f"Cookies {cps.text}")

driver.quit()

