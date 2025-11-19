# NOT YOUR GYM – Fake Wi-Fi Attack Simulation (Raspberry Pi Pico W)

> ⚠️ **Educational lab project only**  
> This project is designed **solely** for learning and demonstrating cybersecurity concepts in a controlled environment, with informed test users and fake credentials.  
> **Do not** deploy this against unsuspecting users or real networks.

---

## 📌 Overview

This project simulates an **Twin Wi-Fi attack** using a **Raspberry Pi Pico W** as a rogue access point.

When a device connects to the fake Wi-Fi network **`GYM-WIFI`**, it is:

1. Redirected to a captive portal that looks like a gym guest Wi-Fi login for **“NOT YOUR GYM”**
2. Asked to enter an email and password (for demo purposes only)
3. The Pico W:
   - Captures the submitted form data locally
   - Logs it to a file and to the serial console
   - Sends **anonymised metadata** about the credentials to a remote logging server on the attacker’s laptop via HTTP POST

This mimics how real attackers could:

- Set up rogue access points
- Spoof captive portals
- Capture credentials
- Exfiltrate data to a remote server  

…while keeping this project **safe** by only transmitting test data and metadata.

---

## 🧩 Features

- 🛜 **Open Wi-Fi Access Point** – Pico W acting as AP named `GYM-WIFI`
- 🌐 **DNS Hijacking** – Simple DNS server that resolves *all* domains to `192.168.4.1`
- 📱 **Captive Portal Trigger** – iOS detects it as a captive Wi-Fi network (e.g. `captive.apple.com`)
- 🧾 **Credential Capture (Fake Only)** – Email & password captured from the form
- 💾 **Local Logging** – Captured values stored in `demo_creds.log` on the Pico and printed in Thonny
- 📡 **Remote Metadata Logging (HTTP POST)** – Pico sends anonymised info (password length, character types, etc.) to a Python HTTP server running on the laptop
- 🔐 **Ethical by Design** – Intended for lab use with fake credentials and informed users

---

## 📄 License & Disclaimer

Copyright (c) 2025 Rumen Yordanov

This project is for educational and research purposes only.  
Use at your own risk. The author is not responsible for any misuse  
or unethical deployment of this code.  