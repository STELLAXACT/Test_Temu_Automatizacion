"""
APP AUTOMATION STEP BY STEP
NO BORRES NADA
Solo descomenta por secciones
"""

import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ======================================================
# CONFIGURACIÓN BASE (NO TOCAR)
# ======================================================

APPIUM_URL = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"   # cambia SOLO si adb devices muestra otro
WAIT_TIME = 15


def create_driver(open_chrome=False):
    """
    Crea conexión Appium → Emulador
    open_chrome=True → abre Chrome
    open_chrome=False → solo HOME
    """
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = DEVICE_NAME
    options.automation_name = "UiAutomator2"
    options.no_reset = True

    if open_chrome:
        options.app_package = "com.android.chrome"
        options.app_activity = "com.google.android.apps.chrome.Main"

    driver = webdriver.Remote(APPIUM_URL, options=options)
    return driver


# ======================================================
# PASO 1 — SOLO CONECTAR (YA LO PROBASTE)
# ======================================================
def step_1_connect():
    print("🟢 PASO 1: Conectando al emulador...")
    driver = create_driver()
    time.sleep(5)
    driver.quit()
    print("✅ PASO 1 OK")


# ======================================================
# PASO 2 — ABRIR CHROME
# ======================================================
def step_2_open_chrome():
    print("🟢 PASO 2: Abriendo Chrome...")
    driver = create_driver(open_chrome=True)
    time.sleep(10)
    driver.quit()
    print("✅ PASO 2 OK")


# ======================================================
# PASO 3 — ABRIR UNA WEB
# ======================================================
def step_3_open_google():
    print("🟢 PASO 3: Abriendo Google...")
    driver = create_driver(open_chrome=True)
    driver.get("https://www.google.com")
    time.sleep(10)
    driver.quit()
    print("✅ PASO 3 OK")


# ======================================================
# PASO 4 — TOCAR BOTÓN (Aceptar cookies / similar)
# ======================================================
def step_4_click_button():
    print("🟢 PASO 4: Buscando botón...")
    driver = create_driver(open_chrome=True)
    driver.get("https://www.google.com")

    wait = WebDriverWait(driver, WAIT_TIME)

    try:
        btn = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH, "//*[contains(@text,'Aceptar') or contains(@text,'Accept')]")
            )
        )
        btn.click()
        print("✅ Botón presionado")
    except:
        print("⚠️ Botón no encontrado (normal si ya aceptaste antes)")

    time.sleep(5)
    driver.quit()
    print("✅ PASO 4 OK")


# ======================================================
# PASO 5 — SCROLL (MUY IMPORTANTE)
# ======================================================
def step_5_scroll():
    print("🟢 PASO 5: Scroll...")
    driver = create_driver(open_chrome=True)
    driver.get("https://www.wikipedia.org")

    time.sleep(5)

    driver.swipe(500, 1600, 500, 600, 1000)
    print("⬇️ Scroll hecho")

    time.sleep(5)
    driver.quit()
    print("✅ PASO 5 OK")

# ======================================================
# PASO 6 — DETECTAR ELEMENTOS EN UNA WEB REAL
# ======================================================
def step_6_inspect_elements():
    print("🟢 PASO 6: Detectando elementos...")

    driver = create_driver(open_chrome=True)
    driver.get("https://temu.com/s/EAYmOi1QUaffsXe")  # puede tardar

    time.sleep(8)

    elements = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")

    print(f"🔍 Elementos encontrados: {len(elements)}\n")

    for i, el in enumerate(elements[:15]):  # solo los primeros 15
        try:
            text = el.text
            if text.strip():
                print(f"[{i}] TEXTO → {text}")
        except:
            pass

    time.sleep(5)
    driver.quit()
    print("✅ PASO 6 OK")



# ======================================================
# EJECUTOR (ACTIVA SOLO UN PASO)
# ======================================================

if __name__ == "__main__":

    # 🔴 ACTIVA SOLO UNO A LA VEZ (descomenta)
    
  step_6_inspect_elements()