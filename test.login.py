from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

def run_test(username, password, case_name):
    print(f"\n--- กำลังทดสอบเคส: {case_name} ---")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    try:
        driver.get("http://the-internet.herokuapp.com/login")
        
        # กรอกข้อมูล
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.CSS_SELECTOR, "button.radius").click()
        
        time.sleep(1)
        # ตรวจสอบข้อความแจ้งเตือน (Flash Message)
        message = driver.find_element(By.ID, "flash").text
        print(f"ผลลัพธ์ที่ได้: {message.splitlines()[0]}") # ตัดเหลือบรรทัดเดียว
        
    finally:
        driver.quit()

# 1. เคส Login Success
run_test("tomsmith", "SuperSecretPassword!", "Login Success")

# 2. เคส Password Incorrect
run_test("tomsmith", "Password!", "Login Failed - Password incorrect")

# 3. เคส Username not found
run_test("tomholland", "Password!", "Login Failed - Username not found")