import requests
import re
import time
import subprocess
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

print("🚀 Temu Email Bot - Emulador Android")

class FreeEmailAPI:
    @staticmethod
    def generate_email():
        """1secmail GRATIS."""
        try:
            emails = requests.get("https://www.1secmail.com/api/v1/?action=genRandomMailbox&count=1").json()
            return emails[0]
        except:
            return "test12345@tempmail.org"
    
    @staticmethod
    def check_email(email, api_key=None):
        """Chequea emails."""
        try:
            user, domain = email.split('@')
            msgs = requests.get(f"https://www.1secmail.com/api/v1/?action=getMessages&login={user}&domain={domain}").json()
            if msgs:
                msg_id = msgs[0]['id']
                msg = requests.get(f"https://www.1secmail.com/api/v1/?action=readMessage&login={user}&domain={domain}&id={msg_id}").json()
                return msg['textBody']
        except:
            pass
        return None

class TemuEmulatorBot:
    def __init__(self):
        self.email = FreeEmailAPI.generate_email()
        self.password = "Pass1234!"  # Contraseña fija
        self.temu_link = "https://temu.com/s/EAYmOi1QUaffsXe"
        print(f"✅ Email generado: {self.email}")
    
    def start_emulator(self):
        """Abre emulador."""
        subprocess.Popen(["emulator", "-avd", "Pixel_6_API_33"], shell=True)
        time.sleep(30)
        print("✅ Emulador listo")
    
    def setup_driver(self):
        """Appium driver."""
        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.device_name = "emulator-5554"  # Cambia si diferente
        options.automation_name = "UiAutomator2"
        options.no_reset = True
        
        # Abre Chrome primero
        options.app_package = "com.android.chrome"
        options.app_activity = "com.google.android.apps.chrome.Main"
        
        driver = webdriver.Remote("http://localhost:4723", options=options)
        return driver
    
    def install_temu_flow(self, driver):
        """1. Abre link → 2. Instala app → 3. Abre Temu."""
        wait = WebDriverWait(driver, 20)
        
        print("🔗 1. Abriendo link Temu...")
        driver.get(self.temu_link)
        
        # Click "Descargar Temu"
        try:
            download_btn = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, 
                "//*[contains(@text, 'Descargar Temu') or contains(@text, 'Download Temu') or contains(@text, 'Install')]")))
            download_btn.click()
            print("✅ 2. Click Descargar")
        except:
            print("Buscando botón...")
            download_btn = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().textContains("Temu").textContains("Install")')
            download_btn.click()
        
        time.sleep(10)
        
        # Play Store → Instalar
        try:
            install_btn = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, 
                "//*[contains(@text, 'Instalar') or contains(@text, 'Install')]")))
            install_btn.click()
            print("✅ 3. Instalando...")
            
            # Espera instalación
            time.sleep(30)
            
            # Abre app
            open_btn = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, 
                "//*[contains(@text, 'Abrir') or contains(@text, 'Open')]")))
            open_btn.click()
            print("✅ 4. App abierta!")
        except TimeoutException:
            print("⚠️ Instalación manual requerida")
    
    def temu_email_login(self, driver):
        """Login con Email en app Temu."""
        wait = WebDriverWait(driver, 20)
        
        print("📧 5. Login Email...")
        
        # Scroll/busca "Continuar con Email"
        driver.swipe(600, 1800, 600, 800, 1000)
        time.sleep(2)
        
        email_btn = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, 
            "//*[contains(@text, 'Email') or contains(@text, 'email') or contains(@content-desc, 'Email')]")))
        email_btn.click()
        print("✅ 6. Email seleccionado")
        
        # Ingresa email
        email_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 
            "com.einnovation.temu:id/et_email") or (AppiumBy.CLASS_NAME, "android.widget.EditText")))
        email_field.clear()
        email_field.send_keys(self.email)
        
        # Contraseña
        pass_field = driver.find_element(AppiumBy.CLASS_NAME, "android.widget.EditText")
        pass_field.send_keys(self.password)
        
        # Next
        next_btn = driver.find_element(AppiumBy.XPATH, "//*[contains(@text, 'Next') or contains(@text, 'Siguiente')]")
        next_btn.click()
        print("✅ 7. Credenciales enviadas")
    
    def confirm_email_link(self, driver):
        """Espera email → click confirmar."""
        print("⏳ 8. Polleando email confirmación...")
        
        start = time.time()
        while time.time() - start < 180:  # 3 min
            body = FreeEmailAPI.check_email(self.email)
            if body and "Confirmar dirección de email" in body:
                # Extrae link
                link_match = re.search(r'https?://[^\s<>"]+', body)
                if link_match:
                    confirm_link = link_match.group()
                    print(f"✅ Link confirm: {confirm_link}")
                    
                    # Abre link en Chrome app
                    driver.execute_script("mobile: launchApp", {"bundleId": "com.android.chrome"})
                    driver.get(confirm_link)
                    
                    # Click confirmar en página
                    wait = WebDriverWait(driver, 10)
                    confirm_btn = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, 
                        "//*[contains(@text, 'Confirmar') or contains(@text, 'Confirm')]")))
                    confirm_btn.click()
                    print("🎉 9. EMAIL CONFIRMADO!")
                    return True
            
            time.sleep(10)
            print(".", end="")
        
        print("\n❌ No email confirm")
        return False
    
    def run_complete(self):
        """Flujo TOTAL."""
        print("🎬 Iniciando...")
        
        # driver = self.setup_driver()
        # self.install_temu_flow(driver)
        # self.temu_email_login(driver)
        # self.confirm_email_link(driver)
        
        # TODO: Descomenta cuando tengas Appium corriendo
        
        print("✅ CÓDIGO LISTO - Corre Appium + emulador primero!")
        return True

# 🚀
if __name__ == "__main__":
    bot = TemuEmulatorBot()
    bot.run_complete()