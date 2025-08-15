from selenium import webdriver
from selenium.webdriver.common.by import By

# Keep Chrome browser open after program finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)


driver = webdriver.Chrome(options= chrome_options)
driver.get("https://secure-retreat-92358.herokuapp.com/")
driver.maximize_window()

FIRST_NAME = 'Annejet'
LAST_NAME = 'Bos'
EMAIL_ADDRESS = 'bosannejet@gmail.com'

first_name = driver.find_element(By.NAME, 'fName')
first_name.send_keys(FIRST_NAME)

last_name = driver.find_element(By.NAME, 'lName')
last_name.send_keys(LAST_NAME)

email = driver.find_element(By.NAME, 'email')
email.send_keys(EMAIL_ADDRESS)

sign_up = driver.find_element(By.CLASS_NAME, 'btn')
sign_up.click()