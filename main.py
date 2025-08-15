from selenium import webdriver
from selenium.webdriver.common.by import By

# Keep Chrome browser open after program finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)


driver = webdriver.Chrome(options= chrome_options)
driver.get("https://www.python.org")


dates = driver.find_elements(By.CSS_SELECTOR, value = ".event-widget .shrubbery time")
dates_list = [date.text for date in dates]

events = driver.find_elements(By.CSS_SELECTOR, value = '.event-widget .shrubbery .menu li a')
events_list = [event.text for event in events]

event_dict = dict()
for i in range(len(dates)):
    new_el = {i: {'time': dates_list[i], 'name': events_list[i]}}
    event_dict.update(new_el)
print(event_dict)


# captcha = driver.find_element(By.CLASS_NAME, 'a-button-text')
# captcha.click()
#
# price_dollar = driver.find_element(By.CLASS_NAME, 'a-price-whole').text
# price_cents = driver.find_element(By.CLASS_NAME, 'a-price-fraction').text
# print(f"The price is {price_dollar}.{price_cents}")




# driver.close() # closes the active tab
driver.quit() # closes the entire browser (all tabs) -> preferred the close everything



