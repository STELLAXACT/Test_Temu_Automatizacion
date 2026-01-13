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
# PASO 7 — CLICK EN "DOWNLOAD TEMU"
# ======================================================
def step_7_click_download():
    print("🟢 PASO 7: Click en Download Temu")

    driver = create_driver(open_chrome=True)
    driver.get("https://temu.com/s/EAYmOi1QUaffsXe")

    time.sleep(8)

    # Buscar el botón por texto
    download_btn = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Download")'
    )

    print("👉 Botón encontrado, haciendo click...")
    download_btn.click()

    time.sleep(10)

    driver.quit()
    print("✅ PASO 7 OK")

# ======================================================
# PASO 8 — INSTALAR O ABRIR TEMU (INTELIGENTE)
# ======================================================
def step_full_flow_temu_ultra_safe():
    print("🚀 FLUJO TEMU (ULTRA SEGURO PARA EMULADOR LENTO)")

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.automation_name = "UiAutomator2"
    options.no_reset = True
    options.app_package = "com.android.chrome"
    options.app_activity = "com.google.android.apps.chrome.Main"

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    wait = WebDriverWait(driver, 180)

    # ─────────────────────────────
    # 1️⃣ ABRIR WEB (ESPERA LARGA)
    # ─────────────────────────────
    print("🌐 Abriendo página Temu")
    driver.get("https://temu.com/s/EAYmOi1QUaffsXe")

    print("⏳ Esperando carga completa de la web...")
    time.sleep(25)  # CLAVE para emulador

    # ─────────────────────────────
    # 2️⃣ CLICK DOWNLOAD TEMU (CON REINTENTOS)
    # ─────────────────────────────
    print("⬇️ Buscando Download Temu")

    for i in range(6):
        try:
            btn = driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiSelector().textContains("Download")'
            )
            btn.click()
            print(f"✅ Download Temu clickeado (intento {i+1})")
            break
        except:
            print(f"⏳ No visible aún, esperando... ({i+1}/6)")
            driver.swipe(500, 1600, 500, 900, 800)
            time.sleep(8)
    else:
        print("❌ No se pudo clickear Download Temu")
        return

    # ─────────────────────────────
    # 3️⃣ TRANSICIÓN A PLAY STORE
    # ─────────────────────────────
    print("🔄 Transición a Play Store...")
    time.sleep(20)  # NO TOCAR NADA AQUÍ

    # ─────────────────────────────
    # 4️⃣ DECIDIR: INSTALAR / ABRIR
    # ─────────────────────────────
    print("🏪 Analizando botones de Play Store")

    action_clicked = False
    start = time.time()

    while time.time() - start < 180:
        try:
            buttons = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.Button")
        except:
            print("⚠️ Android ocupado, esperando...")
            time.sleep(10)
            continue

        for btn in buttons:
            txt = btn.text.lower()
            print(f"🔘 Botón: {btn.text}")

            if any(x in txt for x in ["install", "instalar", "update", "actualizar"]):
                print("👉 INSTALAR / ACTUALIZAR")
                btn.click()
                action_clicked = True
                break

            if any(x in txt for x in ["open", "abrir"]):
                print("👉 ABRIR APP")
                btn.click()
                action_clicked = True
                break

        if action_clicked:
            break

        print("⏳ Esperando botón Play Store...")
        time.sleep(10)

    # ─────────────────────────────
    # 5️⃣ ESPERA BLOQUEANTE DE INSTALACIÓN
    # ─────────────────────────────
    if action_clicked:
        print("📦 Esperando que Android termine instalación...")
        time.sleep(60)  # MUY IMPORTANTE
    else:
        print("⚠️ No se pudo determinar acción")

    print("🎉 FLUJO COMPLETADO (sin cerrar antes de tiempo)")
    time.sleep(10)
    driver.quit()



# ======================================================
# EJECUTOR (ACTIVA SOLO UN PASO)
# ======================================================

if __name__ == "__main__":

    # 🔴 ACTIVA SOLO UNO A LA VEZ (descomenta)
    
    step_full_flow_temu_ultra_safe()