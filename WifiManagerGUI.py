import customtkinter as ctk
import json
import os
from tkinter import messagebox

# Set the theme
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

CONFIG_FILE = "config.json"

class WifiManagerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Wi-Fi Auto-Rotator Setup")
        self.geometry("600x750")
        self.resizable(False, False)

        # Main Title
        self.title_label = ctk.CTkLabel(self, text="Router Configuration", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=(20, 10))
        
        self.subtitle_label = ctk.CTkLabel(self, text="Enter your router details below to generate the config file.", text_color="gray")
        self.subtitle_label.pack(pady=(0, 20))

        # --- FRAME 1: LOGIN CREDENTIALS ---
        self.login_frame = ctk.CTkFrame(self)
        self.login_frame.pack(pady=10, padx=20, fill="x")

        ctk.CTkLabel(self.login_frame, text="1. Router Admin Login", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=10, pady=(10, 5))

        self.url_entry = self.create_input(self.login_frame, "Router IP / URL", "http://192.168.0.1")
        self.user_entry = self.create_input(self.login_frame, "Admin Username", "admin")
        self.pass_entry = self.create_input(self.login_frame, "Admin Password", "admin", show="*")

        # --- FRAME 2: ELEMENT IDs (For Tech-Savvy) ---
        self.id_frame = ctk.CTkFrame(self)
        self.id_frame.pack(pady=10, padx=20, fill="x")

        ctk.CTkLabel(self.id_frame, text="2. Advanced: HTML Element IDs", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=10, pady=(10, 5))
        
        self.info_label = ctk.CTkLabel(self.id_frame, text="(Leave as default if you use the MTN ZLT M80 PLUS router)", text_color="gray", font=ctk.CTkFont(size=12))
        self.info_label.pack(anchor="w", padx=10, pady=(0, 10))

        # We put the IDs in a 2-column grid to save space
        self.grid_frame = ctk.CTkFrame(self.id_frame, fg_color="transparent")
        self.grid_frame.pack(padx=10, pady=5, fill="x")

        self.id_entries = {}
        ids = [
            ("login_user", "Username Field ID"),
            ("login_pwd", "Password Field ID"),
            ("login_btn", "Login Button ID"),
            ("ssid", "Network Name (SSID) ID"),
            ("wifi_pwd_hidden", "Wi-Fi Pwd Hidden ID"),
            ("wifi_pwd_visible", "Wi-Fi Pwd Visible ID"),
            ("apply_btn", "Apply Button ID"),
            ("confirm_btn", "Confirm (Yes) Button ID")
        ]
        
        default_ids = {
            "login_user": "username", "login_pwd": "password", "login_btn": "btnLogin",
            "ssid": "ssid", "wifi_pwd_hidden": "pwdWPAKey", "wifi_pwd_visible": "txtWPAKey",
            "apply_btn": "applyForm", "confirm_btn": "yesbtn"
        }

        for i, (key, label_text) in enumerate(ids):
            row = i // 2
            col = i % 2
            
            lbl = ctk.CTkLabel(self.grid_frame, text=label_text)
            lbl.grid(row=row*2, column=col, padx=5, pady=(5,0), sticky="w")
            
            entry = ctk.CTkEntry(self.grid_frame, width=250)
            entry.insert(0, default_ids.get(key, ""))
            entry.grid(row=row*2+1, column=col, padx=5, pady=(0,10), sticky="w")
            self.id_entries[key] = entry

        # --- SAVE BUTTON ---
        self.save_btn = ctk.CTkButton(self, text="Save Configuration", font=ctk.CTkFont(size=16, weight="bold"), command=self.save_config)
        self.save_btn.pack(pady=20, ipadx=20, ipady=10)

        # Load existing config if it exists
        self.load_config()

    def create_input(self, parent, label_text, default_val, show=None):
        """Helper function to create a label and entry box"""
        ctk.CTkLabel(parent, text=label_text).pack(anchor="w", padx=10, pady=(5, 0))
        entry = ctk.CTkEntry(parent, show=show)
        entry.insert(0, default_val)
        entry.pack(anchor="w", padx=10, pady=(0, 10), fill="x")
        return entry

    def save_config(self):
        # Gather data
        config_data = {
            "router_url": self.url_entry.get().strip(),
            "username": self.user_entry.get().strip(),
            "password": self.pass_entry.get().strip(),
            "wifi_settings_url": self.url_entry.get().strip() + "/#wifi_main",
            "element_ids": {
                "login_user": self.id_entries["login_user"].get().strip(),
                "login_pwd": self.id_entries["login_pwd"].get().strip(),
                "login_btn": self.id_entries["login_btn"].get().strip(),
                "ssid": self.id_entries["ssid"].get().strip(),
                "wifi_pwd_hidden": self.id_entries["wifi_pwd_hidden"].get().strip(),
                "wifi_pwd_visible": self.id_entries["wifi_pwd_visible"].get().strip(),
                "apply_btn": self.id_entries["apply_btn"].get().strip(),
                "confirm_btn": self.id_entries["confirm_btn"].get().strip()
            }
        }

        # Save to JSON
        try:
            with open(CONFIG_FILE, "w") as f:
                json.dump(config_data, f, indent=4)
            messagebox.showinfo("Success", "Configuration saved successfully!\n\nYou can now run the Wi-Fi changer.")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save configuration:\n{str(e)}")

    def load_config(self):
        """Loads the config.json if it exists so users don't have to retype it"""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as f:
                    data = json.load(f)
                
                # Clear and insert new values
                self.url_entry.delete(0, 'end')
                self.url_entry.insert(0, data.get("router_url", "http://192.168.0.1"))
                
                self.user_entry.delete(0, 'end')
                self.user_entry.insert(0, data.get("username", "admin"))
                
                self.pass_entry.delete(0, 'end')
                self.pass_entry.insert(0, data.get("password", "admin"))

                ids = data.get("element_ids", {})
                for key, entry in self.id_entries.items():
                    if key in ids:
                        entry.delete(0, 'end')
                        entry.insert(0, ids[key])
            except:
                pass

if __name__ == "__main__":
    app = WifiManagerApp()
    app.mainloop()