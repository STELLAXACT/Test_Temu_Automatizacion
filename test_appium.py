from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "emulator-5554"
options.automation_name = "UiAutomator2"
options.no_reset = True

# Abrir la pantalla HOME del emulador
driver = webdriver.Remote(
    "http://127.0.0.1:4723",
    options=options
)

print("✅ Conectado al emulador")
time.sleep(5)

driver.quit()
