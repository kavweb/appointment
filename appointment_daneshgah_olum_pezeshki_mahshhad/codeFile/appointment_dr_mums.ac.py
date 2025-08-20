from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

SITE_URL = input("Enter the link: \n")
DOCTOR_NAME = input("Enter the name of the doctor you want: \n")
print("Wait for openning brower ...")
def find_and_click_appointment(driver):

    try:
        element = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//a[@data-bs-toggle='modal']//span[contains(.,'{DOCTOR_NAME}')]"))
        )
        element.click()
    except Exception as e:
        print(f"Error: {e}")
        return False

options = webdriver.ChromeOptions()
driver = webdriver.Chrome(options=options)
driver.get(SITE_URL)

while(True):
    try:
        find_and_click_appointment(driver)
        button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@id='btnGetSchedule' and not(contains(@class, 'disabled')) and not(@disabled)]"))
        )
        button.click()

        break
    except:
        time.sleep(4)
        driver.get(SITE_URL)
        print(f"No appointment was found for booking")
