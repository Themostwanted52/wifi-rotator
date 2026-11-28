# 📡 Wi-Fi Auto-Rotator (Raycast Integration)

A Python-based tool designed to automatically rotate your Wi-Fi network name (SSID) and password on a schedule or via a hotkey, keeping your network secure. Built with a Raycast integration and a user-friendly GUI for setup.

## ✨ Features
- **Zero-Distraction:** Runs silently in the background using headless Chrome.
- **Futuristic HUD:** Displays a floating Raycast notification (`⚡ NETWORK SECURED`) upon success.
- **Auto-Generation:** Creates strong, random 14-character passwords and stealthy network names.
- **QR Code Generation:** Automatically saves a QR code of the new credentials for easy phone connection.
- **Clipboard Ready:** Copies the new password to your clipboard instantly.
- **GUI Setup:** Includes a sleek setup wizard so you don't have to edit code.

## 🛠️ Prerequisites
- Python 3.9+
- Google Chrome installed
- [Raycast](https://raycast.com/) (For Windows)

## 🚀 Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/wifi-rotator.git
   cd wifi-rotator


## ⚙️ Setup

You can configure this tool in two ways: using the graphical setup wizard (Recommended) or manually editing the config file.

### Option A: The GUI Setup Wizard (Easiest)
1. Make sure you have installed the requirements (`pip install -r requirements.txt`).
2. Double-click **`WifiManagerGUI.py`** (or run `python WifiManagerGUI.py` in your terminal).
3. Enter your Router IP, Admin Username, and Admin Password in the window.
4. *(Optional)* If you have a different router model, click the **Advanced Settings** tab to update the HTML Element IDs. 
5. Click **Save Configuration**. This will automatically generate the `config.json` file for you.

### Option B: Manual Configuration
1. Rename `config.example.json` to `config.json`.
2. Open `config.json` in Notepad.
3. Enter your Router IP, Admin Username, and Admin Password.
4. *(Optional)* Update the `element_ids` dictionary if you do not use the MTN ZLT M80 PLUS router. 
5. Save the file.


## ⌨️ Raycast Integration
1. Open Raycast -> **Extensions** -> **Script Commands**.
2. Add the directory where you saved `change_wifi.py`.
3. Search for "Change WiFi Password" in Raycast.
4. *(Optional)* Assign a hotkey (e.g., `Ctrl+Alt+W`) in Raycast settings.


## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
