import smtplib
import imaplib
import random
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import getpass
import sys
import socket
import json
import os
import time 

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QPushButton, QStackedWidget, QTableWidget, 
    QTableWidgetItem, QHeaderView, QListWidget, QFileDialog, QFrame,
    QTextEdit, QMessageBox, QAbstractItemView
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QThread, Signal, QTimer, QPoint

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "accounts.json")

# ==========================================
# 1. Secure Storage & Notifications
# ==========================================
def get_account(email_addr):
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            try: return json.load(f).get(email_addr)
            except: pass
    return None

def update_account(email_addr, password=None, username=None, avatar=None):
    accounts = {}
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            try: accounts = json.load(f)
            except: pass

    acc = accounts.get(email_addr, {})
    if password is not None: acc["password"] = password
    if username is not None: acc["username"] = username
    if avatar is not None: acc["avatar"] = avatar
    
    accounts[email_addr] = acc
    with open(DB_FILE, "w") as f:
        json.dump(accounts, f, indent=4)

def send_notification(user_email, status_msg):
    start_time = time.time()
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect(("127.0.0.1", 9999))
            client.sendall(f"{user_email}|{status_msg}".encode('utf-8'))
    except Exception:
        pass 
    end_time = time.time()
    print(f"[Latency] Notification TCP Time: {end_time - start_time:.4f} seconds")

# ==========================================
# 2. Authentication
# ==========================================
def verify_credentials(email_address, password):
    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
        mail.login(email_address, password)
        mail.logout()
        return True
    except:
        return False

# ==========================================
# 3. Email Operations (Core Logic)
# ==========================================
def send_email(sender_email, sender_password, recipient_email, subject, body):
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    start_time = time.time()
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, msg.as_string())
            
            end_time = time.time() 
            print(f"\n[SMTP] Success! Email sent to {recipient_email}.")
            print(f"[Latency] SMTP Send Time: {end_time - start_time:.4f} seconds")
            
            send_notification(sender_email, "Email Sent")
            return True
    except Exception as e:
        print(f"[SMTP Error]: {e}")
        return False

def fetch_emails(email_address, password, folder="INBOX", mode="all"):
    # Replaced by FetchMailsThread
    pass


def delete_email_by_id(email_address, password, folder, message_id):
    try:
        with imaplib.IMAP4_SSL("imap.gmail.com", 993) as mail:
            mail.login(email_address, password)
            mail.select(folder)
            status, _ = mail.store(message_id, '+FLAGS', '\\Deleted')
            if status == 'OK':
                mail.expunge()
                print(f"[IMAP] Deleted email ID {message_id} from {folder}.")
                send_notification(email_address, f"Deleted ID {message_id} from {folder}")
                return True
            else:
                print(f"[IMAP] Failed to delete email ID {message_id}.")
    except Exception as e:
        print(f"[IMAP Error]: {e}")
    return False

def delete_latest_email(email_address, password, folder):
    try:
        with imaplib.IMAP4_SSL("imap.gmail.com", 993) as mail:
            mail.login(email_address, password)
            mail.select(folder)
            status, data = mail.search(None, "ALL")
            if status == 'OK' and data[0]:
                mail_ids = data[0].split()
                message_id = mail_ids[-1].decode()
                delete_email_by_id(email_address, password, folder, message_id)
                return True
            else:
                print(f"[IMAP] No emails found in {folder}.")
    except Exception as e:
        print(f"[IMAP Error]: {e}")
    return False

def delete_all_emails(email_address, password, folder):
    try:
        with imaplib.IMAP4_SSL("imap.gmail.com", 993) as mail:
            mail.login(email_address, password)
            mail.select(folder)
            status, data = mail.search(None, "ALL")
            if status == 'OK' and data[0]:
                mail_ids = data[0].split()
                for message_id in mail_ids:
                    mail.store(message_id, '+FLAGS', '\\Deleted')
                mail.expunge()
                print(f"[IMAP] Deleted all emails from {folder}.")
                send_notification(email_address, f"Deleted all from {folder}")
                return True
            else:
                print(f"[IMAP] No emails found in {folder}.")
    except Exception as e:
        print(f"[IMAP Error]: {e}")
    return False


