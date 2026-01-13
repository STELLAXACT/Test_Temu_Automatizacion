import time
import random
import string
import re
import requests

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# =========================
# CONFIG
# =========================
TEMU_URL = "https://temu.com/s/EAYmOi1QUaffsXe"
PASSWORD = "TemuTest@123"
WAIT_LONG = 60
WAIT_MED = 30

# =========================
# DRIVER
# =========================
def start_driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.automation_name = "UiAutomator2"
    options.no_reset = True

    return webdriver.Remote("http://127.0.0.1:4723", options=options)

# =========================
# EMAIL TEMP
# =========================
def create_temp_email():
    name = ''.join(random.choices(string.ascii_lowercase, k=10))
    return f"{name}@1secmail.com", name

def wait_for_otp(login, timeout=180):
    start = time.time()
    while time.time() - start < timeout:
        inbox = requests.get(
            "https://www.1secmail.com/api/v1/",
            params={
                "action": "getMessages",
                "login": login,
                "domain": "1secmail.com"
            }
        ).json()

        if inbox:
            msg = requests.get(
                "https://www.1secmail.com/api/v1/",
                params={
                    "action": "readMessage",
                    "login": login,
                    "domain": "1secmail.com",
                    "id": inbox[0]["id"]
                }
            ).json()

            code = re.search(r"\b\d{4,6}\b", msg["body"])
            if code:
                return code.group()

        time.sleep(5)

    raise Exception("❌ Código OTP no recibido")

# =========================
# HELPERS
# =========================
def click_text(driver, texts, timeout=WAIT_MED):
    for t in texts:
        try:
            el = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located(
                    (AppiumBy.ANDROID_UIAUTOMATOR,
                     f'new UiSelector().textContains("{t}")')
                )
            )
            el.click()
            return True
        except:
            pass
    return False

def input_first_edittext(driver, value):
    el = WebDriverWait(driver, WAIT_MED).until(
        EC.presence_of_element_located(
            (AppiumBy.CLASS_NAME, "android.widget.EditText")
        )
    )
    el.send_keys(value)

# =========================
# MAIN
# =========================
def main():
    driver = start_driver()
    wait = WebDriverWait(driver, WAIT_LONG)

    print("✅ Driver conectado")

    # Abrir Chrome
    driver.activate_app("com.android.chrome")
    time.sleep(5)
    driver.get(TEMU_URL)
    print("🌐 Temu web abierta")
    time.sleep(20)

    click_text(driver, ["Download", "Descargar"], WAIT_LONG)
    time.sleep(10)

    # Play Store
    if click_text(driver, ["Install", "Instalar"], WAIT_LONG):
        print("📦 Instalando Temu...")
        time.sleep(70)

    click_text(driver, ["Open", "Abrir"], WAIT_LONG)
    print("🚀 Temu abierta")
    time.sleep(20)

    # LOGIN
    click_text(driver, ["Sign", "Log", "Iniciar"], WAIT_LONG)
    time.sleep(5)

    click_text(driver, ["Continue with Email", "Email"], WAIT_LONG)
    time.sleep(5)

    email, login = create_temp_email()
    print(f"📧 Email: {email}")

    input_first_edittext(driver, email)
    time.sleep(2)

    click_text(driver, ["Continue", "Next"], WAIT_LONG)
    time.sleep(5)

    # PASSWORD
    input_first_edittext(driver, PASSWORD)
    time.sleep(2)

    click_text(driver, ["Continue", "Next"], WAIT_LONG)
    print("🔑 Password enviada")

    # OTP
    print("📨 Esperando OTP...")
    code = wait_for_otp(login)
    print(f"🔐 OTP: {code}")

    input_first_edittext(driver, code)
    time.sleep(5)

    print("✅ SESIÓN INICIADA CORRECTAMENTE")
    driver.quit()

# =========================
if __name__ == "__main__":
    main()
