from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import time

from .config import ERP_URL, CHROMEDRIVER_PATH

def get_attendance(username, password):
    options = webdriver.ChromeOptions()
    # options.add_argument('--headless')  # Uncomment if you want to run headless
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')

    # Use Service for Selenium 4.x
    service = Service(executable_path=CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.get(ERP_URL)
    wait = WebDriverWait(driver, 10)

    try:
        # Enter username
        user_input = wait.until(EC.presence_of_element_located((By.ID, "input-56")))
        user_input.clear()
        user_input.send_keys(username)

        # Enter password (adjust ID if needed)
        pass_input = wait.until(EC.presence_of_element_located((By.ID, "input-58")))
        pass_input.clear()
        pass_input.send_keys(password)

        # Click Sign In button
        signin_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'SIGN IN')]")))
        signin_button.click()

        # Optional: Pause for CAPTCHA manual solving
        input("⚠️ Please solve CAPTCHA if present, then press Enter to continue...")

        # Wait for dashboard or next page to load
        wait.until(EC.url_contains("dashboard"))  # or adjust depending on ERP URL after login

        # Navigate to attendance
        driver.get(f"{ERP_URL}/attendance")
        time.sleep(3)

        # TODO: Add your data extraction code here
        # Example: print(driver.page_source) or scrape elements

    finally:
        driver.quit()