# ==========================================
# QSS: Y2K RETRO WEBCORE / WINDOWS 95 PASTEL
# ==========================================
QSS = """
/* 
======================================================
  GLOBAL WIDGET SETTINGS
======================================================
*/
QWidget {
    font-family: "Comic Sans MS", "MS Sans Serif", sans-serif;
    background-color: #E8F0FE;
    color: #333333;
}

QFrame#LoginCard {
    background-color: #FFFFFF;
    border: 4px solid #FFB6C1; /* Thick cute border */
    border-radius: 25px; /* Very round corners */
    margin: 20px;
}

#MainContainer {
    border-top: 3px solid #FFFFFF;
    border-left: 3px solid #FFFFFF;
    border-bottom: 3px solid #B0BEC5;
    border-right: 3px solid #B0BEC5;
}

#TitleBar {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #E1BEE7, stop:1 #BBDEFB); 
    border-bottom: 2px solid #9FA8DA;
}

#TitleLabel {
    color: #4A148C;
    font-size: 16px;
    font-weight: bold;
    background: transparent;
}

#CloseButton {
    background-color: #FFCDD2;
    border-top: 2px solid #FFFFFF;
    border-left: 2px solid #FFFFFF;
    border-bottom: 2px solid #E57373;
    border-right: 2px solid #E57373;
    color: #C62828;
    font-weight: bold;
    font-size: 14px;
    min-width: 28px;
    min-height: 28px;
}
#CloseButton:pressed {
    border-top: 2px solid #E57373;
    border-left: 2px solid #E57373;
    border-bottom: 2px solid #FFFFFF;
    border-right: 2px solid #FFFFFF;
    background-color: #EF9A9A;
}

#MinimizeButton, #MaximizeButton {
    background-color: #FFF9C4;
    border-top: 2px solid #FFFFFF;
    border-left: 2px solid #FFFFFF;
    border-bottom: 2px solid #FFD54F;
    border-right: 2px solid #FFD54F;
    color: #F57F17;
    font-weight: bold;
    font-size: 14px;
    min-width: 28px;
    min-height: 28px;
}
#MinimizeButton:pressed, #MaximizeButton:pressed {
    border-top: 2px solid #FFD54F;
    border-left: 2px solid #FFD54F;
    border-bottom: 2px solid #FFFFFF;
    border-right: 2px solid #FFFFFF;
    background-color: #FFF59D;
}

QPushButton {
    background-color: #C8E6C9;
    border-top: 3px solid #FFFFFF;
    border-left: 3px solid #FFFFFF;
    border-bottom: 3px solid #81C784;
    border-right: 3px solid #81C784;
    padding: 8px 15px;
    font-weight: bold;
    font-size: 15px;
    color: #1B5E20;
}
QPushButton:hover {
    background-color: #A5D6A7;
}
QPushButton:pressed {
    border-top: 3px solid #81C784;
    border-left: 3px solid #81C784;
    border-bottom: 3px solid #FFFFFF;
    border-right: 3px solid #FFFFFF;
    background-color: #81C784;
}

QPushButton#PinkBtn {
    background-color: #F8BBD0;
    border-bottom: 3px solid #F06292;
    border-right: 3px solid #F06292;
    color: #880E4F;
}
QPushButton#PinkBtn:hover {
    background-color: #FCE4EC;
    border-bottom: 4px solid #F06292;
    border-right: 4px solid #F06292;
}
QPushButton#PinkBtn:pressed {
    border-top: 3px solid #F06292; border-left: 3px solid #F06292;
    border-bottom: 3px solid #FFFFFF; border-right: 3px solid #FFFFFF;
}

QPushButton#YellowBtn {
    background-color: #FFF9C4;
    border-bottom: 3px solid #FFD54F;
    border-right: 3px solid #FFD54F;
    color: #F57F17;
}
QPushButton#YellowBtn:pressed {
    border-top: 3px solid #FFD54F; border-left: 3px solid #FFD54F;
    border-bottom: 3px solid #FFFFFF; border-right: 3px solid #FFFFFF;
}

QPushButton#BlueBtn {
    background-color: #BBDEFB;
    border-bottom: 3px solid #64B5F6;
    border-right: 3px solid #64B5F6;
    color: #0D47A1;
}
QPushButton#BlueBtn:pressed {
    border-top: 3px solid #64B5F6; border-left: 3px solid #64B5F6;
    border-bottom: 3px solid #FFFFFF; border-right: 3px solid #FFFFFF;
}

.massive-btn {
    font-size: 22px;
    padding: 20px;
}

QLineEdit, QTextEdit {
    background-color: #FFFFFF;
    border-top: 3px solid #B0BEC5;
    border-left: 3px solid #B0BEC5;
    border-bottom: 3px solid #FFFFFF;
    border-right: 3px solid #FFFFFF;
    padding: 8px;
    font-size: 16px;
    color: #000000;
}
QLineEdit:focus, QTextEdit:focus {
    background-color: #FFFDE7;
}

QTableWidget {
    background-color: #FFFFFF;
    border-top: 3px solid #B0BEC5;
    border-left: 3px solid #B0BEC5;
    border-bottom: 3px solid #FFFFFF;
    border-right: 3px solid #FFFFFF;
    gridline-color: #E0E0E0;
    font-size: 14px;
}
QHeaderView::section {
    background-color: #E1BEE7;
    border: 1px solid #CE93D8;
    border-top: 2px solid #FFFFFF;
    border-left: 2px solid #FFFFFF;
    padding: 4px;
    font-weight: bold;
    color: #4A148C;
}
QTableWidget::item:selected {
    background-color: #F8BBD0;
    color: #880E4F;
}

QListWidget#NotifList {
    background-color: #FFF9C4;
    border-top: 3px solid #FFFFFF;
    border-left: 3px solid #FFFFFF;
    border-bottom: 3px solid #FFD54F;
    border-right: 3px solid #FFD54F;
    font-weight: bold;
    color: #F57F17;
}
"""

