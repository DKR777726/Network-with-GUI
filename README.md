# 💌 Kiddo Mail ✨

A delightful, custom PySide6 desktop email client featuring a nostalgic **Y2K retro webcore / Windows 95 pastel** aesthetic.

---

## 👥 Team Members

* **Hossam Ahmed** (ID: 2405306)
* **Youssef Ahmed** (ID: 2405336)
* **Yehia Mohamed** (ID: 2405326)

---

## 📸 Key Features

* **Retro Webcore Aesthetic**: Styled using custom Qt Style Sheets (QSS) with rounded borders, soft pastels, custom font rules (Comic Sans / MS Sans Serif), and vintage icon elements.
* **Custom Avatars & Nicknames**: Store your localized profile data (nickname and profile picture) inside a secure local database (`accounts.json`).
* **Gmail SMTP & IMAP Integration**: Securely connect to Gmail servers to send emails (SMTP via TLS) and read/delete emails (IMAP via SSL).
* **Multi-threaded Operations**: Prevents GUI freezing by utilizing background threads (`FetchMailsThread`, `FetchSingleMailThread`, and `SendMailThread`) for network requests.
* **Socket-based Notification Server**: Features a separate notification server running on `127.0.0.1:9999` using raw TCP Sockets to print real-time alert logs for email operations.
* **Wiggling Notification Bell**: Custom title bar widget that wiggles when a new notification is received!

---

## 🛠️ Technology Stack

* **Language**: Python 3
* **GUI Framework**: PySide6 (Qt for Python)
* **Protocols & Standards**: SMTP (Simple Mail Transfer Protocol), IMAP (Internet Message Access Protocol), TCP Sockets (Socket Programming)
* **Local Storage**: JSON Database

---

## 📂 File Directory

* **`main.py`**: The entry point of the PySide6 mail application. Contains the client UI and network threads.
* **`notification_server.py`**: Independent socket server listening on port 9999 to show logging updates.
* **`accounts.json`**: Generated dynamically to store your local nicknames and avatar paths.
* **`icon.png`**: The application logo.

---

## 🚀 How to Run

1. **Install dependencies**:
   Make sure you have PySide6 installed on your Python environment:
   ```bash
   pip install PySide6
   ```

2. **Start the Notification Server**:
   Run the TCP server in a separate terminal:
   ```bash
   python notification_server.py
   ```

3. **Start Kiddo Mail**:
   Launch the main email GUI client:
   ```bash
   python main.py
   ```
