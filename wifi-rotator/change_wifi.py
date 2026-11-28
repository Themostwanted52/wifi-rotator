#!/usr/bin/env python3
# @raycast.schemaVersion 1
# @raycast.title Change WiFi Password
# @raycast.mode silent
# @raycast.icon 🔐
# @raycast.packageName Network Tools

import json
import os
import sys
import time
import datetime
import string
import secrets
import qrcode
import pyperclip
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

# --- FIND CONFIG FILE ---
# This looks for config.json in the same folder as the script
script_dir = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(script_dir, "config.json")

if not os.path.exists(CONFIG_FILE):
    print("⚠️ Error: config.json not found. Run the GUI setup first.")
    sys.exit(1)

with open(CONFIG_FILE, "r") as f:
    config = json.load(f)

# Extract configs
ROUTER_URL = config.get("router_url", "http://192.168.0.1")
USERNAME = config.get("username", "admin")
PASSWORD = config.get("password", "admin")
WIFI_URL = config.get("wifi_settings_url", ROUTER_URL + "/#wifi_main")

IDS = config.get("element_ids", {})
LOGIN_USER_ID = IDS.get("login_user", "username")
LOGIN_PWD_ID = IDS.get("login_pwd", "password")
LOGIN_BTN_ID = IDS.get("login_btn", "btnLogin")
SSID_ID = IDS.get("ssid", "ssid")
WIFI_PWD_HIDDEN_ID = IDS.get("wifi_pwd_hidden", "pwdWPAKey")
WIFI_PWD_VISIBLE_ID = IDS.get("wifi_pwd_visible", "txtWPAKey")
APPLY_BTN_ID = IDS.get("apply_btn", "applyForm")
CONFIRM_BTN_ID = IDS.get("confirm_btn", "yesbtn")

# --- PATHS ---
BASE_DIR = script_dir
QR_DIR = os.path.join(BASE_DIR, "WIFI-QR-CODE")
LOG_DIR = os.path.join(BASE_DIR, "WIFI-PASSWORD-LOG")

if not os.path.exists(QR_DIR): os.makedirs(QR_DIR)
if not os.path.exists(LOG_DIR): os.makedirs(LOG_DIR)

LOG_FILE = os.path.join(LOG_DIR, "wifi_password_log.txt")
QR_FILE = os.path.join(QR_DIR, "wifi_qr_code.png")

def generate_strong_password(length=14):
    chars = string.ascii_letters + string.digits
    return ''.join(secrets.choice(chars) for _ in range(length))

def generate_random_ssid():
    prefixes = ["Home_Network", "Office_WiFi", "Guest_Net", "Apartment_5G", "TP-Link", "Linksys", "Netgear", "Private_WiFi", "Smart_Home"]
    chars = string.ascii_uppercase + string.digits
    return f"{secrets.choice(prefixes)}_{''.join(secrets.choice(chars) for _ in range(4))}"

NEW_WIFI_PASSWORD = generate_strong_password(14)
NEW_WIFI_SSID = generate_random_ssid()
time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# --- SELENIUM SETUP ---
options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

try:
    driver = webdriver.Chrome(options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    wait = WebDriverWait(driver, 15)
    
    # --- LOGIN ---
    driver.get(ROUTER_URL)
    login_btn = wait.until(EC.presence_of_element_located((By.ID, LOGIN_BTN_ID)))
    
    inputs = driver.find_elements(By.TAG_NAME, "input")
    text_inputs = [i for i in inputs if i.get_attribute("type") == "text"]
    pwd_inputs = [i for i in inputs if i.get_attribute("type") == "password"]

    if text_inputs: text_inputs[0].send_keys(USERNAME)
    if pwd_inputs: pwd_inputs[0].send_keys(PASSWORD)

    login_btn.click()
    
    wait.until(EC.presence_of_element_located((By.ID, SSID_ID)))
    time.sleep(2)

    # --- CHANGE SSID AND PASSWORD ---
    js_script = f"""
        var newSsid = arguments[0];
        var newPass = arguments[1];
        
        var ssidField = document.getElementById('{SSID_ID}');
        if(ssidField) {{
            ssidField.value = newSsid;
            ssidField.dispatchEvent(new Event('input', {{bubbles: true}}));
            ssidField.dispatchEvent(new Event('change', {{bubbles: true}}));
        }}
        var hidden = document.getElementById('{WIFI_PWD_HIDDEN_ID}');
        if(hidden) {{
            hidden.value = newPass;
            hidden.dispatchEvent(new Event('input', {{bubbles: true}}));
            hidden.dispatchEvent(new Event('change', {{bubbles: true}}));
        }}
        var visible = document.getElementById('{WIFI_PWD_VISIBLE_ID}');
        if(visible) {{
            visible.value = newPass;
            visible.dispatchEvent(new Event('input', {{bubbles: true}}));
            visible.dispatchEvent(new Event('change', {{bubbles: true}}));
        }}
    """
    driver.execute_script(js_script, NEW_WIFI_SSID, NEW_WIFI_PASSWORD)
    
    apply_btn = wait.until(EC.presence_of_element_located((By.ID, APPLY_BTN_ID)))
    driver.execute_script("arguments[0].click();", apply_btn)
    
    try:
        yes_btn = wait.until(EC.element_to_be_clickable((By.ID, CONFIRM_BTN_ID)))
        driver.execute_script("arguments[0].click();", yes_btn)
    except Exception:
        pass
    
    time.sleep(8)

    # --- SAVE LOG AND QR ---
    with open(LOG_FILE, "a") as file:
        file.write(f"Date: {time_str} | Network: {NEW_WIFI_SSID:<25} | Password: {NEW_WIFI_PASSWORD}\n")
        
    wifi_string = f"WIFI:T:WPA;S:{NEW_WIFI_SSID};P:{NEW_WIFI_PASSWORD};;"
    qr = qrcode.make(wifi_string)
    try:
        qr.save(QR_FILE)
    except Exception:
        qr.save(os.path.join(QR_DIR, f"wifi_qr_{int(time.time())}.png"))

    try:
        pyperclip.copy(NEW_WIFI_PASSWORD)
    except Exception:
        pass

    print("⚡ NETWORK SECURED // CREDENTIALS ROTATED")
    sys.exit(0)

except Exception as e:
    print("⚠️ SYSTEM FAULT // UPLINK REJECTED")
    with open(os.path.join(LOG_DIR, "error_log.txt"), "a") as err_file:
        err_file.write(f"Date: {time_str} | Error: {e}\n")
    sys.exit(1)
finally:
    try: driver.quit()
    except: pass