# ==========================================
# NOTIFICATION SERVER THREAD
# ==========================================
class NotificationThread(QThread):
    new_notification = Signal(str, str)
    
    def run(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            self.server.bind(("127.0.0.1", 9999))
            self.server.listen()
            while True:
                client, addr = self.server.accept()
                data = client.recv(1024).decode('utf-8')
                if data and "|" in data:
                    email_addr, msg = data.split("|", 1)
                    self.new_notification.emit(email_addr.strip(), msg.strip())
                client.close()
        except OSError:
            pass

from email.header import decode_header

def decode_mime_words(s):
    if not s: return ""
    return ''.join(
        text.decode(charset or 'utf-8', errors='replace') if isinstance(text, bytes) else str(text)
        for text, charset in decode_header(str(s))
    )

class FetchMailsThread(QThread):
    finished_signal = Signal(list)
    error_signal = Signal(str)
    
    def __init__(self, email_address, password, folder="INBOX", mode="all"):
        super().__init__()
        self.email_address = email_address
        self.password = password
        self.folder = folder
        self.mode = mode
        
    def run(self):
        try:
            start_time = time.time() 
            results = []
            
            mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
            mail.login(self.email_address, self.password)
            
            mail.select(self.folder)
            
            status, data = mail.search(None, "ALL")
            if status == "OK" and data[0]:
                mail_ids = data[0].split()[::-1] # Reverse for newest first
                if self.mode == "latest":
                    target_ids = [mail_ids[0]]
                elif self.mode == "all":
                    target_ids = mail_ids[:50]
                else:
                    target_ids = mail_ids
                
                print(f"\n--- Displaying {self.mode} emails from {self.folder} ---")
                for m_id in target_ids:
                    # ONLY fetch headers for speed
                    _, msg_data = mail.fetch(m_id, "(RFC822.HEADER)")
                    parsed = email.message_from_bytes(msg_data[0][1])
                    
                    results.append({
                        "id": m_id.decode(),
                        "from": decode_mime_words(parsed.get('From')) or "Unknown",
                        "to": decode_mime_words(parsed.get('To')) or "Unknown",
                        "subject": decode_mime_words(parsed.get('Subject')) or "No Subject",
                        "content": "Double-click to read... 💌"
                    })
                
                mail.logout()
                
                end_time = time.time() 
                print(f"[Latency] IMAP Fetch Time: {end_time - start_time:.4f} seconds")
                send_notification(self.email_address, f"Fetched {self.mode} from {self.folder}")
            else:
                print(f"\n[IMAP] No emails found in {self.folder}.")
                
            self.finished_signal.emit(results)
            
        except Exception as e:
            print(f"[Thread Error]: {e}")
            self.error_signal.emit(str(e))

class FetchSingleMailThread(QThread):
    content_ready_signal = Signal(str)
    error_signal = Signal(str)
    
    def __init__(self, email_address, password, folder, message_id):
        super().__init__()
        self.email_address = email_address
        self.password = password
        self.folder = folder
        self.message_id = message_id
        
    def run(self):
        try:
            mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
            mail.login(self.email_address, self.password)
            mail.select(self.folder)
            
            _, msg_data = mail.fetch(self.message_id.encode(), "(RFC822)")
            parsed = email.message_from_bytes(msg_data[0][1])
            
            body = ""
            if parsed.is_multipart():
                for part in parsed.walk():
                    if part.get_content_type() == "text/plain":
                        body = part.get_payload(decode=True).decode('utf-8', errors="replace")
                        break
            else:
                body = parsed.get_payload(decode=True).decode('utf-8', errors="replace")
                
            mail.logout()
            self.content_ready_signal.emit(body.strip() or "No text content found.")
        except Exception as e:
            print(f"[Single Fetch Thread Error]: {e}")
            self.error_signal.emit(str(e))

class SendMailThread(QThread):
    mail_sent = Signal(bool)
    
    def __init__(self, sender_email, sender_password, recipient_email, subject, body):
        super().__init__()
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.recipient_email = recipient_email
        self.subject = subject
        self.body = body
        
    def run(self):
        success = send_email(self.sender_email, self.sender_password, self.recipient_email, self.subject, self.body)
        self.mail_sent.emit(success)

# ==========================================
# CUSTOM TITLE BAR
# ==========================================
class TitleBar(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.setObjectName("TitleBar")
        self.setFixedHeight(45)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(15, 0, 10, 0)
        
        self.title_label = QLabel("Kiddo Mail ✨")
        self.title_label.setObjectName("TitleLabel")
        
        self.bell_btn = QPushButton("🔔")
        self.bell_btn.setFixedSize(36, 36)
        self.bell_btn.setToolTip("Notifications")
        self.bell_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                font-size: 22px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.4);
                border-radius: 18px;
            }
        """)
        self.bell_btn.clicked.connect(self.parent.toggle_notifications)
        
        self.min_btn = QPushButton("_")
        self.min_btn.setObjectName("MinimizeButton")
        self.min_btn.clicked.connect(self.parent.showMinimized)
        
        self.max_btn = QPushButton("□")
        self.max_btn.setObjectName("MaximizeButton")
        self.max_btn.clicked.connect(self.toggle_max)
        
        self.close_btn = QPushButton("X")
        self.close_btn.setObjectName("CloseButton")
        self.close_btn.clicked.connect(self.parent.close)
        
        layout.addWidget(self.title_label)
        layout.addStretch()
        layout.addWidget(self.bell_btn)
        layout.addSpacing(10)
        layout.addWidget(self.min_btn)
        layout.addWidget(self.max_btn)
        layout.addWidget(self.close_btn)
        
        self._is_tracking = False
        self._start_pos = None

        self.bell_timer = QTimer(self)
        self.bell_timer.timeout.connect(self.wiggle_bell)
        self.wiggle_step = 0

    def toggle_max(self):
        if self.parent.isMaximized():
            self.parent.showNormal()
        else:
            self.parent.showMaximized()

    def start_ringing(self):
        self.wiggle_step = 0
        self.bell_timer.start(80)

    def wiggle_bell(self):
        if self.wiggle_step % 2 == 0:
            self.bell_btn.setStyleSheet("background-color: transparent; border: none; font-size: 26px; padding-bottom: 6px;")
        else:
            self.bell_btn.setStyleSheet("background-color: transparent; border: none; font-size: 22px; padding-top: 6px;")
        
        self.wiggle_step += 1
        if self.wiggle_step > 8:
            self.bell_timer.stop()
            self.bell_btn.setStyleSheet("background-color: transparent; border: none; font-size: 22px;")

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._is_tracking = True
            self._start_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if self._is_tracking:
            delta = event.globalPosition().toPoint() - self._start_pos
            self.parent.move(self.parent.pos() + delta)
            self._start_pos = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        self._is_tracking = False

# ==========================================
# VIEWS
# ==========================================

class LoginView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        main_layout = QVBoxLayout(self)
        main_layout.setAlignment(Qt.AlignCenter)
        
        self.login_card = QFrame()
        self.login_card.setObjectName("LoginCard")
        card_layout = QVBoxLayout(self.login_card)
        card_layout.setAlignment(Qt.AlignCenter)
        card_layout.setSpacing(15)
        card_layout.setContentsMargins(40, 40, 40, 40)
        
        mascot_lbl = QLabel("💌✨")
        mascot_lbl.setStyleSheet("font-size: 80px; background: transparent;")
        mascot_lbl.setAlignment(Qt.AlignCenter)
        
        lbl = QLabel("Welcome to Kiddo Mail")
        lbl.setStyleSheet("font-size: 32px; font-weight: bold; color: #FF69B4; margin-bottom: 10px; background: transparent;")
        lbl.setAlignment(Qt.AlignCenter)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("📧 Email Address")
        self.email_input.setFixedWidth(300)
        
        self.pwd_input = QLineEdit()
        self.pwd_input.setPlaceholderText("🔑 Password")
        self.pwd_input.setEchoMode(QLineEdit.Password)
        self.pwd_input.setFixedWidth(300)
        
        login_btn = QPushButton("Log In! ✨")
        login_btn.setObjectName("PinkBtn")
        login_btn.setFixedWidth(300)
        login_btn.setMinimumHeight(45)
        login_btn.clicked.connect(self.do_login)
        
        card_layout.addWidget(mascot_lbl, 0, Qt.AlignHCenter)
        card_layout.addWidget(lbl, 0, Qt.AlignHCenter)
        card_layout.addWidget(self.email_input, 0, Qt.AlignHCenter)
        card_layout.addWidget(self.pwd_input, 0, Qt.AlignHCenter)
        card_layout.addSpacing(10)
        card_layout.addWidget(login_btn, 0, Qt.AlignHCenter)
        
        main_layout.addWidget(self.login_card, 0, Qt.AlignCenter)

    def do_login(self):
        email_addr = self.email_input.text().strip()
        pwd = self.pwd_input.text().strip()
        if email_addr and pwd:
            QApplication.setOverrideCursor(Qt.WaitCursor)
            valid = verify_credentials(email_addr, pwd)
            QApplication.restoreOverrideCursor()
            
            if valid:
                self.main_window.current_user_email = email_addr
                self.main_window.current_user_pwd = pwd
                
                acc = get_account(email_addr)
                if acc and acc.get("username"):
                    self.main_window.user_nickname = acc.get("username")
                    self.main_window.user_avatar = acc.get("avatar")
                    update_account(email_addr, password=pwd)
                    self.main_window.switch_view("mailbox")
                else:
                    update_account(email_addr, password=pwd)
                    self.main_window.switch_view("profile")
            else:
                QMessageBox.warning(self, "Oops!", "Invalid email or password!")
        else:
            QMessageBox.warning(self, "Oops!", "Please enter your email and password!")


class ClickableLabel(QLabel):
    clicked = Signal()
    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)

class ProfileSetupView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        
        self.email_label = QLabel()
        self.email_label.setStyleSheet("color: #0D47A1; font-weight: bold; font-size: 16px;")
        
        self.avatar_label = ClickableLabel()
        self.avatar_label.setText("👤\nClick to set Avatar")
        self.avatar_label.setFixedSize(140, 140)
        self.avatar_label.setAlignment(Qt.AlignCenter)
        self.avatar_label.setStyleSheet("""
            QLabel {
                border-radius: 70px;
                background-color: #FFF9C4;
                border: 4px dashed #FFD54F;
                font-size: 14px;
            }
            QLabel:hover { background-color: #FFF59D; }
        """)
        self.avatar_label.clicked.connect(self.choose_avatar)
        self.avatar_path = None
        
        self.nickname_input = QLineEdit()
        self.nickname_input.setPlaceholderText("Choose your Nickname! 🌟")
        self.nickname_input.setFixedWidth(250)
        
        save_btn = QPushButton("Save & Go! 🚀")
        save_btn.setObjectName("YellowBtn")
        save_btn.setFixedWidth(250)
        save_btn.clicked.connect(self.save)
        
        layout.addWidget(self.email_label, 0, Qt.AlignHCenter)
        layout.addSpacing(20)
        layout.addWidget(self.avatar_label, 0, Qt.AlignHCenter)
        layout.addSpacing(20)
        layout.addWidget(self.nickname_input, 0, Qt.AlignHCenter)
        layout.addSpacing(20)
        layout.addWidget(save_btn, 0, Qt.AlignHCenter)

    def update_info(self):
        self.email_label.setText(f"Signed in as: {self.main_window.current_user_email}")

    def choose_avatar(self):
        file, _ = QFileDialog.getOpenFileName(self, "Choose Avatar", "", "Images (*.png *.jpg *.jpeg)")
        if file:
            self.avatar_path = file
            pixmap = QPixmap(file)
            scaled_pixmap = pixmap.scaled(
                self.avatar_label.width(), 
                self.avatar_label.height(), 
                Qt.AspectRatioMode.KeepAspectRatio, 
                Qt.TransformationMode.SmoothTransformation
            )
            self.avatar_label.setPixmap(scaled_pixmap)
            self.avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.avatar_label.setStyleSheet("border-radius: 70px; background-color: #FFF9C4; border: 4px solid #FFD54F;")
            self.avatar_label.setText("")

    def save(self):
        nickname = self.nickname_input.text() or "Kiddo"
        self.main_window.user_nickname = nickname
        self.main_window.user_avatar = self.avatar_path
        update_account(self.main_window.current_user_email, username=nickname, avatar=self.avatar_path)
        self.main_window.switch_view("mailbox")


class MailboxView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout(self)
        
        # --- Profile & Compose Header ---
        top_layout = QHBoxLayout()
        self.avatar_label = ClickableLabel()
        self.avatar_label.setFixedSize(60, 60)
        self.avatar_label.setStyleSheet("border-radius: 30px; background-color: #FFF9C4; border: 3px solid #FFD54F;")
        self.avatar_label.setAlignment(Qt.AlignCenter)
        self.avatar_label.clicked.connect(lambda: self.main_window.switch_view("edit_profile"))
        
        self.welcome_label = QLabel()
        self.welcome_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #4A148C;")
        
        compose_btn = QPushButton("💌 Compose Mail")
        compose_btn.setObjectName("PinkBtn")
        compose_btn.setFixedSize(180, 50)
        compose_btn.clicked.connect(lambda: self.main_window.switch_view("compose"))
        
        top_layout.addWidget(self.avatar_label)
        top_layout.addWidget(self.welcome_label)
        top_layout.addStretch()
        top_layout.addWidget(compose_btn)
        
        layout.addLayout(top_layout)
        layout.addSpacing(15)
        
        header_layout = QHBoxLayout()
        title = QLabel("📫 Your Mails")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #1B5E20;")
        
# NO BACK BUTTON NEEDED HERE, IT'S THE MAIN VIEW NOW
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        # Filters
        controls_layout = QHBoxLayout()
        self.tab_inbox = QPushButton("📥 Received")
        self.tab_sent = QPushButton("📤 Sent")
        self.tab_all = QPushButton("🗂️ All Mails")
        
        self.filter_all = QPushButton("Show ALL")
        self.filter_latest = QPushButton("Show LATEST")
        self.filter_all.setObjectName("BlueBtn")
        self.filter_latest.setObjectName("BlueBtn")
        
        self.refresh_btn = QPushButton("🔄 Refresh")
        self.refresh_btn.setObjectName("YellowBtn")
        self.refresh_btn.clicked.connect(lambda: self.load_emails(self.current_folder, self.current_mode, force_refresh=True))
        
        controls_layout.addWidget(self.tab_inbox)
        controls_layout.addWidget(self.tab_sent)
        controls_layout.addWidget(self.tab_all)
        controls_layout.addStretch()
        controls_layout.addWidget(self.refresh_btn)
        controls_layout.addWidget(self.filter_all)
        controls_layout.addWidget(self.filter_latest)
        
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Select", "From / To", "Subject", "Content"])
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.setColumnWidth(0, 60)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.itemDoubleClicked.connect(self.on_email_double_clicked)
        
        actions_layout = QHBoxLayout()
        del_btn = QPushButton("🗑️ Delete Selected")
        del_btn.setStyleSheet("background-color: #FFCDD2; border-bottom: 3px solid #E57373; border-right: 3px solid #E57373; color: #C62828;")
        del_btn.clicked.connect(self.delete_selected)
        
        actions_layout.addStretch()
        actions_layout.addWidget(del_btn)
        
        layout.addLayout(header_layout)
        layout.addLayout(controls_layout)
        layout.addWidget(self.table)
        layout.addLayout(actions_layout)

        # Connect events
        self.current_folder = "INBOX"
        self.current_mode = "all"
        
        self.tab_inbox.clicked.connect(lambda: self.load_emails("INBOX", self.current_mode))
        self.tab_sent.clicked.connect(lambda: self.load_emails('"[Gmail]/Sent Mail"', self.current_mode))
        self.tab_all.clicked.connect(lambda: self.load_emails(self.current_folder, "all")) # Mocking all mails with current folder
        
        self.filter_all.clicked.connect(lambda: self.load_emails(self.current_folder, "all"))
        self.filter_latest.clicked.connect(lambda: self.load_emails(self.current_folder, "latest"))

    def update_info(self):
        self.welcome_label.setText(f"Hello, {self.main_window.user_nickname}! 🌈")
        if self.main_window.user_avatar:
            pixmap = QPixmap(self.main_window.user_avatar)
            scaled_pixmap = pixmap.scaled(
                self.avatar_label.width(), 
                self.avatar_label.height(), 
                Qt.AspectRatioMode.KeepAspectRatio, 
                Qt.TransformationMode.SmoothTransformation
            )
            self.avatar_label.setPixmap(scaled_pixmap)
            self.avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.avatar_label.setStyleSheet("border-radius: 30px; background-color: #FFF9C4; border: 3px solid #FFD54F;")
        else:
            self.avatar_label.setStyleSheet("border-radius: 30px; background-color: #FFF9C4; border: 3px solid #FFD54F;")
            self.avatar_label.setText("👤")

    def load_emails(self, folder, mode, force_refresh=False):
        if hasattr(self, 'fetch_thread') and self.fetch_thread.isRunning():
            return
            
        self.current_folder = folder
        self.current_mode = mode
        
        cache_key = f"{folder}_{mode}"
        
        if not force_refresh and cache_key in self.main_window.mail_cache:
            self.populate_table(self.main_window.mail_cache[cache_key])
            return
            
        # Disable controls to prevent spam clicks
        self.tab_inbox.setEnabled(False)
        self.tab_sent.setEnabled(False)
        self.tab_all.setEnabled(False)
        self.filter_all.setEnabled(False)
        self.filter_latest.setEnabled(False)
        self.refresh_btn.setEnabled(False)
        
        self.table.setRowCount(1)
        self.table.setItem(0, 1, QTableWidgetItem("Loading cute mails... ⏳💕"))
        self.table.setItem(0, 2, QTableWidgetItem(""))
        self.table.setItem(0, 3, QTableWidgetItem(""))
        
        self.fetch_thread = FetchMailsThread(self.main_window.current_user_email, self.main_window.current_user_pwd, folder, mode)
        self.fetch_thread.finished_signal.connect(lambda emails: self.on_emails_fetched(emails, cache_key))
        self.fetch_thread.error_signal.connect(self.on_emails_error)
        self.fetch_thread.start()

    def on_emails_error(self, error_msg):
        # Re-enable controls
        self.tab_inbox.setEnabled(True)
        self.tab_sent.setEnabled(True)
        self.tab_all.setEnabled(True)
        self.filter_all.setEnabled(True)
        self.filter_latest.setEnabled(True)
        self.refresh_btn.setEnabled(True)
        
        self.table.setRowCount(1)
        self.table.setItem(0, 1, QTableWidgetItem(f"Failed to connect to mail! 💔 ({error_msg})"))
        self.table.setItem(0, 2, QTableWidgetItem(""))
        self.table.setItem(0, 3, QTableWidgetItem(""))

    def on_emails_fetched(self, emails, cache_key):
        self.main_window.mail_cache[cache_key] = emails
        
        # Re-enable controls
        self.tab_inbox.setEnabled(True)
        self.tab_sent.setEnabled(True)
        self.tab_all.setEnabled(True)
        self.filter_all.setEnabled(True)
        self.filter_latest.setEnabled(True)
        self.refresh_btn.setEnabled(True)
        
        self.populate_table(emails)
        
    def populate_table(self, emails):
        self.table.setRowCount(len(emails))
        for i, email_data in enumerate(emails):
            chk = QTableWidgetItem()
            chk.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled)
            chk.setCheckState(Qt.Unchecked)
            chk.setData(Qt.UserRole, email_data["id"])
            
            from_to_text = f"From: {email_data['from']}\nTo: {email_data.get('to', 'Unknown')}"
            
            self.table.setItem(i, 0, chk)
            self.table.setItem(i, 1, QTableWidgetItem(from_to_text))
            self.table.setItem(i, 2, QTableWidgetItem(str(email_data["subject"])))
            
            content = str(email_data["content"])
            if len(content) > 30:
                content = content[:30] + "..."
            self.table.setItem(i, 3, QTableWidgetItem(content))

    def on_email_double_clicked(self, item):
        if hasattr(self, 'single_fetch_thread') and self.single_fetch_thread.isRunning():
            return
            
        row = item.row()
        chk = self.table.item(row, 0)
        if not chk: return
        msg_id = chk.data(Qt.UserRole)
        
        from_item = self.table.item(row, 1)
        subj_item = self.table.item(row, 2)
        sender = from_item.text() if from_item else "Unknown"
        subject = subj_item.text() if subj_item else "No Subject"
        
        self.main_window.view_read.display_email(sender, subject, "Loading cute email body... ⏳💕")
        self.main_window.switch_view("read")
        
        self.table.setEnabled(False)
        self.single_fetch_thread = FetchSingleMailThread(
            self.main_window.current_user_email, 
            self.main_window.current_user_pwd, 
            self.current_folder, 
            msg_id
        )
        self.single_fetch_thread.content_ready_signal.connect(self.on_single_email_ready)
        self.single_fetch_thread.error_signal.connect(self.on_single_email_error)
        self.single_fetch_thread.start()

    def on_single_email_ready(self, body):
        self.table.setEnabled(True)
        self.main_window.view_read.body_text.setPlainText(body)

    def on_single_email_error(self, error_msg):
        self.table.setEnabled(True)
        self.main_window.view_read.body_text.setPlainText(f"Failed to fetch mail! 💔\n{error_msg}")

    def on_view_shown(self):
        self.load_emails(self.current_folder, self.current_mode)

    def delete_selected(self):
        to_delete = []
        for row in range(self.table.rowCount()):
            chk = self.table.item(row, 0)
            if chk.checkState() == Qt.Checked:
                msg_id = chk.data(Qt.UserRole)
                to_delete.append(msg_id)
                
        if not to_delete:
            return
            
        QApplication.setOverrideCursor(Qt.WaitCursor)
        for msg_id in to_delete:
            delete_email_by_id(self.main_window.current_user_email, self.main_window.current_user_pwd, self.current_folder, msg_id)
        QApplication.restoreOverrideCursor()
        
        QMessageBox.information(self, "Deleted", f"Deleted {len(to_delete)} emails successfully!")
        self.load_emails(self.current_folder, self.current_mode)


class ReadEmailView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout(self)
        
        self.header_label = QLabel()
        self.header_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #4A148C; background-color: #E1BEE7; padding: 15px; border-top: 3px solid #FFFFFF; border-left: 3px solid #FFFFFF; border-bottom: 3px solid #CE93D8; border-right: 3px solid #CE93D8;")
        self.header_label.setWordWrap(True)
        
        self.body_text = QTextEdit()
        self.body_text.setReadOnly(True)
        
        back_btn = QPushButton("🔙 Back to Mails")
        back_btn.setObjectName("YellowBtn")
        back_btn.setProperty("class", "massive-btn")
        back_btn.clicked.connect(self.go_back)
        
        layout.addWidget(self.header_label)
        layout.addWidget(self.body_text)
        layout.addSpacing(10)
        layout.addWidget(back_btn, 0, Qt.AlignHCenter)

    def display_email(self, sender, subject, body):
        self.header_label.setText(f"💌 From: {sender}\n✨ Subject: {subject}")
        self.body_text.setPlainText(body)

    def go_back(self):
        self.body_text.clear()
        self.header_label.clear()
        self.main_window.stacked_widget.setCurrentWidget(self.main_window.view_mailbox)

class EditProfileView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        
        lbl = QLabel("🛠️ Edit Profile")
        lbl.setStyleSheet("font-size: 22px; font-weight: bold; color: #4A148C; margin-bottom: 10px;")
        
        self.avatar_label = ClickableLabel()
        self.avatar_label.setFixedSize(120, 120)
        self.avatar_label.setStyleSheet("border-radius: 60px; background-color: #FFF9C4; border: 4px dashed #FFD54F;")
        self.avatar_label.setAlignment(Qt.AlignCenter)
        self.avatar_label.clicked.connect(self.choose_avatar)
        self.avatar_path = None
        
        self.email_input = QLineEdit()
        self.email_input.setReadOnly(True)
        self.email_input.setFixedWidth(250)
        self.email_input.setStyleSheet("background-color: #EEEEEE; color: #757575;")
        
        self.nickname_input = QLineEdit()
        self.nickname_input.setFixedWidth(250)
        
        save_btn = QPushButton("💾 Save Changes")
        save_btn.setObjectName("YellowBtn")
        save_btn.setFixedWidth(250)
        save_btn.clicked.connect(self.save)
        
        logout_btn = QPushButton("👋 Sign Out")
        logout_btn.setObjectName("BlueBtn")
        logout_btn.setFixedWidth(250)
        logout_btn.clicked.connect(self.logout)
        
        back_btn = QPushButton("◀ Back")
        back_btn.setObjectName("PinkBtn")
        back_btn.setFixedWidth(250)
        back_btn.clicked.connect(lambda: self.main_window.switch_view("mailbox"))
        
        layout.addWidget(lbl, 0, Qt.AlignHCenter)
        layout.addWidget(self.avatar_label, 0, Qt.AlignHCenter)
        layout.addSpacing(10)
        layout.addWidget(self.email_input, 0, Qt.AlignHCenter)
        layout.addSpacing(10)
        layout.addWidget(self.nickname_input, 0, Qt.AlignHCenter)
        layout.addSpacing(20)
        layout.addWidget(save_btn, 0, Qt.AlignHCenter)
        layout.addWidget(logout_btn, 0, Qt.AlignHCenter)
        layout.addWidget(back_btn, 0, Qt.AlignHCenter)

    def on_view_shown(self):
        self.email_input.setText(self.main_window.current_user_email)
        self.nickname_input.setText(self.main_window.user_nickname)
        self.avatar_path = self.main_window.user_avatar
        self.update_avatar_btn()

    def update_avatar_btn(self):
        if self.avatar_path:
            pixmap = QPixmap(self.avatar_path)
            scaled_pixmap = pixmap.scaled(
                self.avatar_label.width(), 
                self.avatar_label.height(), 
                Qt.AspectRatioMode.KeepAspectRatio, 
                Qt.TransformationMode.SmoothTransformation
            )
            self.avatar_label.setPixmap(scaled_pixmap)
            self.avatar_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.avatar_label.setStyleSheet("border-radius: 60px; background-color: #FFF9C4; border: 4px solid #FFD54F;")
        else:
            self.avatar_label.setStyleSheet("border-radius: 60px; background-color: #FFF9C4; border: 4px dashed #FFD54F;")
            self.avatar_label.setText("👤")

    def choose_avatar(self):
        file, _ = QFileDialog.getOpenFileName(self, "Choose Avatar", "", "Images (*.png *.jpg *.jpeg)")
        if file:
            self.avatar_path = file
            self.avatar_label.setText("")
            self.update_avatar_btn()

    def save(self):
        nickname = self.nickname_input.text() or "Kiddo"
        self.main_window.user_nickname = nickname
        self.main_window.user_avatar = self.avatar_path
        update_account(self.main_window.current_user_email, username=nickname, avatar=self.avatar_path)
        QMessageBox.information(self, "Saved!", "Profile updated successfully! ✨")
        self.main_window.switch_view("mailbox")

    def logout(self):
        self.main_window.current_user_email = None
        self.main_window.current_user_pwd = None
        self.main_window.switch_view("login")

class ComposeView(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        layout = QVBoxLayout(self)
        
        header_layout = QHBoxLayout()
        title = QLabel("💌 New Message")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #880E4F;")
        
        back_btn = QPushButton("◀ Cancel")
        back_btn.setObjectName("YellowBtn")
        back_btn.clicked.connect(lambda: self.main_window.switch_view("mailbox"))
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(back_btn)
        
        self.to_input = QLineEdit()
        self.to_input.setPlaceholderText("To: (e.g. friend@example.com)")
        
        self.subject_input = QLineEdit()
        self.subject_input.setPlaceholderText("Subject:")
        
        self.body_input = QTextEdit()
        self.body_input.setPlaceholderText("Type your fun message here! 🎨")
        
        self.send_btn = QPushButton("🚀 SEND!")
        self.send_btn.setProperty("class", "massive-btn")
        self.send_btn.setFixedWidth(300)
        self.send_btn.clicked.connect(self.send_email)
        
        layout.addLayout(header_layout)
        layout.addWidget(self.to_input)
        layout.addWidget(self.subject_input)
        layout.addWidget(self.body_input)
        layout.addSpacing(10)
        layout.addWidget(self.send_btn, 0, Qt.AlignHCenter)

    def send_email(self):
        if hasattr(self, 'send_thread') and self.send_thread.isRunning():
            return
            
        to = self.to_input.text().strip()
        subj = self.subject_input.text().strip()
        body = self.body_input.toPlainText()
        
        if not to:
            QMessageBox.warning(self, "Hold on!", "You need to enter a recipient!")
            return
            
        self.send_btn.setEnabled(False)
        self.send_btn.setText("Sending... 🚀")
        
        self.send_thread = SendMailThread(self.main_window.current_user_email, self.main_window.current_user_pwd, to, subj, body)
        self.send_thread.mail_sent.connect(lambda success: self.on_email_sent(success, to))
        self.send_thread.start()

    def on_email_sent(self, success, to):
        self.send_btn.setEnabled(True)
        self.send_btn.setText("🚀 SEND!")
        
        if success:
            QMessageBox.information(self, "Sent!", f"Email sent to {to}! ✨")
            self.main_window.switch_view("mailbox")
            self.to_input.clear()
            self.subject_input.clear()
            self.body_input.clear()
        else:
            QMessageBox.warning(self, "Error", "Failed to send email. Check console for details.")

# ==========================================
# MAIN WINDOW & ARCHITECTURE
# ==========================================

class MagicMailApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.resize(850, 650)
        self.setWindowTitle("Kiddo Mail ✨")
        
        emojis = ["✨", "🌸", "🦋", "🎀", "💖", "☁️", "🍓", "🧸", "🌷", "🍭"]
        self.bg_emojis = []
        cols, rows = 12, 8
        for row in range(rows):
            for col in range(cols):
                base_x = (col + 0.5) / cols
                base_y = (row + 0.5) / rows
                jitter_x = random.uniform(-0.03, 0.03)
                jitter_y = random.uniform(-0.03, 0.03)
                self.bg_emojis.append((
                    random.choice(emojis),
                    base_x + jitter_x,
                    base_y + jitter_y,
                    random.randint(14, 26) # Much smaller sizes
                ))
        
        from PySide6.QtGui import QIcon
        icon_path = os.path.join(BASE_DIR, "icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        
        self.current_user_email = None
        self.current_user_pwd = None
        self.user_nickname = "Kiddo"
        self.user_avatar = None
        self.user_notifications = []
        self.mail_cache = {}
        
        # Main Container
        self.container = QFrame(self)
        self.container.setObjectName("MainContainer")
        self.container.setStyleSheet("#MainContainer { background-color: transparent; }")
        main_layout = QVBoxLayout(self.container)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        self.setCentralWidget(self.container)
        
        # Title Bar
        self.title_bar = TitleBar(self)
        main_layout.addWidget(self.title_bar)
        
        # Content Area
        content_frame = QFrame()
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(20, 20, 20, 20)
        
        self.stacked_widget = QStackedWidget()
        
        self.view_login = LoginView(self)
        self.view_login.setObjectName("LoginPage")
        
        self.view_profile = ProfileSetupView(self)
        self.view_profile.setObjectName("ProfilePage")
        
        self.view_mailbox = MailboxView(self)
        self.view_mailbox.setObjectName("MailboxPage")
        
        self.view_compose = ComposeView(self)
        self.view_compose.setObjectName("ComposePage")
        
        self.view_read = ReadEmailView(self)
        self.view_read.setObjectName("ReadPage")
        
        self.view_edit_profile = EditProfileView(self)
        self.view_edit_profile.setObjectName("ProfilePage")
        
        self.setStyleSheet(self.styleSheet() + f"""
            /* Target the QStackedWidget by object name to make it transparent */
            QStackedWidget#KiddoMailPages {{
                background-color: transparent;
            }}

            /* Target standard QWidget pages by object name for transparency */
            QWidget#LoginPage, QWidget#MailboxPage, QWidget#ComposePage, QWidget#ReadPage, QWidget#ProfilePage {{
                background-color: transparent;
            }}

            /* Proactive Safety Rule: Ensure buttons, input boxes, and text edits retain their
               own opaque, pastel backgrounds so they are stand out and remain readable. */
            QPushButton, QLabel, QTableWidget {{
                background-color: auto; /* Fall back to previously set or default style */
            }}
            
            /* Fix the black input boxes */
            QLineEdit, QTextEdit {{
                background-color: #FFFFFF; /* Pure white background */
                color: #333333; /* Dark grey text for readability */
                border: 2px solid #FFB6C1; /* Cute light pink border */
                border-radius: 8px; /* Soft rounded corners */
                padding: 5px;
                selection-background-color: #87CEFA; /* Light blue when highlighting text */
            }}
            
            /* Make disabled/read-only boxes look a little different so kids know they can't type there */
            QLineEdit:disabled, QTextEdit:readonly {{
                background-color: #F0F0F0;
                color: #888888;
                border: 2px dashed #CCCCCC;
            }}
        """)
        
        self.stacked_widget.addWidget(self.view_login)
        self.stacked_widget.addWidget(self.view_profile)
        self.stacked_widget.addWidget(self.view_mailbox)
        self.stacked_widget.addWidget(self.view_compose)
        self.stacked_widget.addWidget(self.view_read)
        self.stacked_widget.addWidget(self.view_edit_profile)
        
        content_layout.addWidget(self.stacked_widget)
        main_layout.addWidget(content_frame)
        
        # Notification List Popup Container
        self.notif_popup = QFrame(self)
        self.notif_popup.setObjectName("NotifPopup")
        self.notif_popup.setWindowFlags(Qt.Popup | Qt.FramelessWindowHint)
        self.notif_popup.setStyleSheet("""
            #NotifPopup {
                background-color: #FFF9C4;
                border-top: 3px solid #FFFFFF;
                border-left: 3px solid #FFFFFF;
                border-bottom: 3px solid #FFD54F;
                border-right: 3px solid #FFD54F;
            }
        """)
        self.notif_popup.hide()
        
        notif_layout = QVBoxLayout(self.notif_popup)
        notif_layout.setContentsMargins(5, 5, 5, 5)
        
        close_notif_btn = QPushButton("✖ Close")
        close_notif_btn.setStyleSheet("background-color: #FFCDD2; font-weight: bold; border: 1px solid #E57373; padding: 5px;")
        close_notif_btn.clicked.connect(self.notif_popup.hide)
        
        self.notif_list = QListWidget()
        self.notif_list.setStyleSheet("background-color: transparent; border: none; font-weight: bold; color: #F57F17;")
        
        notif_layout.addWidget(close_notif_btn)
        notif_layout.addWidget(self.notif_list)
        
        # Start Notification Server Thread
        self.notif_thread = NotificationThread()
        self.notif_thread.new_notification.connect(self.on_notification_received)
        self.notif_thread.start()

    def paintEvent(self, event):
        from PySide6.QtGui import QPainter, QColor
        painter = QPainter(self)
        
        # Draw base pastel layer first so transparent pages look correct
        painter.fillRect(self.rect(), QColor("#FFF0F5"))
        
        painter.setOpacity(0.15) # Very soft, faded look
        for emoji, rel_x, rel_y, size in self.bg_emojis:
            x = int(rel_x * self.width())
            y = int(rel_y * self.height())
            font = self.font()
            font.setPointSize(size)
            painter.setFont(font)
            painter.drawText(x, y, emoji)
        painter.end()

    def switch_view(self, view_name):
        if view_name == "login":
            self.stacked_widget.setCurrentWidget(self.view_login)
        elif view_name == "profile":
            self.view_profile.update_info()
            self.stacked_widget.setCurrentWidget(self.view_profile)
        elif view_name == "mailbox":
            self.view_mailbox.update_info() # Inject profile data load
            self.view_mailbox.on_view_shown()
            self.stacked_widget.setCurrentWidget(self.view_mailbox)
        elif view_name == "compose":
            self.stacked_widget.setCurrentWidget(self.view_compose)
        elif view_name == "read":
            self.stacked_widget.setCurrentWidget(self.view_read)
        elif view_name == "edit_profile":
            self.view_edit_profile.on_view_shown()
            self.stacked_widget.setCurrentWidget(self.view_edit_profile)

    def on_notification_received(self, target_email, msg):
        if self.current_user_email and target_email == self.current_user_email:
            self.user_notifications.append(msg)
            self.title_bar.start_ringing()
            self.notif_list.addItem(f"• {msg}")

    def toggle_notifications(self):
        if self.notif_popup.isVisible():
            self.notif_popup.hide()
        else:
            if self.notif_list.count() == 0:
                self.notif_list.clear()
                self.notif_list.addItem("No new notifications! 🌟")
            
            # Position below the bell button
            btn_pos = self.title_bar.bell_btn.mapToGlobal(QPoint(0, self.title_bar.bell_btn.height()))
            self.notif_popup.move(btn_pos.x() - 150, btn_pos.y() + 5)
            self.notif_popup.resize(200, 200)
            self.notif_popup.show()


if __name__ == "__main__":
    if os.name == 'nt':
        import ctypes
        myappid = 'magicmail.kiddomail.app.1.0'
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        
    app = QApplication(sys.argv)
    app.setStyleSheet(QSS)
    window = MagicMailApp()
    window.show()
    sys.exit(app.exec())