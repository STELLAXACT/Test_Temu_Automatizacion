import requests
import time
import re
import random
import os
import subprocess
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException

print("🔧 FIXEANDO Chrome...")

class TemuBotFixed:
    def __init__(self):
        self.email = f"test{random.randint(100000,999999)}@guerrillamail.com"
        self.temu_url = "https://temu.com/s/EAYmOi1QUaffsXe"
        print(f"✅ Email listo: {self.email}")
    
    def find_chrome(self):
        """Encuentra Chrome en Windows."""
        possible_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe",
            "chrome.exe"
        ]
        
        for path in possible_paths:
            expanded = os.path.expandvars(path)
            if os.path.exists(expanded):
                print(f"✅ Chrome encontrado: {expanded}")
                return expanded
        return None
    
    def setup_driver(self):
        """Driver con todos los fixes."""
        chrome_path = self.find_chrome()
        
        options = Options()
        options.add_argument("--user-agent=Mozilla/5.0 (Linux; Android 10; Pixel 2) AppleWebKit/537.36")
        options.add_experimental_option("mobileEmulation", {"deviceName": "Pixel 2"})
        options.add_argument("--window-size=412,732")
        # options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Si encuentra Chrome instalado
        if chrome_path:
            options.binary_location = chrome_path
        
        # Driver auto
        service = Service(ChromeDriverManager().install())
        
        try:
            driver = webdriver.Chrome(service=service, options=options)
            driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            return driver
        except WebDriverException as e:
            print(f"❌ Chrome error: {e}")
            print("💡 SOLUCIÓN: 1) Instala Chrome  2) Reinicia CMD")
            return None
    
    def run(self):
        driver = self.setup_driver()
        if not driver:
            return False
        
        try:
            print("🚀 1. Temu loading...")
            driver.get(self.temu_url)
            wait = WebDriverWait(driver, 20)
            
            # Aceptar cookies
            try:
                wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept') or contains(text(),'Aceptar')]"))).click()
            except:
                pass
            
            print("🔍 2. Google button...")
            # Google login
            google_btn = wait.until(EC.element_to_be_clickable((By.XPATH, 
                "//button[contains(text(), 'Google') or contains(text(), 'google')] | //*[contains(@class, 'google')]")))
            driver.execute_script("arguments[0].click();", google_btn)
            print("✅ 3. Google clicked")
            
            time.sleep(5)
            
            print("📧 4. Typing email...")
            email_field = wait.until(EC.presence_of_element_located((By.ID, "identifierId")))
            email_field.send_keys(self.email)
            driver.find_element(By.ID, "identifierNext").click()
            print("✅ 5. Email sent ✓")
            
            print("⏳ 6. Esperando 2 min para verificación...")
            time.sleep(120)  # Tiempo para código manual o auto
            
            driver.save_screenshot("FINAL_RESULT.png")
            print("📱 FINAL URL:", driver.current_url)
            print("🖼️ Mira FINAL_RESULT.png")
            return True
            
        except Exception as e:
            print(f"💥 {e}")
            try:
                driver.save_screenshot("ERROR.png")
            except:
                pass
            return False
        finally:
            input("Presiona ENTER para cerrar...")
            driver.quit()

# 🚀 EJECUTA
print("🔥 INSTALANDO DRIVER...")
bot = TemuBotFixed()
success = bot.run()
print("🎉" if success else "❌")
